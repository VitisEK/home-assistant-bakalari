"""Calendar platform for the Bakalari integration."""

from __future__ import annotations

from datetime import date, datetime, time, timezone
from typing import Any

from homeassistant.components.calendar import CalendarEntity, CalendarEvent
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity
from homeassistant.util import dt as dt_util

from .const import ATTRIBUTION, DOMAIN, MANUFACTURER
from .coordinator import BakalariDataUpdateCoordinator


def _module_rights(data: dict[str, Any]) -> dict[str, set[str]]:
    """Return module rights stored in coordinator data."""
    return data.get("module_rights", {})


def _parse_datetime(value: str | None) -> datetime | None:
    """Parse a Bakalari datetime string."""
    if not value:
        return None
    return dt_util.parse_datetime(value)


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


def _compact_text(value: str | None) -> str | None:
    """Normalize simple text values."""
    if value is None:
        return None

    compact = " ".join(value.split())
    return compact or None


def _join_labels(items: list[dict[str, Any]]) -> str | None:
    """Join names or abbreviations from a Bakalari list."""
    labels = [
        item.get("Abbrev") or item.get("Name")
        for item in items
        if item.get("Abbrev") or item.get("Name")
    ]
    return ", ".join(labels) or None


def _reference_map(items: list[dict[str, Any]]) -> dict[Any, dict[str, Any]]:
    """Build a lookup dictionary for Bakalari reference lists."""
    result: dict[Any, dict[str, Any]] = {}
    for item in items:
        if "Id" not in item or item.get("Id") is None:
            continue
        result[item["Id"]] = item
    return result


def _event_description(event: dict[str, Any]) -> str | None:
    """Build a readable event description."""
    parts = [
        _compact_text(event.get("Description")),
        _compact_text(event.get("Note")),
    ]

    if event_type := (event.get("EventType") or {}).get("Name"):
        parts.append(f"Typ: {event_type}")
    if classes := _join_labels(event.get("Classes", [])):
        parts.append(f"Třídy: {classes}")
    if teachers := _join_labels(event.get("Teachers", [])):
        parts.append(f"Učitelé: {teachers}")
    if rooms := _join_labels(event.get("Rooms", [])):
        parts.append(f"Místnosti: {rooms}")

    description = "\n".join(part for part in parts if part)
    return description or None


def _event_location(event: dict[str, Any]) -> str | None:
    """Return a compact event location."""
    return _join_labels(event.get("Rooms", []))


def _calendar_event_from_occurrence(
    event: dict[str, Any], occurrence: dict[str, Any], occurrence_index: int
) -> CalendarEvent | None:
    """Build one Home Assistant calendar event from one Bakalari occurrence."""
    whole_day = bool(occurrence.get("WholeDay"))
    start_dt = _parse_datetime(occurrence.get("IntervalStartTime")) or _parse_datetime(
        occurrence.get("StartTime")
    )
    end_dt = _parse_datetime(occurrence.get("IntervalEndTime")) or _parse_datetime(
        occurrence.get("EndTime")
    )
    interval_date = _parse_datetime(occurrence.get("IntervalDate"))

    if whole_day:
        if start_dt is not None:
            start: date | datetime = dt_util.as_local(start_dt).date()
        elif interval_date is not None:
            start = dt_util.as_local(interval_date).date()
        else:
            return None

        if end_dt is not None:
            end: date | datetime = dt_util.as_local(end_dt).date()
        else:
            end = start
    else:
        if start_dt is None:
            return None
        if end_dt is None:
            end_dt = start_dt

        start = dt_util.as_local(start_dt)
        end = dt_util.as_local(end_dt)

    return CalendarEvent(
        summary=event.get("Title") or "Událost",
        start=start,
        end=end,
        description=_event_description(event),
        location=_event_location(event),
        uid=f"{event.get('Id')}-{occurrence_index}",
    )


def _event_calendar_events(data: dict[str, Any]) -> list[CalendarEvent]:
    """Return all loaded school event calendar entries sorted by start."""
    events: list[CalendarEvent] = []
    for event in data.get("events", {}).get("Events", []):
        for occurrence_index, occurrence in enumerate(event.get("Times", []), start=1):
            calendar_event = _calendar_event_from_occurrence(event, occurrence, occurrence_index)
            if calendar_event is not None:
                events.append(calendar_event)

    return sorted(
        events,
        key=lambda item: (
            item.start_datetime_local,
            item.end_datetime_local,
            item.summary.lower(),
        ),
    )


