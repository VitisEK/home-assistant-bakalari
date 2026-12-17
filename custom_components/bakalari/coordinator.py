"""Coordinator for the Bakalari integration."""

from __future__ import annotations

import asyncio
from dataclasses import dataclass
from datetime import timedelta
import logging
from typing import Any

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import CONF_PASSWORD, CONF_URL, CONF_USERNAME
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import ConfigEntryAuthFailed
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.update_coordinator import TimestampDataUpdateCoordinator, UpdateFailed
from homeassistant.util import dt as dt_util

from .api import (
    BakalariApiClient,
    BakalariApiError,
    BakalariAuthenticationError,
    BakalariConnectionError,
)
from .const import (
    CONF_RECENT_MARKS_LIMIT,
    CONF_RECENT_MESSAGES_LIMIT,
    CONF_SCAN_INTERVAL_MINUTES,
    DEFAULT_RECENT_MARKS_LIMIT,
    DEFAULT_RECENT_MESSAGES_LIMIT,
    DEFAULT_SCAN_INTERVAL_MINUTES,
    DOMAIN,
)

_LOGGER = logging.getLogger(__name__)


@dataclass(slots=True)
class BakalariCoordinatorConfig:
    """Runtime config for the Bakalari coordinator."""

    scan_interval_minutes: int
    recent_marks_limit: int
    recent_messages_limit: int


def _module_rights(user: dict[str, Any]) -> dict[str, set[str]]:
    """Return module rights by module name."""
    result: dict[str, set[str]] = {}
    for module in user.get("EnabledModules", []):
        module_name = module.get("Module")
        if module_name:
            result[module_name] = set(module.get("Rights", []))
    return result


def _empty_timetable_payload() -> dict[str, list[dict[str, Any]]]:
    """Return an empty timetable payload structure."""
    return {
        "Hours": [],
        "Days": [],
        "Subjects": [],
        "Teachers": [],
        "Rooms": [],
        "Groups": [],
        "Students": [],
        "Cycles": [],
        "Classes": [],
    }


def _merge_unique_items(
    *collections: list[dict[str, Any]], key_name: str = "Id"
) -> list[dict[str, Any]]:
    """Merge reference collections while preserving first-seen order."""
    merged: list[dict[str, Any]] = []
    seen: set[Any] = set()

    for collection in collections:
        for item in collection:
            key = item.get(key_name)
            if key is None or key in seen:
                continue
            seen.add(key)
            merged.append(item)

    return merged


def _merge_timetable_payloads(*payloads: dict[str, Any]) -> dict[str, Any]:
    """Merge multiple timetable payloads into one combined structure."""
    valid_payloads = [payload for payload in payloads if isinstance(payload, dict)]
    if not valid_payloads:
        return _empty_timetable_payload()

    day_by_date: dict[str, dict[str, Any]] = {}
    for payload in valid_payloads:
        for day in payload.get("Days", []):
            day_key = day.get("Date")
            if day_key and day_key not in day_by_date:
                day_by_date[day_key] = day

    return {
        "Hours": _merge_unique_items(*(payload.get("Hours", []) for payload in valid_payloads)),
        "Days": [day_by_date[day_key] for day_key in sorted(day_by_date)],
        "Subjects": _merge_unique_items(*(payload.get("Subjects", []) for payload in valid_payloads)),
        "Teachers": _merge_unique_items(*(payload.get("Teachers", []) for payload in valid_payloads)),
        "Rooms": _merge_unique_items(*(payload.get("Rooms", []) for payload in valid_payloads)),
        "Groups": _merge_unique_items(*(payload.get("Groups", []) for payload in valid_payloads)),
        "Students": _merge_unique_items(*(payload.get("Students", []) for payload in valid_payloads)),
        "Cycles": _merge_unique_items(*(payload.get("Cycles", []) for payload in valid_payloads)),
        "Classes": _merge_unique_items(*(payload.get("Classes", []) for payload in valid_payloads)),
    }


