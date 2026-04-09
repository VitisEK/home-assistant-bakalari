"""Services for the Bakalari integration."""

from __future__ import annotations

from typing import Any

from homeassistant.core import HomeAssistant, ServiceCall
from homeassistant.exceptions import HomeAssistantError
import voluptuous as vol

from .const import DOMAIN
from .coordinator import BakalariDataUpdateCoordinator

SERVICE_SET_HOMEWORK_DONE = "set_homework_done"

SERVICE_SET_HOMEWORK_DONE_SCHEMA = vol.Schema(
    {
        vol.Optional("entry_id"): str,
        vol.Required("homework_id"): str,
        vol.Required("done"): bool,
    }
)


def async_register_services(hass: HomeAssistant) -> None:
    """Register Bakalari services."""
    if hass.services.has_service(DOMAIN, SERVICE_SET_HOMEWORK_DONE):
        return

    async def async_handle_set_homework_done(call: ServiceCall) -> None:
        """Set one homework as done or undone."""
        coordinator = _resolve_coordinator(hass, call.data)
        homework_id = str(call.data["homework_id"])
        done = bool(call.data["done"])

        await coordinator.client.async_set_homework_done(homework_id, done)
        await coordinator.async_refresh()

    hass.services.async_register(
        DOMAIN,
        SERVICE_SET_HOMEWORK_DONE,
        async_handle_set_homework_done,
        schema=SERVICE_SET_HOMEWORK_DONE_SCHEMA,
    )


def async_unregister_services(hass: HomeAssistant) -> None:
    """Unregister Bakalari services when the last entry is removed."""
    if hass.services.has_service(DOMAIN, SERVICE_SET_HOMEWORK_DONE):
        hass.services.async_remove(DOMAIN, SERVICE_SET_HOMEWORK_DONE)


def _resolve_coordinator(
    hass: HomeAssistant, service_data: dict[str, Any]
) -> BakalariDataUpdateCoordinator:
    """Resolve which Bakalari config entry should handle a service call."""
    coordinators = [
        value
        for key, value in hass.data.get(DOMAIN, {}).items()
        if key != "_frontend_registered" and isinstance(value, BakalariDataUpdateCoordinator)
    ]
    if not coordinators:
        raise HomeAssistantError("No Bakalari config entry is loaded")

    entry_id = service_data.get("entry_id")
    if entry_id:
        for coordinator in coordinators:
            if coordinator.entry.entry_id == entry_id:
                return coordinator
        raise HomeAssistantError(f"Bakalari entry '{entry_id}' was not found")

    if len(coordinators) == 1:
        return coordinators[0]

    raise HomeAssistantError(
        "Multiple Bakalari entries are loaded, so 'entry_id' is required"
    )