def _timetable_subjects(data: dict[str, Any]) -> dict[str, dict[str, Any]]:
    """Return timetable subjects keyed by Bakalari subject id."""
    subjects: dict[str, dict[str, Any]] = {}
    for subject in data.get("timetable", {}).get("Subjects", []):
        subject_id = subject.get("Id")
        if subject_id is None:
            continue
        subjects[subject_id] = subject
    return subjects


def _sorted_timetable_days(data: dict[str, Any]) -> list[dict[str, Any]]:
    """Return timetable days sorted by date."""
    return sorted(
        data.get("timetable", {}).get("Days", []),
        key=lambda day: _parse_date(day.get("Date")) or date.max,
    )


def _timetable_lessons(data: dict[str, Any]) -> list[dict[str, Any]]:
    """Return all timetable lessons across loaded days."""
    payload = data.get("timetable", {})
    hours = _reference_map(payload.get("Hours", []))
    subjects = _reference_map(payload.get("Subjects", []))
    teachers = _reference_map(payload.get("Teachers", []))
    rooms = _reference_map(payload.get("Rooms", []))

    lessons: list[dict[str, Any]] = []
    for day in _sorted_timetable_days(data):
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

        for atom in atoms:
            hour = hours.get(atom.get("HourId")) or {}
            subject = subjects.get(atom.get("SubjectId")) or {}
            teacher = teachers.get(atom.get("TeacherId")) or {}
            room = rooms.get(atom.get("RoomId")) or {}
            change = atom.get("Change") or {}
            change_subject = change.get("ChangeSubject") or {}
            start = _combine_local_datetime(lesson_date, hour.get("BeginTime"))
            end = _combine_local_datetime(lesson_date, hour.get("EndTime"))

            if start is None or end is None:
                continue

            lessons.append(
                {
                    "uid": f"{day.get('Date')}::{atom.get('HourId')}::{atom.get('SubjectId') or 'lesson'}",
                    "date": day.get("Date"),
                    "day_type": day.get("DayType"),
                    "hour": hour.get("Caption"),
                    "start": start,
                    "end": end,
                    "begin_time": hour.get("BeginTime"),
                    "end_time": hour.get("EndTime"),
                    "subject_id": atom.get("SubjectId"),
                    "subject": subject.get("Name")
                    or change_subject.get("Name")
                    or change.get("TypeName")
                    or "Hodina",
                    "subject_abbrev": subject.get("Abbrev")
                    or change_subject.get("Abbrev")
                    or change.get("TypeAbbrev"),
                    "teacher": teacher.get("Name") or None,
                    "teacher_abbrev": teacher.get("Abbrev") or None,
                    "room": room.get("Abbrev") or room.get("Name") or None,
                    "theme": _compact_text(atom.get("Theme")),
                    "notice": _compact_text(atom.get("Notice")),
                    "change": change or None,
                    "is_canceled": change.get("ChangeType") == "Canceled",
                }
            )

    return lessons


def _lesson_description(lesson: dict[str, Any]) -> str | None:
    """Build a readable lesson description for calendar rendering."""
    parts = [
        f"Hodina: {lesson.get('hour')}" if lesson.get("hour") else None,
        f"Učitel: {lesson.get('teacher')}" if lesson.get("teacher") else None,
        f"Téma: {lesson.get('theme')}" if lesson.get("theme") else None,
        f"Poznámka: {lesson.get('notice')}" if lesson.get("notice") else None,
    ]

    change = lesson.get("change") or {}
    if change_type := change.get("TypeName"):
        parts.append(f"Změna: {change_type}")
    if change_description := _compact_text(change.get("Description")):
        parts.append(change_description)

    description = "\n".join(part for part in parts if part)
    return description or None


def _lesson_calendar_event(lesson: dict[str, Any]) -> CalendarEvent:
    """Convert one lesson payload to a Home Assistant calendar event."""
    summary = lesson.get("subject") or "Hodina"
    if lesson.get("is_canceled"):
        summary = f"Zrušeno: {summary}"

    return CalendarEvent(
        summary=summary,
        start=lesson["start"],
        end=lesson["end"],
        description=_lesson_description(lesson),
        location=lesson.get("room"),
        uid=lesson["uid"],
    )