class BakalariDataUpdateCoordinator(TimestampDataUpdateCoordinator[dict[str, Any]]):
    """Fetch and store Bakalari data for one child/account."""

    def __init__(self, hass: HomeAssistant, entry: ConfigEntry) -> None:
        """Initialize the coordinator."""
        self.entry = entry
        self.client = BakalariApiClient(
            async_get_clientsession(hass),
            base_url=entry.data[CONF_URL],
            username=entry.data[CONF_USERNAME],
            password=entry.data[CONF_PASSWORD],
        )
        self.runtime_config = BakalariCoordinatorConfig(
            scan_interval_minutes=entry.options.get(
                CONF_SCAN_INTERVAL_MINUTES, DEFAULT_SCAN_INTERVAL_MINUTES
            ),
            recent_marks_limit=entry.options.get(
                CONF_RECENT_MARKS_LIMIT, DEFAULT_RECENT_MARKS_LIMIT
            ),
            recent_messages_limit=entry.options.get(
                CONF_RECENT_MESSAGES_LIMIT, DEFAULT_RECENT_MESSAGES_LIMIT
            ),
        )

        super().__init__(
            hass,
            _LOGGER,
            config_entry=entry,
            name=f"{DOMAIN}_{entry.entry_id}",
            update_interval=timedelta(minutes=self.runtime_config.scan_interval_minutes),
        )

    async def _async_update_data(self) -> dict[str, Any]:
        """Update data via Bakalari API."""
        try:
            user = await self.client.async_get_user()
        except BakalariAuthenticationError as err:
            raise ConfigEntryAuthFailed from err
        except BakalariConnectionError as err:
            raise UpdateFailed(str(err)) from err
        except BakalariApiError as err:
            raise UpdateFailed(str(err)) from err

        module_rights = _module_rights(user)
        tasks: dict[str, Any] = {}

        if "Marks" in module_rights and "ShowMarks" in module_rights["Marks"]:
            tasks["marks"] = self.client.async_get_marks()

        if "Subjects" in module_rights and "ShowSubjects" in module_rights["Subjects"]:
            tasks["subjects"] = self.client.async_get_subjects()

        if "Homeworks" in module_rights and "ShowHomeworks" in module_rights["Homeworks"]:
            tasks["homeworks"] = self.client.async_get_homeworks()
            tasks["actual_homeworks_count"] = self.client.async_get_actual_homeworks_count()

        if "Timetable" in module_rights and "ShowTimetable" in module_rights["Timetable"]:
            today = dt_util.now().date()
            tasks["timetable_current"] = self.client.async_get_timetable_actual(today)
            tasks["timetable_next"] = self.client.async_get_timetable_actual(today + timedelta(days=7))

        if "Events" in module_rights and "ShowEvents" in module_rights["Events"]:
            tasks["events"] = self.client.async_get_my_events()

        if "Komens" in module_rights:
            komens_rights = module_rights["Komens"]
            if "ShowReceivedMessages" in komens_rights:
                tasks["received_messages"] = self.client.async_get_received_messages()
                tasks["unread_received_count"] = self.client.async_get_received_unread_count()
            if "ShowSentMessages" in komens_rights:
                tasks["sent_messages"] = self.client.async_get_sent_messages()
            if "ShowNoticeBoardMessages" in komens_rights:
                tasks["noticeboard_messages"] = self.client.async_get_noticeboard_messages()
                tasks["unread_noticeboard_count"] = self.client.async_get_noticeboard_unread_count()

        results: dict[str, Any] = {
            "user": user,
            "module_rights": module_rights,
            "marks": {"Subjects": []},
            "subjects": {"Subjects": []},
            "homeworks": {"Homeworks": []},
            "actual_homeworks_count": 0,
            "timetable_current": _empty_timetable_payload(),
            "timetable_next": _empty_timetable_payload(),
            "timetable": _empty_timetable_payload(),
            "events": {"Events": []},
            "received_messages": {"Messages": []},
            "sent_messages": {"Messages": []},
            "noticeboard_messages": {"Messages": []},
            "unread_received_count": 0,
            "unread_noticeboard_count": 0,
        }

        if tasks:
            raw_results = await asyncio.gather(*tasks.values(), return_exceptions=True)
            for key, value in zip(tasks, raw_results, strict=True):
                if isinstance(value, Exception):
                    _LOGGER.warning("Unable to update Bakalari %s for %s: %s", key, self.entry.title, value)
                    continue
                results[key] = value

        if not results["actual_homeworks_count"] and results["homeworks"].get("Homeworks"):
            results["actual_homeworks_count"] = sum(
                1
                for homework in results["homeworks"]["Homeworks"]
                if not homework.get("Closed", False)
            )

        results["timetable"] = _merge_timetable_payloads(
            results.pop("timetable_current"),
            results.pop("timetable_next"),
        )

        return results
