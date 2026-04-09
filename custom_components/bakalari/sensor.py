"""Sensors for the Bakalari integration."""

from __future__ import annotations

from datetime import date, datetime, time, timezone
import html
import re
from typing import Any

from homeassistant.components.sensor import SensorEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity
from homeassistant.util import slugify
from homeassistant.util import dt as dt_util

from .const import ATTRIBUTION, DOMAIN, HOMEWORKS_ATTRIBUTE_LIMIT, MANUFACTURER
from .coordinator import BakalariDataUpdateCoordinator

TAG_RE = re.compile(r"<[^>]+>")
SPACE_RE = re.compile(r"\s+")


def _module_rights(data: dict[str, Any]) -> dict[str, set[str]]:
    """Return module rights stored in coordinator data."""
    return data.get("module_rights", {})


def _parse_datetime(value: str | None) -> datetime | None:
    """Parse a Bakalari datetime string."""
    if not value:
        return None
    return dt_util.parse_datetime(value)


def _datetime_sort_value(value: str | None) -> datetime:
    """Return a sortable datetime for API payload items."""
    parsed = _parse_datetime(value)
    if parsed is not None:
        return parsed
    return datetime.min.replace(tzinfo=timezone.utc)


def _normalize_average_text(value: str | None) -> str | None:
    """Strip whitespace around Bakalari average values."""
    if value is None:
        return None
    stripped = value.strip()
    return stripped or None


def _html_to_text(value: str | None) -> str:
    """Convert simple HTML content to readable plain text."""
    if not value:
        return ""
    text = TAG_RE.sub(" ", value)
    text = html.unescape(text)
    return SPACE_RE.sub(" ", text).strip()