def _timetable_calendar_events(
    data: dict[str, Any], subject_id: str | None = None
) -> list[CalendarEvent]:
    """Return timetable lessons as calendar events."""
    lessons = [
        lesson
        for lesson in _timetable_lessons(data)
        if subject_id is None or lesson.get("subject_id") == subject_id
    ]

    return [_lesson_calendar_event(lesson) for lesson in lessons]


class BakalariCalendarBaseEntity(
    CoordinatorEntity[BakalariDataUpdateCoordinator], CalendarEntity
):
    """Shared base class for Bakalari calendar entities."""

    _attr_attribution = ATTRIBUTION
    _attr_has_entity_name = True

    def __init__(self, coordinator: BakalariDataUpdateCoordinator, entry: ConfigEntry) -> None:
        """Initialize the base calendar entity."""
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


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up Bakalari calendar entities from a config entry."""
    coordinator: BakalariDataUpdateCoordinator = hass.data[DOMAIN][entry.entry_id]
    module_rights = _module_rights(coordinator.data)

    entities: list[CalendarEntity] = [BakalariEventsCalendarEntity(coordinator, entry)]

    if "Timetable" in module_rights and "ShowTimetable" in module_rights["Timetable"]:
        entities.append(BakalariTimetableCalendarEntity(coordinator, entry))
        for subject_id, subject in _timetable_subjects(coordinator.data).items():
            subject_name = subject.get("Name") or subject.get("Abbrev") or subject_id
            entities.append(
                BakalariTimetableCalendarEntity(
                    coordinator,
                    entry,
                    subject_id=subject_id,
                    subject_name=subject_name,
                )
            )

    async_add_entities(entities)


class BakalariEventsCalendarEntity(BakalariCalendarBaseEntity):
    """Calendar entity backed by Bakalari school events."""

    _attr_name = "Events"

    def __init__(self, coordinator: BakalariDataUpdateCoordinator, entry: ConfigEntry) -> None:
        """Initialize the events calendar entity."""
        super().__init__(coordinator, entry)
        user_uid = coordinator.data["user"].get("UserUID", entry.entry_id)
        self._attr_unique_id = f"{user_uid}_events_calendar"

    @property
    def event(self) -> CalendarEvent | None:
        """Return the current or next upcoming event."""
        now = dt_util.now()
        for calendar_event in _event_calendar_events(self.coordinator.data):
            if calendar_event.end_datetime_local > now:
                return calendar_event
        return None

    async def async_get_events(
        self, hass: HomeAssistant, start_date: datetime, end_date: datetime
    ) -> list[CalendarEvent]:
        """Return school events in the requested time range."""
        return [
            calendar_event
            for calendar_event in _event_calendar_events(self.coordinator.data)
            if calendar_event.end_datetime_local > start_date
            and calendar_event.start_datetime_local < end_date
        ]


class BakalariTimetableCalendarEntity(BakalariCalendarBaseEntity):
    """Calendar entity backed by Bakalari timetable lessons."""

    def __init__(
        self,
        coordinator: BakalariDataUpdateCoordinator,
        entry: ConfigEntry,
        *,
        subject_id: str | None = None,
        subject_name: str | None = None,
    ) -> None:
        """Initialize the timetable calendar entity."""
        super().__init__(coordinator, entry)
        user_uid = coordinator.data["user"].get("UserUID", entry.entry_id)
        self.subject_id = subject_id

        if subject_id is None:
            self._attr_name = "Timetable"
            self._attr_unique_id = f"{user_uid}_timetable_calendar"
        else:
            self._attr_name = f"Timetable - {subject_name or subject_id}"
            self._attr_unique_id = f"{user_uid}_timetable_calendar_{subject_id}"

    @property
    def event(self) -> CalendarEvent | None:
        """Return the current or next upcoming lesson."""
        now = dt_util.now()
        for lesson in _timetable_lessons(self.coordinator.data):
            if self.subject_id is not None and lesson.get("subject_id") != self.subject_id:
                continue
            if lesson.get("is_canceled"):
                continue
            if lesson["end"] > now:
                return _lesson_calendar_event(lesson)
        return None

    async def async_get_events(
        self, hass: HomeAssistant, start_date: datetime, end_date: datetime
    ) -> list[CalendarEvent]:
        """Return timetable lessons in the requested time range."""
        return [
            calendar_event
            for calendar_event in _timetable_calendar_events(
                self.coordinator.data, self.subject_id
            )
            if calendar_event.end_datetime_local > start_date
            and calendar_event.start_datetime_local < end_date
        ]
