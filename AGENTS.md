# Bakaláři for Home Assistant

This repository contains a HACS custom integration in `custom_components/bakalari`. The sidebar panel lives in `custom_components/bakalari/www/bakalari-panel.js`.

For substantive changes, delegate an independent review to the relevant project agents in `.codex/agents/` once there is a diff to review. Give each agent the scope and the base revision. Run independent reviews in parallel when multiple roles apply.

- Ask `security_reviewer` to review changes to authentication, school URLs, data handling, WebSocket commands, services, or rendering of school content.
- Ask `code_quality_reviewer` to review changes to integration logic, lifecycle, error handling, or public contracts.
- Ask `ux_ui_reviewer` to review changes to the sidebar panel, setup flow, or user-facing states and translations.

The main agent evaluates findings, makes any requested fixes, and reports what was verified. For live checks that need school data, use mocked responses or synthetic fixtures unless the user has authorized use of a real account.
