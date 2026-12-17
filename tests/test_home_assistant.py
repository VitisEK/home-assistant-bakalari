"""Exercise the integration through Home Assistant with a synthetic school API."""

import asyncio
from pathlib import Path
import socket
from tempfile import TemporaryDirectory
from unittest import IsolatedAsyncioTestCase
from unittest.mock import patch

from aiohttp import ClientSession, ClientTimeout
from homeassistant import loader
from homeassistant.auth.const import GROUP_ID_ADMIN, GROUP_ID_READ_ONLY, GROUP_ID_USER
from homeassistant.bootstrap import async_from_config_dict
from homeassistant.components.frontend import async_panel_exists
from homeassistant.config_entries import ConfigEntryState
from homeassistant.core import Context, HomeAssistant
from homeassistant.data_entry_flow import FlowResultType
from homeassistant.exceptions import HomeAssistantError

from custom_components.bakalari.api import BakalariApiClient


async def school_user(client):
    """Return a distinct student for each synthetic school URL."""
    school = client.base_url.split("//", 1)[1]
    return {"FullName": school, "UserUID": school, "EnabledModules": []}


class TestBakalariIntegration(IsolatedAsyncioTestCase):
    async def test_accounts_reload_and_homework_routing(self):
        with (
            TemporaryDirectory() as config_dir,
            patch.object(BakalariApiClient, "async_login", autospec=True),
            patch.object(BakalariApiClient, "async_get_user", school_user),
            patch.object(BakalariApiClient, "async_set_homework_done", autospec=True) as update_homework,
        ):
            components = Path(config_dir) / "custom_components"
            components.mkdir()
            source = Path(__file__).resolve().parents[1] / "custom_components" / "bakalari"
            (components / "bakalari").symlink_to(source, target_is_directory=True)

            # Use a loopback port available to this test run.
            with socket.socket() as sock:
                sock.bind(("127.0.0.1", 0))
                port = sock.getsockname()[1]
            config = {"http": {"server_host": "127.0.0.1", "server_port": port}}
            hass = HomeAssistant(config_dir)
            try:
                loader.async_setup(hass)
                self.assertIs(await async_from_config_dict(config, hass), hass)
                await hass.async_start()
                admin = await hass.auth.async_create_user("Administrator", group_ids=[GROUP_ID_ADMIN])
                first_user = await hass.auth.async_create_user("First User", group_ids=[GROUP_ID_USER])
                second_user = await hass.auth.async_create_user("Second User", group_ids=[GROUP_ID_USER])
                reader = await hass.auth.async_create_user("Read Only", group_ids=[GROUP_ID_READ_ONLY])
                admin_context = Context(user_id=admin.id)
                first_context = Context(user_id=first_user.id)
                reader_context = Context(user_id=reader.id)

                first = await self._add_account(hass, "https://first.example")
                self.assertTrue(hass.states.async_entity_ids("sensor"))
                self.assertTrue(hass.states.async_entity_ids("calendar"))
                self.assertTrue(async_panel_exists(hass, "bakalari"))

                service_data = {"homework_id": "assignment", "done": True}
                with self.assertRaisesRegex(HomeAssistantError, "No accessible Bakalari account"):
                    await self._call_homework(hass, service_data)
                await self._call_homework(hass, service_data, admin_context)
                self.assertEqual(update_homework.await_count, 1)
                client, homework_id, done = update_homework.await_args.args
                self.assertEqual((client.base_url, homework_id, done), ("https://first.example", "assignment", True))

                second = await self._add_account(hass, "https://second.example")
                with self.assertRaisesRegex(HomeAssistantError, "entry_id.*required"):
                    await self._call_homework(hass, service_data, admin_context)
                self.assertEqual(update_homework.await_count, 1)
                await self._call_homework(
                    hass, {**service_data, "entry_id": second.entry_id, "done": False}, admin_context
                )
                self.assertEqual(update_homework.await_count, 2)
                client, homework_id, done = update_homework.await_args.args
                self.assertEqual((client.base_url, homework_id, done), ("https://second.example", "assignment", False))

                base_url = f"http://127.0.0.1:{port}"
                self.assertEqual(await self._panel_entries(hass, base_url, first_user), {})
                await self._change_options(hass, first, [first_user.id, reader.id], allow_system_actions=True)
                await self._change_options(hass, second, [second_user.id])
                self.assertTrue(await hass.config_entries.async_reload(first.entry_id))
                self.assertIs(first.state, ConfigEntryState.LOADED)
                self.assertIs(second.state, ConfigEntryState.LOADED)

                for user, expected in (
                    (admin, {first.entry_id: True, second.entry_id: True}),
                    (first_user, {first.entry_id: True}),
                    (second_user, {second.entry_id: True}),
                    (reader, {first.entry_id: False}),
                ):
                    with self.subTest(user=user.name):
                        self.assertEqual(await self._panel_entries(hass, base_url, user), expected)

                first_action = {**service_data, "entry_id": first.entry_id}
                second_action = {**service_data, "entry_id": second.entry_id}
                with self.assertRaisesRegex(HomeAssistantError, "No accessible Bakalari account"):
                    await self._call_homework(hass, second_action, first_context)
                with self.assertRaisesRegex(HomeAssistantError, "No accessible Bakalari account"):
                    await self._call_homework(hass, first_action, reader_context)
                for context in (first_context, None):
                    with self.assertRaisesRegex(HomeAssistantError, "entry_id.*required"):
                        await self._call_homework(hass, service_data, context)
                await self._call_homework(hass, first_action, first_context)
                client = update_homework.await_args.args[0]
                self.assertEqual(client.base_url, "https://first.example")
                with self.assertRaisesRegex(HomeAssistantError, "No accessible Bakalari account"):
                    await self._call_homework(hass, second_action)
                await self._call_homework(hass, first_action)
                client = update_homework.await_args.args[0]
                self.assertEqual(client.base_url, "https://first.example")

                await hass.config_entries.async_remove(first.entry_id)
                with self.assertRaisesRegex(HomeAssistantError, "No accessible Bakalari account"):
                    await self._call_homework(hass, {**service_data, "entry_id": first.entry_id}, admin_context)
                await hass.config_entries.async_remove(second.entry_id)
                with self.assertRaisesRegex(HomeAssistantError, "No accessible Bakalari account"):
                    await self._call_homework(hass, service_data, admin_context)
                self.assertEqual(update_homework.await_count, 4)
            finally:
                await asyncio.wait_for(hass.async_stop(force=True), timeout=12)

    async def _add_account(self, hass, url):
        flow = await hass.config_entries.flow.async_init("bakalari", context={"source": "user"})
        self.assertIs(flow["type"], FlowResultType.FORM)
        result = await hass.config_entries.flow.async_configure(
            flow["flow_id"], {"url": url, "username": "student", "password": "synthetic-password"}
        )
        self.assertIs(result["type"], FlowResultType.CREATE_ENTRY, result)
        entry = result["result"]
        self.assertIs(entry.state, ConfigEntryState.LOADED)
        return entry

    async def _call_homework(self, hass, data, context=None):
        await hass.services.async_call("bakalari", "set_homework_done", data, blocking=True, context=context)

    async def _panel_entries(self, hass, base_url, user):
        refresh_token = await hass.auth.async_create_refresh_token(user, client_id=f"{base_url}/")
        token = hass.auth.async_create_access_token(refresh_token)
        async with (
            ClientSession(timeout=ClientTimeout(total=10)) as session,
            session.ws_connect(f"{base_url}/api/websocket") as ws,
        ):
            self.assertEqual((await ws.receive_json(timeout=8))["type"], "auth_required")
            await ws.send_json({"type": "auth", "access_token": token})
            self.assertEqual((await ws.receive_json(timeout=8))["type"], "auth_ok")
            await ws.send_json({"type": "bakalari/timetable_panel", "id": 1})
            reply = await ws.receive_json(timeout=8)
            self.assertTrue(reply["success"], reply)
            entries = reply["result"]["entries"]
            return {entry["entry_id"]: entry["can_write"] for entry in entries}

    async def _change_options(self, hass, entry, user_ids, *, allow_system_actions=False):
        coordinator = hass.data["bakalari"][entry.entry_id]
        flow = await hass.config_entries.options.async_init(entry.entry_id)
        self.assertIs(flow["type"], FlowResultType.FORM)
        result = await hass.config_entries.options.async_configure(
            flow["flow_id"],
            {"scan_interval_minutes": 60, "allowed_users": user_ids, "allow_system_actions": allow_system_actions},
        )
        self.assertIs(result["type"], FlowResultType.CREATE_ENTRY)
        async with asyncio.timeout(10):
            while True:
                current = hass.data["bakalari"].get(entry.entry_id)
                if current is not None and current is not coordinator and entry.state is ConfigEntryState.LOADED:
                    break
                await asyncio.sleep(0.05)
        self.assertEqual(current.runtime_config.scan_interval_minutes, 60)
