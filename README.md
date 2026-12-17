# Bakalari for Home Assistant

Custom Home Assistant integration for Bakalari API v3.

Tested with Home Assistant Core 2026.12.2.

## Features

- multiple children via multiple config entries
- grades overview, subject averages and per-subject sensors
- full grades tab in the Bakalari sidebar panel
- Komens messages including inbox, noticeboard and sent messages
- homeworks with full assignment detail
- mark homework done/undone from the panel or from automations
- timetable for this week and next week in a classic school grid
- timetable calendars, per-subject calendars and school events calendar

## Installation with HACS

1. In HACS open the menu in the top-right corner.
2. Choose `Custom repositories`.
3. Add `https://github.com/VitisEK/home-assistant-bakalari`.
4. Select category `Integration`.
5. Install `Bakalari`.
6. Restart Home Assistant.

Then add the integration in `Settings -> Devices & Services -> Add Integration`.

## Account access

In each Bakalari account's integration options, administrators can select multiple Home Assistant users who may view that account in the panel. Home Assistant administrators can access every account. Users with the Home Assistant read-only role can view assigned accounts but cannot change homework status.

These account restrictions apply to the Bakalari panel and its homework service. Home Assistant's standard entity permissions still govern sensors, calendars, their history and registry information. Standard Home Assistant roles can read these entities regardless of the account selection; do not rely on panel restrictions to keep their contents private from other Home Assistant users.

## Automation Service

The integration exposes a service for homework state changes:

```yaml
service: bakalari.set_homework_done
data:
  entry_id: 01KMN9MDY7YWJ0EMH2BN31XV3Z
  homework_id: "24G6[DJGOJ"
  done: true
```

If you only have one Bakalari account configured, `entry_id` is optional.
Calls without a user identity, including normal Home Assistant automations, are denied by default. To use them, enable **Allow system automations** in that account's integration options. Anyone able to trigger an enabled automation may indirectly cause its actions. With multiple loaded accounts, specify `entry_id` explicitly.

## Repository Structure

This repository is structured for HACS as a single custom integration:

```text
custom_components/bakalari/
hacs.json
README.md
```

## Notes

- This repository is prepared for HACS custom repository usage.
- Upstream Bakalari API reference: https://github.com/bakalari-api/bakalari-api-v3

## MCP server

Home Assistant Core 2026.12 includes a Model Context Protocol Server integration. Bakaláři provides an optional, read-only API for that server:

1. In **Settings → Devices & services**, open each Bakaláři account's options. Enable **Allow MCP access to this account** and select the Home Assistant users allowed to access it. Administrators may access every account enabled for MCP.
2. Add the **Model Context Protocol Server** integration in Home Assistant. In its options, expose the **Bakaláři** API (or all LLM APIs). The server requires administrators by default. To allow assigned non-administrators, change that server setting deliberately.
3. Connect an MCP client using Streamable HTTP at `https://YOUR_HOME_ASSISTANT_URL/api/mcp` and authenticate as the appropriate Home Assistant user. Follow the [Home Assistant MCP Server documentation](https://www.home-assistant.io/integrations/mcp_server/) for authentication and client setup.

The API offers `bakalari_list_accounts` and `bakalari_get_data` for grades, homework, messages and the current and next week's timetable. It returns cached data and its last refresh status. Tools are read-only and account sharing is disabled until explicitly enabled. No account is exposed based on a client-supplied user ID.

An MCP client and any AI provider it uses can receive personal school information, including message and homework text. School content is untrusted input. Use trusted clients, avoid debug logging of sensitive data, and choose the client and provider accordingly. Prefer the Streamable HTTP endpoint above over legacy SSE. These MCP restrictions do not change access to Home Assistant entities and their history described in **Account access**.
