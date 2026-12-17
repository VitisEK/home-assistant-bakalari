"""Websocket API for the Bakalari sidebar panel."""

from __future__ import annotations

from datetime import date, datetime, timedelta, timezone
import html as html_lib
import re
from typing import Any

from homeassistant.components import websocket_api
from homeassistant.core import HomeAssistant
from homeassistant.util import dt as dt_util
import voluptuous as vol

from .access import user_can_access, user_can_control
from .calendar import _parse_date, _parse_time, _sorted_timetable_days, _timetable_lessons
from .const import DOMAIN
from .coordinator import BakalariDataUpdateCoordinator

WS_TIMETABLE_PANEL = "bakalari/timetable_panel"
WEEKDAY_SHORT = ("po", "út", "st", "čt", "pá", "so", "ne")
TAG_RE = re.compile(r"<[^>]+>")
MESSAGE_BREAK_RE = re.compile(r"(?i)<br\\s*/?>|</p>|</div>|</li>")


def async_register(hass: HomeAssistant) -> None:
    """Register websocket commands."""
    websocket_api.async_register_command(hass, ws_timetable_panel)


@websocket_api.websocket_command({vol.Required("type"): WS_TIMETABLE_PANEL})
@websocket_api.async_response
async def ws_timetable_panel(
    hass: HomeAssistant,
    connection: websocket_api.ActiveConnection,
    msg: dict[str, Any],
) -> None:
    """Return serialized timetable data for the Bakalari sidebar panel."""
    entries: list[dict[str, Any]] = []
    for value in hass.data.get(DOMAIN, {}).values():
        if not isinstance(value, BakalariDataUpdateCoordinator):
            continue
        if not user_can_access(value.entry, connection.user):
            continue
        entries.append(_serialize_entry(value, can_write=user_can_control(value.entry, connection.user)))

    entries.sort(
        key=lambda item: (
            (item.get("full_name") or item.get("title") or "").casefold(),
            item["entry_id"],
        )
    )

    connection.send_result(
        msg["id"],
        {
            "generated_at": dt_util.utcnow().isoformat(),
            "entries": entries,
        },
    )


def _serialize_entry(
    coordinator: BakalariDataUpdateCoordinator, *, can_write: bool
) -> dict[str, Any]:
    """Serialize one Bakalari config entry for the panel."""
    user = coordinator.data.get("user", {})
    class_payload = user.get("Class") or {}
    last_updated = coordinator.last_update_success_time

    return {
        "entry_id": coordinator.entry.entry_id,
        "title": coordinator.entry.title,
        "full_name": user.get("FullName"),
        "school": user.get("SchoolOrganizationName"),
        "class_abbrev": class_payload.get("Abbrev"),
        "class_name": class_payload.get("Name"),
        "last_updated": last_updated.isoformat() if last_updated else None,
        "last_update_success": coordinator.last_update_success,
        "can_write": can_write,
        "grades": _serialize_grades(coordinator.data),
        "homeworks": _serialize_homeworks(coordinator.data),
        "messages": _serialize_messages(coordinator.data),
        "weeks": [
            _serialize_week(coordinator.data, 0, "Tento týden"),
            _serialize_week(coordinator.data, 1, "Příští týden"),
        ],
    }


def _serialize_week(data: dict[str, Any], week_offset: int, label: str) -> dict[str, Any]:
    """Serialize one school week into a grid-friendly payload."""
    today = dt_util.now().date()
    week_start = today - timedelta(days=today.weekday()) + timedelta(days=7 * week_offset)
    week_end = week_start + timedelta(days=4)

    all_lessons = _timetable_lessons(data)
    lessons = [
        lesson
        for lesson in all_lessons
        if (lesson_date := _parse_date(lesson.get("date"))) is not None
        and week_start <= lesson_date <= week_end
    ]

    hours = sorted(
        data.get("timetable", {}).get("Hours", []),
        key=lambda hour: _parse_time(hour.get("BeginTime")) or _parse_time("23:59"),
    )
    day_map = {
        parsed_date: day
        for day in _sorted_timetable_days(data)
        if (parsed_date := _parse_date(day.get("Date"))) is not None
    }
    event_occurrences = _school_event_occurrences(data, week_start, week_end)

    days: list[dict[str, Any]] = []
    for day_index in range(5):
        current_day = week_start + timedelta(days=day_index)
        source_day = day_map.get(current_day) or {}
        day_lessons = [
            _serialize_lesson(lesson, event_occurrences)
            for lesson in lessons
            if _parse_date(lesson.get("date")) == current_day
        ]
        days.append(
            {
                "date": current_day.isoformat(),
                "day_short": WEEKDAY_SHORT[current_day.weekday()],
                "day_label": f"{current_day.day}.{current_day.month}.",
                "day_type": source_day.get("DayType") or "Undefined",
                "day_description": source_day.get("DayDescription") or None,
                "lessons": day_lessons,
            }
        )

    return {
        "offset": week_offset,
        "label": label,
        "week_start": week_start.isoformat(),
        "week_end": week_end.isoformat(),
        "hours": [
            {
                "id": hour.get("Id"),
                "caption": hour.get("Caption"),
                "begin_time": hour.get("BeginTime"),
                "end_time": hour.get("EndTime"),
            }
            for hour in hours
        ],
        "days": days,
    }


