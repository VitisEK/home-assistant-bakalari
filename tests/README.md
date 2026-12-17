# Home Assistant integration test

Run from the repository root in an isolated Python environment. Home Assistant Core 2026.12.2 requires Python 3.14.2 or newer.

```sh
python -m pip install 'homeassistant==2026.12.2' 'mcp==2.3.0' 'aiohttp_sse==2.2.0'
python -m unittest discover -s tests -v
```

Home Assistant installs its frontend component dependencies on the first run. The test starts Home Assistant on a loopback port with a temporary configuration directory. It uses synthetic school responses and does not require a Bakaláři account.

The test covers account setup, reload and removal, WebSocket access for Home Assistant users, and authorization for the homework action.
