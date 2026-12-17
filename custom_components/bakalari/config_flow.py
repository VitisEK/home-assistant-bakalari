"""Config flow for the Bakalari integration."""

from __future__ import annotations

import logging
from typing import Any

import voluptuous as vol

from homeassistant import config_entries
from homeassistant.config_entries import ConfigEntry, ConfigFlowResult
from homeassistant.const import CONF_PASSWORD, CONF_URL, CONF_USERNAME
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.selector import SelectSelector, SelectSelectorConfig, SelectSelectorMode

from .access import CONF_ALLOWED_USERS, CONF_ALLOW_MCP, CONF_ALLOW_SYSTEM_ACTIONS
from .api import (
    BakalariApiClient,
    BakalariApiError,
    BakalariAuthenticationError,
    BakalariConnectionError,
    BakalariValidationResult,
    build_unique_id,
    normalize_base_url,
)
from .const import (
    CONF_RECENT_MARKS_LIMIT,
    CONF_RECENT_MESSAGES_LIMIT,
    CONF_SCAN_INTERVAL_MINUTES,
    DEFAULT_RECENT_MARKS_LIMIT,
    DEFAULT_RECENT_MESSAGES_LIMIT,
    DEFAULT_SCAN_INTERVAL_MINUTES,
    DOMAIN,
    MAX_RECENT_ITEMS_LIMIT,
    MAX_SCAN_INTERVAL_MINUTES,
    MIN_RECENT_ITEMS_LIMIT,
    MIN_SCAN_INTERVAL_MINUTES,
)

_LOGGER = logging.getLogger(__name__)


def _user_schema(
    *,
    default_url: str = "",
    default_username: str = "",
    default_scan_interval_minutes: int = DEFAULT_SCAN_INTERVAL_MINUTES,
    default_recent_marks_limit: int = DEFAULT_RECENT_MARKS_LIMIT,
    default_recent_messages_limit: int = DEFAULT_RECENT_MESSAGES_LIMIT,
) -> vol.Schema:
    """Return the config flow schema."""
    return vol.Schema(
        {
            vol.Required(CONF_URL, default=default_url): str,
            vol.Required(CONF_USERNAME, default=default_username): str,
            vol.Required(CONF_PASSWORD): str,
            vol.Optional(
                CONF_SCAN_INTERVAL_MINUTES,
                default=default_scan_interval_minutes,
            ): vol.All(vol.Coerce(int), vol.Range(min=MIN_SCAN_INTERVAL_MINUTES, max=MAX_SCAN_INTERVAL_MINUTES)),
            vol.Optional(
                CONF_RECENT_MARKS_LIMIT,
                default=default_recent_marks_limit,
            ): vol.All(vol.Coerce(int), vol.Range(min=MIN_RECENT_ITEMS_LIMIT, max=MAX_RECENT_ITEMS_LIMIT)),
            vol.Optional(
                CONF_RECENT_MESSAGES_LIMIT,
                default=default_recent_messages_limit,
            ): vol.All(vol.Coerce(int), vol.Range(min=MIN_RECENT_ITEMS_LIMIT, max=MAX_RECENT_ITEMS_LIMIT)),
        }
    )


def _options_schema(config_entry: ConfigEntry, users: list) -> vol.Schema:
    """Return the options flow schema."""
    user_options = [
        {"value": user.id, "label": user.name or user.id}
        for user in users if user.is_active and not user.system_generated
    ]
    return vol.Schema(
        {
            vol.Optional(CONF_ALLOWED_USERS, default=config_entry.options.get(CONF_ALLOWED_USERS, [])): SelectSelector(
                SelectSelectorConfig(options=user_options, multiple=True, mode=SelectSelectorMode.DROPDOWN)
            ),
            vol.Optional(CONF_ALLOW_MCP, default=config_entry.options.get(CONF_ALLOW_MCP, False)): bool,
            vol.Optional(CONF_ALLOW_SYSTEM_ACTIONS, default=config_entry.options.get(CONF_ALLOW_SYSTEM_ACTIONS, False)): bool,
            vol.Optional(
                CONF_SCAN_INTERVAL_MINUTES,
                default=config_entry.options.get(
                    CONF_SCAN_INTERVAL_MINUTES, DEFAULT_SCAN_INTERVAL_MINUTES
                ),
            ): vol.All(vol.Coerce(int), vol.Range(min=MIN_SCAN_INTERVAL_MINUTES, max=MAX_SCAN_INTERVAL_MINUTES)),
            vol.Optional(
                CONF_RECENT_MARKS_LIMIT,
                default=config_entry.options.get(
                    CONF_RECENT_MARKS_LIMIT, DEFAULT_RECENT_MARKS_LIMIT
                ),
            ): vol.All(vol.Coerce(int), vol.Range(min=MIN_RECENT_ITEMS_LIMIT, max=MAX_RECENT_ITEMS_LIMIT)),
            vol.Optional(
                CONF_RECENT_MESSAGES_LIMIT,
                default=config_entry.options.get(
                    CONF_RECENT_MESSAGES_LIMIT, DEFAULT_RECENT_MESSAGES_LIMIT
                ),
            ): vol.All(vol.Coerce(int), vol.Range(min=MIN_RECENT_ITEMS_LIMIT, max=MAX_RECENT_ITEMS_LIMIT)),
        }
    )


