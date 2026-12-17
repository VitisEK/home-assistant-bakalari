"""Constants for the Bakalari integration."""

from __future__ import annotations

from homeassistant.const import Platform

DOMAIN = "bakalari"
PLATFORMS: tuple[Platform, ...] = (Platform.SENSOR, Platform.CALENDAR)

MANUFACTURER = "Bakalari"
ATTRIBUTION = "Data provided by Bakalari"

CONF_SCAN_INTERVAL_MINUTES = "scan_interval_minutes"
CONF_RECENT_MARKS_LIMIT = "recent_marks_limit"
CONF_RECENT_MESSAGES_LIMIT = "recent_messages_limit"

DEFAULT_SCAN_INTERVAL_MINUTES = 15
DEFAULT_RECENT_MARKS_LIMIT = 20
DEFAULT_RECENT_MESSAGES_LIMIT = 10

MIN_SCAN_INTERVAL_MINUTES = 5
MAX_SCAN_INTERVAL_MINUTES = 120
MIN_RECENT_ITEMS_LIMIT = 1
MAX_RECENT_ITEMS_LIMIT = 100

DEFAULT_TIMEOUT = 20
CLIENT_ID = "ANDR"
USER_AGENT = "Home Assistant Bakalari custom integration/0.2.1"

LOGIN_ENDPOINT = "/api/login"
USER_ENDPOINT = "/api/3/user"
MARKS_ENDPOINT = "/api/3/marks"
SUBJECTS_ENDPOINT = "/api/3/subjects"
KOMENS_RECEIVED_ENDPOINT = "/api/3/komens/messages/received"
KOMENS_SENT_ENDPOINT = "/api/3/komens/messages/sent"
KOMENS_NOTICEBOARD_ENDPOINT = "/api/3/komens/messages/noticeboard"
KOMENS_RECEIVED_UNREAD_ENDPOINT = "/api/3/komens/messages/received/unread"
KOMENS_NOTICEBOARD_UNREAD_ENDPOINT = "/api/3/komens/messages/noticeboard/unread"
HOMEWORKS_ENDPOINT = "/api/3/homeworks"
HOMEWORKS_ACTUAL_COUNT_ENDPOINT = "/api/3/homeworks/count-actual"
HOMEWORKS_STUDENT_DONE_ENDPOINT = "/api/3/homeworks/{homework_id}/student-done/{done}"
TIMETABLE_ACTUAL_ENDPOINT = "/api/3/timetable/actual"
EVENTS_MY_ENDPOINT = "/api/3/events/my"

HOMEWORKS_LOOKBACK_DAYS = 30
HOMEWORKS_LOOKAHEAD_DAYS = 60
HOMEWORKS_ATTRIBUTE_LIMIT = 10
EVENTS_LOOKBACK_DAYS = 30