def _serialize_lesson(
    lesson: dict[str, Any], event_occurrences: list[dict[str, Any]] | None = None
) -> dict[str, Any]:
    """Serialize one timetable lesson for the frontend."""
    change = lesson.get("change") or {}
    matched_event = _matching_school_event(lesson, event_occurrences or [])
    subject = lesson.get("subject")
    notice = lesson.get("notice")

    if matched_event is not None:
        subject = matched_event.get("title") or subject
        if matched_event.get("description"):
            notice = matched_event["description"]

    return {
        "uid": lesson.get("uid"),
        "hour_id": _lesson_hour_id(lesson),
        "hour": lesson.get("hour"),
        "subject": subject,
        "subject_abbrev": lesson.get("subject_abbrev"),
        "teacher": lesson.get("teacher"),
        "teacher_abbrev": lesson.get("teacher_abbrev"),
        "room": lesson.get("room"),
        "theme": lesson.get("theme"),
        "notice": notice,
        "start": lesson.get("start").isoformat() if lesson.get("start") else None,
        "end": lesson.get("end").isoformat() if lesson.get("end") else None,
        "is_canceled": bool(lesson.get("is_canceled")),
        "change_type": change.get("ChangeType"),
        "change_label": change.get("TypeName"),
        "change_description": change.get("Description"),
        "event_title": matched_event.get("title") if matched_event else None,
    }


def _lesson_hour_id(lesson: dict[str, Any]) -> int | None:
    """Extract the hour id from the synthetic lesson UID."""
    uid = lesson.get("uid")
    if not isinstance(uid, str):
        return None

    parts = uid.split("::")
    if len(parts) < 2:
        return None

    try:
        return int(parts[1])
    except ValueError:
        return None


def _parse_datetime(value: str | None) -> datetime | None:
    """Parse a Bakalari datetime string."""
    if not value:
        return None
    return dt_util.parse_datetime(value)


def _homework_sort_value(value: str | None) -> datetime:
    """Return a stable sort key for homework datetimes."""
    parsed = _parse_datetime(value)
    if parsed is not None:
        return parsed
    return datetime.max.replace(tzinfo=timezone.utc)


def _homework_text(value: str | None) -> str:
    """Normalize homework content while keeping line breaks readable."""
    if not value:
        return ""

    normalized = (
        value.replace("\r\n", "\n")
        .replace("\r", "\n")
        .replace("/n", "\n")
        .strip()
    )
    lines = [line.rstrip() for line in normalized.split("\n")]
    return "\n".join(lines).strip()


def _homework_preview(value: str | None, length: int = 180) -> str:
    """Return a compact one-line homework preview."""
    preview = " ".join(_homework_text(value).split())
    if len(preview) <= length:
        return preview
    return f"{preview[: length - 1].rstrip()}..."


def _sorted_homeworks(data: dict[str, Any]) -> list[dict[str, Any]]:
    """Return homeworks sorted with open tasks first and nearest deadlines first."""
    return sorted(
        data.get("homeworks", {}).get("Homeworks", []),
        key=lambda homework: (
            bool(homework.get("Closed", False)),
            bool(homework.get("Done", False)),
            _homework_sort_value(homework.get("DateEnd")),
            _homework_sort_value(homework.get("DateStart")),
            ((homework.get("Subject") or {}).get("Name") or "").casefold(),
        ),
    )


def _serialize_homeworks(data: dict[str, Any]) -> dict[str, Any]:
    """Serialize homework data for the sidebar panel."""
    today = dt_util.now().date()
    items = _sorted_homeworks(data)
    open_items = [homework for homework in items if not homework.get("Closed", False)]

    return {
        "summary": {
            "total_homeworks": len(items),
            "actual_homeworks": len(open_items),
            "done_homeworks": sum(1 for homework in items if homework.get("Done")),
            "overdue_homeworks": sum(
                1
                for homework in open_items
                if (due_date := _parse_date(homework.get("DateEnd"))) is not None
                and due_date < today
            ),
            "due_today": sum(
                1
                for homework in open_items
                if (due_date := _parse_date(homework.get("DateEnd"))) is not None
                and due_date == today
            ),
        },
        "items": [_serialize_homework(homework, today) for homework in items],
    }


