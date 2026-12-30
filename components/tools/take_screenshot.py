from __future__ import annotations

from typing import Any

from automatio import AsyncAutomatio, AutomatioError
from langbot_plugin.api.definition.components.tool.tool import Tool
from langbot_plugin.api.entities.builtin.provider import session as provider_session


class TakeScreenshot(Tool):
    async def call(self, params: dict[str, Any], session: provider_session.Session, query_id: int) -> str:
        # Read on every call: one plugin object serves several conversations, and the settings can change.
        config = self.get_plugin_config()
        client = AsyncAutomatio(config.get("api_key") or "")
        try:
            return (await client.screenshot(params["url"], device=params.get("device"))).screenshot_url
        except AutomatioError as error:
            return str(error)