def _sorted_messages(messages: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Return Komens messages sorted from newest to oldest."""
    return sorted(
        messages,
        key=lambda item: _datetime_sort_value(item.get("SentDate")),
        reverse=True,
    )


def _sorted_homeworks(homeworks: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Return homeworks sorted with open tasks first and nearest due dates first."""
    return sorted(
        homeworks,
        key=lambda item: (
            bool(item.get("Closed", False)),
            _datetime_sort_value(item.get("DateEnd")),
            _datetime_sort_value(item.get("DateStart")),
        ),
    )


def _all_homeworks(data: dict[str, Any]) -> list[dict[str, Any]]:
    """Return all homework items sorted for display."""
    return _sorted_homeworks(data.get("homeworks", {}).get("Homeworks", []))


def _open_homeworks(data: dict[str, Any]) -> list[dict[str, Any]]:
    """Return open homework items."""
    return [
        homework
        for homework in _all_homeworks(data)
        if not homework.get("Closed", False)
    ]


def _homework_text(value: str | None) -> str:
    """Normalize homework content text to one compact line."""
    if not value:
        return ""
    return SPACE_RE.sub(" ", value.replace("/n", " ").replace("\n", " ")).strip()


def _homework_preview(value: str | None, length: int = 180) -> str:
    """Return a short preview of homework content."""
    text = _homework_text(value)
    if len(text) <= length:
        return text
    return f"{text[: length - 1].rstrip()}..."


def _homework_summary(homework: dict[str, Any]) -> dict[str, Any]:
    """Return a compact homework summary."""
    return {
        "id": homework.get("ID"),
        "date_start": homework.get("DateStart"),
        "date_end": homework.get("DateEnd"),
        "subject": (homework.get("Subject") or {}).get("Name"),
        "subject_abbrev": (homework.get("Subject") or {}).get("Abbrev"),
        "teacher": (homework.get("Teacher") or {}).get("Name"),
        "class": (homework.get("Class") or {}).get("Abbrev"),
        "group": (homework.get("Group") or {}).get("Name"),
        "content_preview": _homework_preview(homework.get("Content")),
        "notice": homework.get("Notice") or None,
        "done": homework.get("Done"),
        "closed": homework.get("Closed"),
        "finished": homework.get("Finished"),
        "electronic": homework.get("Electronic"),
        "hour": homework.get("Hour"),
        "attachments_count": len(homework.get("Attachments", [])),
    }


def _homework_detail(homework: dict[str, Any]) -> dict[str, Any]:
    """Return detailed homework data for the nearest task."""
    return {
        **_homework_summary(homework),
        "content": _homework_text(homework.get("Content")),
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


def _build_subject_map(data: dict[str, Any]) -> dict[str, dict[str, Any]]:
    """Build a subject map enriched with marks and teacher metadata."""
    subject_map: dict[str, dict[str, Any]] = {}

    for item in data.get("subjects", {}).get("Subjects", []):
        subject_id = item.get("SubjectID")
        if not subject_id:
            continue
        subject_map[subject_id] = {
            "subject_id": subject_id,
            "name": item.get("SubjectName"),
            "abbrev": item.get("SubjectAbbrev"),
            "teacher_name": item.get("TeacherName"),
            "teacher_abbrev": item.get("TeacherAbbrev"),
            "teacher_email": item.get("TeacherEmail"),
            "teacher_web": item.get("TeacherWeb"),
            "teacher_school_phone": item.get("TeacherSchoolPhone"),
            "teacher_home_phone": item.get("TeacherHomePhone"),
            "teacher_mobile_phone": item.get("TeacherMobilePhone"),
            "marks": [],
            "average_text": None,
            "temporary_mark": None,
            "subject_note": None,
            "temporary_mark_note": None,
            "points_only": None,
            "mark_prediction_enabled": None,
        }

    for group in data.get("marks", {}).get("Subjects", []):
        subject = group.get("Subject", {})
        subject_id = subject.get("Id")
        if not subject_id:
            continue

        current = subject_map.setdefault(
            subject_id,
            {
                "subject_id": subject_id,
                "name": subject.get("Name"),
                "abbrev": subject.get("Abbrev"),
                "teacher_name": None,
                "teacher_abbrev": None,
                "teacher_email": None,
                "teacher_web": None,
                "teacher_school_phone": None,
                "teacher_home_phone": None,
                "teacher_mobile_phone": None,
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
        current["marks"] = sorted(
            group.get("Marks", []),
            key=lambda mark: (
                _datetime_sort_value(mark.get("MarkDate")),
                _datetime_sort_value(mark.get("EditDate")),
            ),
            reverse=True,
        )

    return dict(
        sorted(
            subject_map.items(),
            key=lambda item: (item[1].get("name") or item[0]).lower(),
        )
    )


def _flatten_marks(data: dict[str, Any]) -> list[dict[str, Any]]:
    """Flatten subject-grouped marks into one ordered list."""
    marks: list[dict[str, Any]] = []
    for subject in _build_subject_map(data).values():
        for mark in subject["marks"]:
            marks.append(
                {
                    **mark,
                    "SubjectName": subject.get("name"),
                    "SubjectAbbrev": subject.get("abbrev"),
                }
            )

    return sorted(
        marks,
        key=lambda mark: (
            _datetime_sort_value(mark.get("MarkDate")),
            _datetime_sort_value(mark.get("EditDate")),
        ),
        reverse=True,
    )


def _compact_mark(mark: dict[str, Any]) -> dict[str, Any]:
    """Return a compact mark payload for state attributes."""
    return {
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
        "is_new": mark.get("IsNew"),
        "is_points": mark.get("IsPoints"),
        "confirmation_state": mark.get("MarkConfirmationState"),
        "confirmed_when": mark.get("ConfirmedWhen"),
        "confirmed_by": mark.get("ConfirmedBy"),
    }


def _message_summary(message: dict[str, Any]) -> dict[str, Any]:
    """Return a lightweight Komens payload for summary attributes."""
    return {
        "id": message.get("Id"),
        "title": message.get("Title"),
        "sent_date": message.get("SentDate"),
        "sender": (message.get("Sender") or {}).get("Name"),
        "sender_type": (message.get("Sender") or {}).get("Type"),
        "type": message.get("Type"),
        "read": message.get("Read"),
        "confirmed": message.get("Confirmed"),
        "can_answer": message.get("CanAnswer"),
        "can_hide": message.get("CanHide"),
        "relevant_name": message.get("RelevantName"),
    }


def _message_detail(message: dict[str, Any]) -> dict[str, Any]:
    """Return a detailed Komens payload for the latest message sensor."""
    return {
        **_message_summary(message),
        "text": _html_to_text(message.get("Text")),
        "text_html": message.get("Text"),
        "attachments": message.get("Attachments", []),
    }


def _parse_time(value: str | None) -> time | None:
    """Parse a Bakalari time string."""
    if not value:
        return None
    try:
        return time.fromisoformat(value)
    except ValueError:
        parts = value.split(":")
        if len(parts) not in (2, 3):
            return None

        try:
            hour = int(parts[0])
            minute = int(parts[1])
            second = int(parts[2]) if len(parts) == 3 else 0
            return time(hour=hour, minute=minute, second=second)
        except ValueError:
            return None


def _parse_date(value: str | None) -> date | None:
    """Parse a Bakalari date or datetime string and return the date portion."""
    parsed = _parse_datetime(value)
    if parsed is None:
        return None
    return parsed.date()


def _combine_local_datetime(day: date | None, clock: str | None) -> datetime | None:
    """Combine a local date and time into one timezone-aware datetime."""
    if day is None:
        return None

    parsed_time = _parse_time(clock)
    if parsed_time is None:
        return None

    local_tz = dt_util.now().tzinfo or timezone.utc
    return datetime.combine(day, parsed_time, tzinfo=local_tz)


def _reference_map(items: list[dict[str, Any]]) -> dict[Any, dict[str, Any]]:
    """Build a lookup dictionary for Bakalari reference lists."""
    result: dict[Any, dict[str, Any]] = {}
    for item in items:
        if "Id" not in item or item.get("Id") is None:
            continue
        result[item["Id"]] = item
    return result


def _sorted_timetable_days(data: dict[str, Any]) -> list[dict[str, Any]]:
    """Return timetable days sorted by date."""
    return sorted(
        data.get("timetable", {}).get("Days", []),
        key=lambda day: _parse_date(day.get("Date")) or date.max,
    )


def _today_timetable_day(data: dict[str, Any]) -> dict[str, Any] | None:
    """Return the timetable day for today."""
    today = dt_util.now().date()
    for day in _sorted_timetable_days(data):
        if _parse_date(day.get("Date")) == today:
            return day
    return None


def _timetable_change_summary(change: dict[str, Any] | None) -> dict[str, Any] | None:
    """Return a compact summary of a timetable change."""
    if not change:
        return None

    change_subject = change.get("ChangeSubject") or {}
    return {
        "change_type": change.get("ChangeType"),
        "type_name": change.get("TypeName"),
        "type_abbrev": change.get("TypeAbbrev"),
        "description": change.get("Description"),
        "time": change.get("Time"),
        "hours": change.get("Hours"),
        "day": change.get("Day"),
        "subject": change_subject.get("Name"),
        "subject_abbrev": change_subject.get("Abbrev"),
    }


def _timetable_lessons_for_day(
    data: dict[str, Any], day: dict[str, Any] | None
) -> list[dict[str, Any]]:
    """Return lessons for one timetable day."""
    if day is None:
        return []

    payload = data.get("timetable", {})
    hours = _reference_map(payload.get("Hours", []))
    subjects = _reference_map(payload.get("Subjects", []))
    teachers = _reference_map(payload.get("Teachers", []))
    rooms = _reference_map(payload.get("Rooms", []))
    lesson_date = _parse_date(day.get("Date"))

    atoms = sorted(
        day.get("Atoms", []),
        key=lambda atom: (
            _combine_local_datetime(
                lesson_date,
                (hours.get(atom.get("HourId")) or {}).get("BeginTime"),
            )
            or datetime.max.replace(tzinfo=timezone.utc)
        ),
    )

    lessons: list[dict[str, Any]] = []
    for atom in atoms:
        hour = hours.get(atom.get("HourId")) or {}
        subject = subjects.get(atom.get("SubjectId")) or {}
        teacher = teachers.get(atom.get("TeacherId")) or {}
        room = rooms.get(atom.get("RoomId")) or {}
        change = atom.get("Change") or {}
        change_subject = change.get("ChangeSubject") or {}
        start = _combine_local_datetime(lesson_date, hour.get("BeginTime"))
        end = _combine_local_datetime(lesson_date, hour.get("EndTime"))

        lessons.append(
            {
                "date": day.get("Date"),
                "day_type": day.get("DayType"),
                "hour_id": atom.get("HourId"),
                "hour": hour.get("Caption"),
                "start": start.isoformat() if start else None,
                "end": end.isoformat() if end else None,
                "begin_time": hour.get("BeginTime"),
                "end_time": hour.get("EndTime"),
                "subject": subject.get("Name")
                or change_subject.get("Name")
                or change.get("TypeName"),
                "subject_abbrev": subject.get("Abbrev")
                or change_subject.get("Abbrev")
                or change.get("TypeAbbrev"),
                "teacher": teacher.get("Name") or None,
                "teacher_abbrev": teacher.get("Abbrev") or None,
                "room": room.get("Abbrev") or room.get("Name") or None,
                "theme": atom.get("Theme") or None,
                "notice": atom.get("Notice") or None,
                "lesson_release": atom.get("LessonRelease"),
                "homework_ids": atom.get("HomeworkIds", []),
                "change": _timetable_change_summary(change),
                "is_canceled": change.get("ChangeType") == "Canceled",
            }
        )

    return lessons


def _all_timetable_lessons(data: dict[str, Any]) -> list[dict[str, Any]]:
    """Return lessons across all currently loaded timetable days."""
    lessons: list[dict[str, Any]] = []
    for day in _sorted_timetable_days(data):
        lessons.extend(_timetable_lessons_for_day(data, day))
    return lessons


def _current_or_next_lesson(data: dict[str, Any]) -> tuple[str | None, dict[str, Any] | None]:
    """Return the current lesson if one is active, otherwise the next lesson."""
    now = dt_util.now()

    for lesson in _all_timetable_lessons(data):
        if lesson.get("is_canceled"):
            continue

        start = _parse_datetime(lesson.get("start"))
        end = _parse_datetime(lesson.get("end"))
        if start is None or end is None:
            continue

        if start <= now < end:
            return "current", lesson

        if start > now:
            return "next", lesson

    return None, None


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up Bakalari sensors from a config entry."""
    coordinator: BakalariDataUpdateCoordinator = hass.data[DOMAIN][entry.entry_id]
    data = coordinator.data
    module_rights = _module_rights(data)

    entities: list[SensorEntity] = [BakalariOverviewSensor(coordinator, entry)]

    if "Marks" in module_rights and "ShowMarks" in module_rights["Marks"]:
        entities.append(BakalariLatestGradeSensor(coordinator, entry))

    if "Homeworks" in module_rights and "ShowHomeworks" in module_rights["Homeworks"]:
        entities.append(BakalariHomeworksSensor(coordinator, entry))

    if "Timetable" in module_rights and "ShowTimetable" in module_rights["Timetable"]:
        entities.append(BakalariTodayTimetableSensor(coordinator, entry))
        entities.append(BakalariNextLessonSensor(coordinator, entry))

    if "Komens" in module_rights:
        komens_rights = module_rights["Komens"]
        if "ShowReceivedMessages" in komens_rights or "ShowNoticeBoardMessages" in komens_rights:
            entities.append(BakalariUnreadMessagesSensor(coordinator, entry))
            entities.append(BakalariLatestMessageSensor(coordinator, entry))

    for subject_id in _build_subject_map(data):
        entities.append(BakalariSubjectSensor(coordinator, entry, subject_id))

    async_add_entities(entities)


class BakalariBaseEntity(CoordinatorEntity[BakalariDataUpdateCoordinator], SensorEntity):
    """Base entity for Bakalari sensors."""

    _attr_attribution = ATTRIBUTION
    _attr_has_entity_name = True

    def __init__(self, coordinator: BakalariDataUpdateCoordinator, entry: ConfigEntry) -> None:
        """Initialize the entity."""
        super().__init__(coordinator)
        self.entry = entry

    @property
    def _user(self) -> dict[str, Any]:
        """Return the current Bakalari user payload."""
        return self.coordinator.data["user"]

    @property
    def device_info(self) -> DeviceInfo:
        """Return device info for the child/account."""
        user = self._user
        school_name = user.get("SchoolOrganizationName") or "Bakalari"
        full_name = user.get("FullName") or self.entry.title
        user_uid = user.get("UserUID") or self.entry.entry_id

        return DeviceInfo(
            identifiers={(DOMAIN, user_uid)},
            manufacturer=MANUFACTURER,
            model=school_name,
            name=full_name,
            configuration_url=self.coordinator.client.base_url,
        )


class BakalariOverviewSensor(BakalariBaseEntity):
    """Overall child/account overview."""

    _attr_icon = "mdi:school"
    _attr_name = "Overview"

    def __init__(self, coordinator: BakalariDataUpdateCoordinator, entry: ConfigEntry) -> None:
        """Initialize the overview sensor."""
        super().__init__(coordinator, entry)
        user_uid = coordinator.data["user"].get("UserUID", entry.entry_id)
        self._attr_unique_id = f"{user_uid}_overview"

    @property
    def native_value(self) -> int:
        """Return the total mark count."""
        return len(_flatten_marks(self.coordinator.data))

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        """Return overview attributes."""
        user = self._user
        all_marks = _flatten_marks(self.coordinator.data)
        latest_mark = all_marks[0] if all_marks else None
        subjects = _build_subject_map(self.coordinator.data)
        open_homeworks = _open_homeworks(self.coordinator.data)
        next_homework = open_homeworks[0] if open_homeworks else None

        return {
            "full_name": user.get("FullName"),
            "school": user.get("SchoolOrganizationName"),
            "class": (user.get("Class") or {}).get("Abbrev"),
            "class_name": (user.get("Class") or {}).get("Name"),
            "user_type": user.get("UserTypeText") or user.get("UserType"),
            "study_year": user.get("StudyYear"),
            "total_subjects": len(subjects),
            "total_marks": len(all_marks),
            "new_marks": sum(1 for mark in all_marks if mark.get("IsNew")),
            "latest_mark_subject": latest_mark.get("SubjectName") if latest_mark else None,
            "latest_mark_value": latest_mark.get("MarkText") if latest_mark else None,
            "latest_mark_date": latest_mark.get("MarkDate") if latest_mark else None,
            "actual_homeworks_count": int(self.coordinator.data.get("actual_homeworks_count", 0)),
            "next_homework_due_date": next_homework.get("DateEnd") if next_homework else None,
            "next_homework_subject": (next_homework.get("Subject") or {}).get("Name")
            if next_homework
            else None,
            "next_homework_preview": _homework_preview(next_homework.get("Content"))
            if next_homework
            else None,
            "enabled_modules": sorted(_module_rights(self.coordinator.data)),
            "subjects": [
                {
                    "subject_id": subject["subject_id"],
                    "name": subject.get("name"),
                    "average_text": subject.get("average_text"),
                    "temporary_mark": subject.get("temporary_mark"),
                    "mark_count": len(subject["marks"]),
                    "latest_mark": subject["marks"][0].get("MarkText") if subject["marks"] else None,
                    "latest_mark_date": subject["marks"][0].get("MarkDate") if subject["marks"] else None,
                }
                for subject in subjects.values()
            ],
        }


class BakalariLatestGradeSensor(BakalariBaseEntity):
    """Latest mark across all subjects."""

    _attr_icon = "mdi:grade"
    _attr_name = "Latest grade"

    def __init__(self, coordinator: BakalariDataUpdateCoordinator, entry: ConfigEntry) -> None:
        """Initialize the latest grade sensor."""
        super().__init__(coordinator, entry)
        user_uid = coordinator.data["user"].get("UserUID", entry.entry_id)
        self._attr_unique_id = f"{user_uid}_latest_grade"

    @property
    def native_value(self) -> str | None:
        """Return the latest grade value."""
        latest = next(iter(_flatten_marks(self.coordinator.data)), None)
        if latest is None:
            return None
        return latest.get("MarkText")

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        """Return attributes for the latest mark."""
        latest = next(iter(_flatten_marks(self.coordinator.data)), None)
        if latest is None:
            return {}

        return {
            "subject": latest.get("SubjectName"),
            "subject_abbrev": latest.get("SubjectAbbrev"),
            "caption": latest.get("Caption"),
            "theme": latest.get("Theme"),
            "date": latest.get("MarkDate"),
            "edited": latest.get("EditDate"),
            "type": latest.get("Type"),
            "type_note": latest.get("TypeNote"),
            "weight": latest.get("Weight"),
            "is_new": latest.get("IsNew"),
            "is_points": latest.get("IsPoints"),
            "points_text": latest.get("PointsText"),
            "max_points": latest.get("MaxPoints"),
            "calculated_mark": latest.get("CalculatedMarkText"),
            "class_rank": latest.get("ClassRankText"),
            "confirmation_state": latest.get("MarkConfirmationState"),
            "confirmed_when": latest.get("ConfirmedWhen"),
            "confirmed_by": latest.get("ConfirmedBy"),
        }


class BakalariHomeworksSensor(BakalariBaseEntity):
    """Open homework count and compact homework overview."""

    _attr_icon = "mdi:clipboard-text-clock"
    _attr_name = "Actual homeworks"

    def __init__(self, coordinator: BakalariDataUpdateCoordinator, entry: ConfigEntry) -> None:
        """Initialize the homeworks sensor."""
        super().__init__(coordinator, entry)
        user_uid = coordinator.data["user"].get("UserUID", entry.entry_id)
        self._attr_unique_id = f"{user_uid}_actual_homeworks"

    @property
    def native_value(self) -> int:
        """Return the count of open homeworks."""
        return int(self.coordinator.data.get("actual_homeworks_count", 0))

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        """Return homework attributes."""
        today = dt_util.now().date()
        all_homeworks = _all_homeworks(self.coordinator.data)
        open_homeworks = _open_homeworks(self.coordinator.data)
        next_homework = open_homeworks[0] if open_homeworks else None

        return {
            "total_homeworks": len(all_homeworks),
            "actual_homeworks": len(open_homeworks),
            "done_homeworks": sum(1 for homework in all_homeworks if homework.get("Done")),
            "overdue_homeworks": sum(
                1
                for homework in open_homeworks
                if (parsed := _parse_datetime(homework.get("DateEnd"))) is not None
                and parsed.date() < today
            ),
            "due_today": sum(
                1
                for homework in open_homeworks
                if (parsed := _parse_datetime(homework.get("DateEnd"))) is not None
                and parsed.date() == today
            ),
            "next_due_date": next_homework.get("DateEnd") if next_homework else None,
            "next_homework": _homework_detail(next_homework) if next_homework else None,
            "upcoming_homeworks": [
                _homework_summary(homework)
                for homework in open_homeworks[:HOMEWORKS_ATTRIBUTE_LIMIT]
            ],
        }


class BakalariTodayTimetableSensor(BakalariBaseEntity):
    """Today's timetable overview."""

    _attr_icon = "mdi:calendar-today"
    _attr_name = "Today's timetable"

    def __init__(self, coordinator: BakalariDataUpdateCoordinator, entry: ConfigEntry) -> None:
        """Initialize the timetable sensor."""
        super().__init__(coordinator, entry)
        user_uid = coordinator.data["user"].get("UserUID", entry.entry_id)
        self._attr_unique_id = f"{user_uid}_today_timetable"

    @property
    def native_value(self) -> int:
        """Return the number of lessons scheduled for today."""
        day = _today_timetable_day(self.coordinator.data)
        return len(_timetable_lessons_for_day(self.coordinator.data, day))

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        """Return today's timetable details."""
        today = dt_util.now().date()
        day = _today_timetable_day(self.coordinator.data)
        lessons = _timetable_lessons_for_day(self.coordinator.data, day)

        return {
            "date": day.get("Date") if day else today.isoformat(),
            "day_type": day.get("DayType") if day else "Undefined",
            "day_description": (day.get("DayDescription") or None) if day else None,
            "total_lessons": len(lessons),
            "changes_count": sum(1 for lesson in lessons if lesson.get("change")),
            "canceled_lessons": sum(1 for lesson in lessons if lesson.get("is_canceled")),
            "lessons": lessons,
        }


class BakalariNextLessonSensor(BakalariBaseEntity):
    """Current or next upcoming lesson."""

    _attr_icon = "mdi:clock-time-four-outline"
    _attr_name = "Next lesson"

    def __init__(self, coordinator: BakalariDataUpdateCoordinator, entry: ConfigEntry) -> None:
        """Initialize the next lesson sensor."""
        super().__init__(coordinator, entry)
        user_uid = coordinator.data["user"].get("UserUID", entry.entry_id)
        self._attr_unique_id = f"{user_uid}_next_lesson"

    @property
    def native_value(self) -> str:
        """Return the current or next lesson title."""
        _, lesson = _current_or_next_lesson(self.coordinator.data)
        if lesson is None:
            return "No upcoming lesson"
        return lesson.get("subject")

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        """Return details for the current or next lesson."""
        status, lesson = _current_or_next_lesson(self.coordinator.data)
        if lesson is None:
            return {"status": "none"}

        return {
            "status": status,
            **lesson,
        }


class BakalariUnreadMessagesSensor(BakalariBaseEntity):
    """Unread Komens messages sensor."""

    _attr_icon = "mdi:email-badge"
    _attr_name = "Unread messages"

    def __init__(self, coordinator: BakalariDataUpdateCoordinator, entry: ConfigEntry) -> None:
        """Initialize the unread messages sensor."""
        super().__init__(coordinator, entry)
        user_uid = coordinator.data["user"].get("UserUID", entry.entry_id)
        self._attr_unique_id = f"{user_uid}_unread_messages"

    @property
    def native_value(self) -> int:
        """Return the unread received message count."""
        return int(self.coordinator.data.get("unread_received_count", 0)) + int(
            self.coordinator.data.get("unread_noticeboard_count", 0)
        )

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        """Return message attributes."""
        limit = min(self.coordinator.runtime_config.recent_messages_limit, 5)
        received = _sorted_messages(
            self.coordinator.data.get("received_messages", {}).get("Messages", [])
        )
        sent = _sorted_messages(
            self.coordinator.data.get("sent_messages", {}).get("Messages", [])
        )
        noticeboard = _sorted_messages(
            self.coordinator.data.get("noticeboard_messages", {}).get("Messages", [])
        )

        return {
            "unread_noticeboard": int(self.coordinator.data.get("unread_noticeboard_count", 0)),
            "received_total": len(received),
            "sent_total": len(sent),
            "noticeboard_total": len(noticeboard),
            "recent_received_messages": [_message_summary(message) for message in received[:limit]],
            "recent_sent_messages": [_message_summary(message) for message in sent[:limit]],
            "recent_noticeboard_messages": [_message_summary(message) for message in noticeboard[:limit]],
        }


class BakalariLatestMessageSensor(BakalariBaseEntity):
    """Latest received or noticeboard Komens message."""

    _attr_icon = "mdi:message-text"
    _attr_name = "Latest message"

    def __init__(self, coordinator: BakalariDataUpdateCoordinator, entry: ConfigEntry) -> None:
        """Initialize the latest message sensor."""
        super().__init__(coordinator, entry)
        user_uid = coordinator.data["user"].get("UserUID", entry.entry_id)
        self._attr_unique_id = f"{user_uid}_latest_message"

    def _latest_message(self) -> dict[str, Any] | None:
        """Return the latest message across visible Komens lists."""
        messages = _sorted_messages(
            self.coordinator.data.get("received_messages", {}).get("Messages", [])
            + self.coordinator.data.get("noticeboard_messages", {}).get("Messages", [])
        )
        return messages[0] if messages else None

    @property
    def native_value(self) -> str | None:
        """Return the latest message title."""
        latest = self._latest_message()
        if latest is None:
            return None
        return latest.get("Title")

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        """Return the latest message details."""
        latest = self._latest_message()
        if latest is None:
            return {}
        return _message_detail(latest)


class BakalariSubjectSensor(BakalariBaseEntity):
    """One sensor per subject."""

    _attr_icon = "mdi:book-education"

    def __init__(
        self,
        coordinator: BakalariDataUpdateCoordinator,
        entry: ConfigEntry,
        subject_id: str,
    ) -> None:
        """Initialize the subject sensor."""
        super().__init__(coordinator, entry)
        self.subject_id = subject_id
        subject = _build_subject_map(coordinator.data).get(subject_id, {})
        subject_name = subject.get("name") or subject.get("abbrev") or subject_id
        user_uid = coordinator.data["user"].get("UserUID", entry.entry_id)
        self._attr_unique_id = f"{user_uid}_subject_{slugify(subject_id)}"
        self._attr_name = subject_name

    def _subject(self) -> dict[str, Any]:
        """Return the current subject data."""
        return _build_subject_map(self.coordinator.data).get(self.subject_id, {})

    @property
    def native_value(self) -> str | None:
        """Return the current subject state."""
        subject = self._subject()
        if not subject:
            return None

        average_text = subject.get("average_text")
        if average_text:
            return average_text

        temporary_mark = subject.get("temporary_mark")
        if temporary_mark:
            return temporary_mark

        marks = subject.get("marks", [])
        if marks:
            return marks[0].get("MarkText")

        return None

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        """Return detailed subject attributes."""
        subject = self._subject()
        if not subject:
            return {}

        marks = subject.get("marks", [])
        limit = self.coordinator.runtime_config.recent_marks_limit
        latest_mark = marks[0] if marks else None

        return {
            "subject_id": subject.get("subject_id"),
            "subject_abbrev": subject.get("abbrev"),
            "teacher_name": subject.get("teacher_name"),
            "teacher_abbrev": subject.get("teacher_abbrev"),
            "teacher_email": subject.get("teacher_email"),
            "teacher_web": subject.get("teacher_web"),
            "teacher_school_phone": subject.get("teacher_school_phone"),
            "teacher_home_phone": subject.get("teacher_home_phone"),
            "teacher_mobile_phone": subject.get("teacher_mobile_phone"),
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
            "latest_mark_caption": latest_mark.get("Caption") if latest_mark else None,
            "recent_marks": [_compact_mark(mark) for mark in marks[:limit]],
        }

    @callback
    def _handle_coordinator_update(self) -> None:
        """Update entity name if the subject label changes."""
        subject = self._subject()
        subject_name = subject.get("name") or subject.get("abbrev") or self.subject_id
        self._attr_name = subject_name
        self.async_write_ha_state()
