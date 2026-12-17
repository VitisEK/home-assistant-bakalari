"""Services for the Bakalari integration."""

from __future__ import annotations

from typing import Any

from homeassistant.core import HomeAssistant, ServiceCall
from homeassistant.exceptions import HomeAssistantError
import voluptuous as vol

from .access import CONF_ALLOW_SYSTEM_ACTIONS, user_can_control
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
    async def async_handle_set_homework_done(call: ServiceCall) -> None:
        """Set one homework as done or undone."""
        user_id = call.context.user_id
        user = await hass.auth.async_get_user(user_id) if user_id else None
        coordinators = {
            entry_id: coordinator
            for entry_id, coordinator in hass.data.get(DOMAIN, {}).items()
            if (
                user is not None and user_can_control(coordinator.entry, user)
                or user_id is None and coordinator.entry.options.get(CONF_ALLOW_SYSTEM_ACTIONS, False)
            )
        }
        if not coordinators:
            raise HomeAssistantError("No accessible Bakalari account is available")
        if not call.data.get("entry_id") and len(hass.data.get(DOMAIN, {})) > 1:
            raise HomeAssistantError("Multiple Bakalari accounts are loaded; entry_id is required")
        coordinator = _resolve_coordinator(coordinators, call.data)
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


def _resolve_coordinator(
    coordinators: dict[str, BakalariDataUpdateCoordinator], service_data: dict[str, Any]
) -> BakalariDataUpdateCoordinator:
    """Resolve which Bakalari config entry should handle a service call."""
    if not coordinators:
        raise HomeAssistantError("No accessible Bakalari account is available")

    entry_id = service_data.get("entry_id")
    if entry_id:
        if entry_id not in coordinators:
            raise HomeAssistantError("No accessible Bakalari account is available")
        return coordinators[entry_id]

    if len(coordinators) == 1:
        return next(iter(coordinators.values()))

    raise HomeAssistantError(
        "Multiple Bakalari entries are loaded, so 'entry_id' is required"
    )
