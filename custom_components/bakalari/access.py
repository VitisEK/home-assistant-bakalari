"""Access checks for account-specific panel data and actions."""

from homeassistant.auth.models import User
from homeassistant.auth.permissions.const import POLICY_CONTROL
from homeassistant.config_entries import ConfigEntry

CONF_ALLOW_MCP = "allow_mcp"
CONF_ALLOWED_USERS = "allowed_users"
CONF_ALLOW_SYSTEM_ACTIONS = "allow_system_actions"


def user_can_access(entry: ConfigEntry, user: User) -> bool:
    """Grant administrators and explicitly assigned active users access."""
    return user.is_active and (
        user.is_admin or user.id in entry.options.get(CONF_ALLOWED_USERS, ())
    )


def user_can_control(entry: ConfigEntry, user: User) -> bool:
    """Honor Home Assistant's read-only role for account actions."""
    return user_can_access(entry, user) and user.permissions.access_all_entities(POLICY_CONTROL)
