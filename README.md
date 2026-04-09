# Bakalari for Home Assistant

Custom Home Assistant integration for Bakalari API v3.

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
