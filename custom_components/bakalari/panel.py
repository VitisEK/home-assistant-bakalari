"""Sidebar panel registration for the Bakalari school overview."""

from __future__ import annotations

from pathlib import Path

from homeassistant.components import panel_custom
from homeassistant.components.http import StaticPathConfig
from homeassistant.core import HomeAssistant

PANEL_MODULE_URL = "/bakalari/bakalari-panel.js?v=0.6.0"
PANEL_STATIC_PATH = "/bakalari"


async def async_register_panel(hass: HomeAssistant) -> None:
    """Register the sidebar panel and its static assets."""
    try:
        await hass.http.async_register_static_paths(
            [StaticPathConfig(PANEL_STATIC_PATH, str(Path(__file__).parent / "www"), True)]
        )
    except RuntimeError:
        pass

    await panel_custom.async_register_panel(
        hass,
        webcomponent_name="bakalari-panel",
        frontend_url_path="bakalari",
        module_url=PANEL_MODULE_URL,
        sidebar_title="Bakalari",
        sidebar_icon="mdi:calendar-week",
        require_admin=False,
        config={},
    )
