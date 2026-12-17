"""Exercise the MCP account boundary through Home Assistant's LLM API."""

import asyncio
import json
from pathlib import Path
import socket
from tempfile import TemporaryDirectory
from unittest import IsolatedAsyncioTestCase
from unittest.mock import patch

import probatio
from aiohttp import ClientSession
from homeassistant import loader
from homeassistant.auth.const import GROUP_ID_ADMIN, GROUP_ID_READ_ONLY, GROUP_ID_USER
from homeassistant.bootstrap import async_from_config_dict
from homeassistant.core import Context, HomeAssistant
from homeassistant.data_entry_flow import FlowResultType
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers import llm

from custom_components.bakalari.api import BakalariApiClient


async def school_user(client):
    """Return a distinct student for each synthetic school URL."""
    school = client.base_url.split("//", 1)[1]
    return {"FullName": school, "UserUID": school, "EnabledModules": []}


class TestBakalariMCP(IsolatedAsyncioTestCase):
    async def test_only_opted_in_accounts_are_exposed_to_authorized_mcp_users(self):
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
                member = await hass.auth.async_create_user("Assigned User", group_ids=[GROUP_ID_USER])
                outsider = await hass.auth.async_create_user("Unassigned User", group_ids=[GROUP_ID_USER])
                reader = await hass.auth.async_create_user("Read Only", group_ids=[GROUP_ID_READ_ONLY])

                first = await self._add_account(hass, "https://first.example")
                second = await self._add_account(hass, "https://second.example")
                third = await self._add_account(hass, "https://third.example")
                await self._grant_access(hass, first, [member.id, reader.id], allow_mcp=True)
                await self._grant_access(hass, second, [], allow_mcp=True)
                await self._grant_access(hass, third, [member.id])

                for user, visible in (
                    (admin, {first.entry_id, second.entry_id}),
                    (member, {first.entry_id}),
                    (reader, {first.entry_id}),
                    (outsider, set()),
                ):
                    with self.subTest(user=user.name):
                        api = await self._get_api(hass, user.id)
                        self.assertEqual({tool.name for tool in api.tools}, {"bakalari_list_accounts", "bakalari_get_data"})
                        self.assertTrue(all(tool.annotations.read_only for tool in api.tools))
                        result = await self._call(api, "bakalari_list_accounts")
                        self.assertFalse(result.error)
                        self.assertEqual({account["entry_id"] for account in result.data["accounts"]}, visible)

                api = await self._get_api(hass, member.id)
                for category in ("grades", "homeworks", "messages", "timetable"):
                    with self.subTest(category=category):
                        result = await self._call(api, "bakalari_get_data", entry_id=first.entry_id, category=category)
                        self.assertFalse(result.error)
                with self.assertRaises((HomeAssistantError, probatio.Invalid)):
                    await self._call(api, "bakalari_get_data", entry_id=first.entry_id, category="credentials")

                for user, hidden in ((member, second), (member, third), (admin, third), (outsider, first)):
                    api = await self._get_api(hass, user.id)
                    with self.assertRaises(HomeAssistantError):
                        await self._call(api, "bakalari_get_data", entry_id=hidden.entry_id, category="grades")

                for user_id, platform in ((None, "mcp_server"), (admin.id, "conversation")):
                    with self.assertRaises(HomeAssistantError):
                        api = await self._get_api(hass, user_id, platform=platform)
                        await self._call(api, "bakalari_list_accounts")

                # Exercise the actual authenticated streamable MCP transport.
                flow = await hass.config_entries.flow.async_init("mcp_server", context={"source": "user"})
                result = await hass.config_entries.flow.async_configure(flow["flow_id"], {})
                self.assertIs(result["type"], FlowResultType.CREATE_ENTRY, result)
                mcp_entry = result["result"]
                hass.config_entries.async_update_entry(
                    mcp_entry,
                    data={**mcp_entry.data, "all_llm_apis": False,
                          "llm_hass_api": ["bakalari"], "require_admin": False, "read_only": True},
                )
                async with ClientSession() as session:
                    for current_user, visible in ((member, {first.entry_id}), (outsider, set())):
                        refresh = await hass.auth.async_create_refresh_token(
                            current_user, client_id=f"http://127.0.0.1:{port}/"
                        )
                        token = hass.auth.async_create_access_token(refresh)
                        headers = {"Authorization": f"Bearer {token}", "Accept": "application/json"}
                        async def rpc(method, params=None):
                            payload = {"jsonrpc": "2.0", "id": 1, "method": method}
                            if params is not None:
                                payload["params"] = params
                            async with session.post(f"http://127.0.0.1:{port}/api/mcp", headers=headers, json=payload) as response:
                                self.assertEqual(response.status, 200, await response.text())
                                return await response.json()

                        listing = await rpc("tools/list")
                        self.assertEqual(
                            {tool["name"] for tool in listing["result"]["tools"]},
                            {"bakalari_list_accounts", "bakalari_get_data"},
                        )
                        call = await rpc("tools/call", {"name": "bakalari_list_accounts", "arguments": {}})
                        result_data = json.loads(call["result"]["content"][0]["text"])
                        self.assertEqual({item["entry_id"] for item in result_data["accounts"]}, visible)
                        if current_user is member:
                            data = await rpc("tools/call", {
                                "name": "bakalari_get_data",
                                "arguments": {"entry_id": first.entry_id, "category": "grades"},
                            })
                            self.assertEqual(json.loads(data["result"]["content"][0]["text"])["entry_id"], first.entry_id)
                        if current_user is outsider:
                            denied = await rpc("tools/call", {
                                "name": "bakalari_get_data",
                                "arguments": {"entry_id": first.entry_id, "category": "grades"},
                            })
                            self.assertTrue(denied["result"]["isError"])

                # A cached API instance must honor changes and revocation immediately.
                await self._grant_access(hass, first, [member.id, reader.id], allow_mcp=False)
                with self.assertRaises(HomeAssistantError):
                    await self._call(api, "bakalari_get_data", entry_id=first.entry_id, category="grades")

                reader_api = await self._get_api(hass, reader.id)
                with self.assertRaises(HomeAssistantError):
                    await self._call(
                        reader_api, "bakalari_set_homework_done", entry_id=first.entry_id, homework_id="h1", done=True
                    )
                update_homework.assert_not_awaited()
            finally:
                await asyncio.wait_for(hass.async_stop(force=True), timeout=12)

    async def _add_account(self, hass, url):
        flow = await hass.config_entries.flow.async_init("bakalari", context={"source": "user"})
        result = await hass.config_entries.flow.async_configure(
            flow["flow_id"], {"url": url, "username": "student", "password": "synthetic-password"}
        )
        self.assertIs(result["type"], FlowResultType.CREATE_ENTRY, result)
        return result["result"]

    async def _grant_access(self, hass, entry, user_ids, *, allow_mcp=False):
        flow = await hass.config_entries.options.async_init(entry.entry_id)
        result = await hass.config_entries.options.async_configure(
            flow["flow_id"], {"allowed_users": user_ids, "allow_mcp": allow_mcp}
        )
        self.assertIs(result["type"], FlowResultType.CREATE_ENTRY, result)

    async def _get_api(self, hass, user_id, *, platform="mcp_server"):
        context = llm.LLMContext(
            platform=platform,
            context=Context(user_id=user_id) if user_id else None,
            language="en",
            assistant="conversation",
            device_id=None,
        )
        return await llm.async_get_api(hass, "bakalari", context)

    async def _call(self, api, name, **args):
        return await api.async_call_tool(llm.ToolInput(tool_name=name, tool_args=args))