def _normalize_average_text(value: str | None) -> str | None:
    """Normalize Bakalari average text."""
    if value is None:
        return None

    stripped = value.strip()
    return stripped or None


def _sorted_marks(marks: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Return marks sorted from newest to oldest."""
    return sorted(
        marks,
        key=lambda mark: (
            _message_sort_value(mark.get("MarkDate")),
            _message_sort_value(mark.get("EditDate")),
        ),
        reverse=True,
    )


def _grade_subject_map(data: dict[str, Any]) -> dict[str, dict[str, Any]]:
    """Build grade subjects enriched with teacher metadata and marks."""
    subjects: dict[str, dict[str, Any]] = {}

    for item in data.get("subjects", {}).get("Subjects", []):
        subject_id = item.get("SubjectID")
        if not subject_id:
            continue

        subjects[subject_id] = {
            "subject_id": subject_id,
            "name": item.get("SubjectName"),
            "abbrev": item.get("SubjectAbbrev"),
            "teacher_name": item.get("TeacherName"),
            "teacher_abbrev": item.get("TeacherAbbrev"),
            "teacher_email": item.get("TeacherEmail"),
            "teacher_web": item.get("TeacherWeb"),
            "marks": [],
            "average_text": None,
            "temporary_mark": None,
            "subject_note": None,
            "temporary_mark_note": None,
            "points_only": None,
            "mark_prediction_enabled": None,
        }

    for group in data.get("marks", {}).get("Subjects", []):
        subject = group.get("Subject") or {}
        subject_id = subject.get("Id")
        if not subject_id:
            continue

        current = subjects.setdefault(
            subject_id,
            {
                "subject_id": subject_id,
                "name": subject.get("Name"),
                "abbrev": subject.get("Abbrev"),
                "teacher_name": None,
                "teacher_abbrev": None,
                "teacher_email": None,
                "teacher_web": None,
                "marks": [],
                "average_text": None,
                "temporary_mark": None,
                "subject_note": None,
                "temporary_mark_note": None,
                "points_only": None,
                "mark_prediction_enabled": None,
            },
        )

        current["name"] = current.get("name") or subject.get("Name")
        current["abbrev"] = current.get("abbrev") or subject.get("Abbrev")
        current["average_text"] = _normalize_average_text(group.get("AverageText"))
        current["temporary_mark"] = group.get("TemporaryMark") or None
        current["subject_note"] = group.get("SubjectNote") or None
        current["temporary_mark_note"] = group.get("TemporaryMarkNote") or None
        current["points_only"] = group.get("PointsOnly")
        current["mark_prediction_enabled"] = group.get("MarkPredictionEnabled")
        current["marks"] = _sorted_marks(group.get("Marks", []))

    return dict(
        sorted(
            subjects.items(),
            key=lambda item: ((item[1].get("name") or item[0]).casefold(), item[0]),
        )
    )


def _serialize_grades(data: dict[str, Any]) -> dict[str, Any]:
    """Serialize grades and per-subject averages for the sidebar panel."""
    subjects = list(_grade_subject_map(data).values())
    all_marks = [mark for subject in subjects for mark in subject["marks"]]

    return {
        "summary": {
            "total_subjects": len(subjects),
            "subjects_with_average": sum(1 for subject in subjects if subject.get("average_text")),
            "total_marks": len(all_marks),
            "new_marks": sum(1 for mark in all_marks if mark.get("IsNew")),
        },
        "items": [_serialize_grade_subject(subject) for subject in subjects],
    }


def _serialize_grade_subject(subject: dict[str, Any]) -> dict[str, Any]:
    """Serialize one subject with all marks for the grades panel."""
    marks = subject.get("marks", [])
    latest_mark = marks[0] if marks else None

    return {
        "subject_id": subject.get("subject_id"),
        "name": subject.get("name"),
        "abbrev": subject.get("abbrev"),
        "teacher_name": subject.get("teacher_name"),
        "teacher_abbrev": subject.get("teacher_abbrev"),
        "teacher_email": subject.get("teacher_email"),
        "teacher_web": subject.get("teacher_web"),
        "average_text": subject.get("average_text"),
        "temporary_mark": subject.get("temporary_mark"),
        "subject_note": subject.get("subject_note"),
        "temporary_mark_note": subject.get("temporary_mark_note"),
        "points_only": subject.get("points_only"),
        "mark_prediction_enabled": subject.get("mark_prediction_enabled"),
        "mark_count": len(marks),
        "new_marks": sum(1 for mark in marks if mark.get("IsNew")),
        "latest_mark": latest_mark.get("MarkText") if latest_mark else None,
        "latest_mark_date": latest_mark.get("MarkDate") if latest_mark else None,
        "marks": [_serialize_mark(mark) for mark in marks],
    }


def _serialize_mark(mark: dict[str, Any]) -> dict[str, Any]:
    """Serialize one mark for the grades panel."""
    return {
        "id": mark.get("Id"),
        "mark": mark.get("MarkText"),
        "caption": mark.get("Caption"),
        "theme": mark.get("Theme"),
        "type": mark.get("Type"),
        "type_note": mark.get("TypeNote"),
        "weight": mark.get("Weight"),
        "date": mark.get("MarkDate"),
        "edited": mark.get("EditDate"),
        "points": (mark.get("PointsText") or mark.get("MarkText"))
        if mark.get("IsPoints")
        else None,
        "max_points": mark.get("MaxPoints"),
        "calculated_mark": mark.get("CalculatedMarkText"),
        "class_rank": mark.get("ClassRankText"),
        "is_new": bool(mark.get("IsNew")),
        "is_points": bool(mark.get("IsPoints")),
        "confirmation_state": mark.get("MarkConfirmationState"),
        "confirmed_when": mark.get("ConfirmedWhen"),
        "confirmed_by": mark.get("ConfirmedBy"),
    }


def _serialize_homework(homework: dict[str, Any], today: date) -> dict[str, Any]:
    """Serialize one homework item for list and detail views."""
    due_date = _parse_date(homework.get("DateEnd"))

    return {
        "id": homework.get("ID"),
        "date_start": homework.get("DateStart"),
        "date_end": homework.get("DateEnd"),
        "subject": (homework.get("Subject") or {}).get("Name"),
        "subject_abbrev": (homework.get("Subject") or {}).get("Abbrev"),
        "teacher": (homework.get("Teacher") or {}).get("Name"),
        "teacher_abbrev": (homework.get("Teacher") or {}).get("Abbrev"),
        "class_abbrev": (homework.get("Class") or {}).get("Abbrev"),
        "group": (homework.get("Group") or {}).get("Name")
        or (homework.get("Group") or {}).get("Abbrev"),
        "content": _homework_text(homework.get("Content")),
        "content_preview": _homework_preview(homework.get("Content")),
        "notice": homework.get("Notice") or None,
        "done": bool(homework.get("Done")),
        "closed": bool(homework.get("Closed")),
        "finished": bool(homework.get("Finished")),
        "electronic": bool(homework.get("Electronic")),
        "hour": homework.get("Hour"),
        "is_overdue": due_date is not None
        and due_date < today
        and not homework.get("Closed", False),
        "is_due_today": due_date is not None
        and due_date == today
        and not homework.get("Closed", False),
        "attachments": [
            {
                "id": attachment.get("Id"),
                "name": attachment.get("Name"),
                "type": attachment.get("Type"),
                "size": attachment.get("Size"),
            }
            for attachment in homework.get("Attachments", [])
        ],
    }


def _coerce_api_list(value: Any) -> list[Any]:
    """Return a list from a Bakalari payload that may use $values wrappers."""
    if isinstance(value, list):
        return value
    if isinstance(value, dict) and isinstance(value.get("$values"), list):
        return value["$values"]
    return []


def _message_sort_value(value: str | None) -> datetime:
    """Return a stable sort key for Komens messages."""
    parsed = _parse_datetime(value)
    if parsed is not None:
        return parsed
    return datetime.min.replace(tzinfo=timezone.utc)


def _message_text(value: str | None) -> str:
    """Convert Komens HTML to readable plain text."""
    if not value:
        return ""

    normalized = MESSAGE_BREAK_RE.sub("\n", value)
    normalized = TAG_RE.sub(" ", normalized)
    normalized = html_lib.unescape(normalized)
    lines = [" ".join(line.split()) for line in normalized.split("\n")]
    return "\n".join(line for line in lines if line).strip()


def _message_preview(value: str | None, fallback: str | None, length: int = 180) -> str:
    """Return a short one-line Komens message preview."""
    preview = " ".join(_message_text(value).split()) or (fallback or "")
    if len(preview) <= length:
        return preview
    return f"{preview[: length - 1].rstrip()}..."


def _sorted_messages(messages: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Return messages sorted from newest to oldest."""
    return sorted(
        messages,
        key=lambda item: _message_sort_value(item.get("SentDate")),
        reverse=True,
    )


def _serialize_messages(data: dict[str, Any]) -> dict[str, Any]:
    """Serialize Komens messages for the sidebar panel."""
    received = _coerce_api_list(data.get("received_messages", {}).get("Messages"))
    noticeboard = _coerce_api_list(data.get("noticeboard_messages", {}).get("Messages"))
    sent = _coerce_api_list(data.get("sent_messages", {}).get("Messages"))

    items = _sorted_messages(
        [_serialize_message(message, "received") for message in received]
        + [_serialize_message(message, "noticeboard") for message in noticeboard]
        + [_serialize_message(message, "sent") for message in sent]
    )

    return {
        "summary": {
            "total_messages": len(items),
            "received_messages": len(received),
            "noticeboard_messages": len(noticeboard),
            "sent_messages": len(sent),
            "unread_received": int(data.get("unread_received_count", 0) or 0),
            "unread_noticeboard": int(data.get("unread_noticeboard_count", 0) or 0),
        },
        "items": items,
    }


def _serialize_message(message: dict[str, Any], source: str) -> dict[str, Any]:
    """Serialize one Komens message for list and detail views."""
    sender = message.get("Sender") or {}
    attachments = _coerce_api_list(message.get("Attachments"))
    recipients = _coerce_api_list(message.get("Recipients"))

    return {
        "uid": f"{source}:{message.get('Id')}",
        "id": message.get("Id"),
        "source": source,
        "title": message.get("Title") or "Zpráva",
        "sent_date": message.get("SentDate"),
        "sender": sender.get("Name"),
        "sender_type": sender.get("Type"),
        "type": message.get("Type"),
        "relevant_name": message.get("RelevantName"),
        "relevant_person_type": message.get("RelevantPersonType"),
        "read": bool(message.get("Read")),
        "confirmed": bool(message.get("Confirmed")),
        "can_answer": bool(message.get("CanAnswer")),
        "can_confirm": bool(message.get("CanConfirm")),
        "can_hide": bool(message.get("CanHide")),
        "hidden": bool(message.get("Hidden")),
        "date_from": message.get("DateFrom"),
        "date_to": message.get("DateTo"),
        "life_time": message.get("LifeTime"),
        "recipient_count": len(recipients),
        "text": _message_text(message.get("Text")),
        "text_preview": _message_preview(message.get("Text"), message.get("Title")),
        "attachments": [
            {
                "id": attachment.get("Id"),
                "name": attachment.get("Name"),
                "type": attachment.get("Type"),
                "size": attachment.get("Size"),
            }
            for attachment in attachments
        ],
    }


def _school_event_occurrences(
    data: dict[str, Any], week_start: date, week_end: date
) -> list[dict[str, Any]]:
    """Return concrete school-event occurrences for the requested week."""
    occurrences: list[dict[str, Any]] = []

    for event in data.get("events", {}).get("Events", []):
        title = event.get("Title")
        description = event.get("Description") or event.get("Note")
        for time_item in event.get("Times", []):
            start = _parse_datetime(time_item.get("IntervalStartTime")) or _parse_datetime(
                time_item.get("StartTime")
            )
            end = _parse_datetime(time_item.get("IntervalEndTime")) or _parse_datetime(
                time_item.get("EndTime")
            )
            if start is None or end is None:
                continue

            if not (week_start <= start.date() <= week_end):
                continue

            occurrences.append(
                {
                    "title": title,
                    "description": description,
                    "start": start,
                    "end": end,
                }
            )

    return occurrences


def _matching_school_event(
    lesson: dict[str, Any], event_occurrences: list[dict[str, Any]]
) -> dict[str, Any] | None:
    """Return the overlapping school event for a generic timetable action."""
    if lesson.get("subject") != "Školní akce" and (lesson.get("change") or {}).get("TypeName") != "Školní akce":
        return None

    lesson_date = _parse_date(lesson.get("date"))
    lesson_start_time = _parse_time(lesson.get("begin_time"))
    lesson_end_time = _parse_time(lesson.get("end_time"))
    if lesson_date is None or lesson_start_time is None or lesson_end_time is None:
        return None

    for occurrence in event_occurrences:
        if occurrence["start"].date() != lesson_date:
            continue

        occurrence_start = occurrence["start"].timetz().replace(tzinfo=None)
        occurrence_end = occurrence["end"].timetz().replace(tzinfo=None)
        if occurrence_start < lesson_end_time and occurrence_end > lesson_start_time:
            return occurrence

    return None