async def validate_input(hass: HomeAssistant, data: dict[str, Any]) -> BakalariValidationResult:
    """Validate the user input."""
    base_url = normalize_base_url(data[CONF_URL])
    client = BakalariApiClient(
        async_get_clientsession(hass),
        base_url=base_url,
        username=data[CONF_USERNAME],
        password=data[CONF_PASSWORD],
    )
    return await client.async_validate()


class ConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Handle a config flow for Bakalari."""

    VERSION = 1

    @staticmethod
    @callback
    def async_get_options_flow(config_entry: ConfigEntry) -> config_entries.OptionsFlow:
        """Return the options flow handler."""
        return BakalariOptionsFlow()

    async def async_step_user(self, user_input: dict[str, Any] | None = None) -> ConfigFlowResult:
        """Handle the initial step."""
        if user_input is None:
            return self.async_show_form(
                step_id="user",
                data_schema=_user_schema(),
            )

        errors: dict[str, str] = {}

        try:
            result = await validate_input(self.hass, user_input)
        except ValueError:
            errors["base"] = "invalid_url"
        except BakalariConnectionError:
            errors["base"] = "cannot_connect"
        except BakalariAuthenticationError:
            errors["base"] = "invalid_auth"
        except BakalariApiError:
            errors["base"] = "cannot_connect"
        except Exception:  # pylint: disable=broad-except
            _LOGGER.exception("Unexpected exception while setting up Bakalari")
            errors["base"] = "unknown"
        else:
            unique_id = build_unique_id(result.base_url, result.user_uid)
            await self.async_set_unique_id(unique_id)
            self._abort_if_unique_id_configured()

            return self.async_create_entry(
                title=result.title,
                data={
                    CONF_URL: result.base_url,
                    CONF_USERNAME: user_input[CONF_USERNAME],
                    CONF_PASSWORD: user_input[CONF_PASSWORD],
                },
                options={
                    CONF_SCAN_INTERVAL_MINUTES: user_input[CONF_SCAN_INTERVAL_MINUTES],
                    CONF_RECENT_MARKS_LIMIT: user_input[CONF_RECENT_MARKS_LIMIT],
                    CONF_RECENT_MESSAGES_LIMIT: user_input[CONF_RECENT_MESSAGES_LIMIT],
                },
            )

        return self.async_show_form(
            step_id="user",
            data_schema=_user_schema(
                default_url=user_input.get(CONF_URL, ""),
                default_username=user_input.get(CONF_USERNAME, ""),
                default_scan_interval_minutes=user_input.get(
                    CONF_SCAN_INTERVAL_MINUTES, DEFAULT_SCAN_INTERVAL_MINUTES
                ),
                default_recent_marks_limit=user_input.get(
                    CONF_RECENT_MARKS_LIMIT, DEFAULT_RECENT_MARKS_LIMIT
                ),
                default_recent_messages_limit=user_input.get(
                    CONF_RECENT_MESSAGES_LIMIT, DEFAULT_RECENT_MESSAGES_LIMIT
                ),
            ),
            errors=errors,
        )


class BakalariOptionsFlow(config_entries.OptionsFlow):
    """Handle Bakalari options."""

    async def async_step_init(self, user_input: dict[str, Any] | None = None) -> ConfigFlowResult:
        """Manage the options."""
        if user_input is not None:
            return self.async_create_entry(title="", data=user_input)

        return self.async_show_form(
            step_id="init",
            data_schema=_options_schema(self.config_entry, await self.hass.auth.async_get_users()),
        )
