from __future__ import annotations

from typing import Any

from automatio import AsyncAutomatio, AutomatioError
from langbot_plugin.api.definition.components.tool.tool import Tool
from langbot_plugin.api.entities.builtin.provider import session as provider_session

# LangBot ends a tool call after 180 seconds.
MAX_WAIT_SECONDS = 150.0


class RunTask(Tool):
    async def call(self, params: dict[str, Any], session: provider_session.Session, query_id: int) -> str:
        # Read on every call: one plugin object serves several conversations, and the settings can change.
        config = self.get_plugin_config()
        client = AsyncAutomatio(config.get("api_key") or "")
        try:
            return self.plugin.describe(await client.run_task(params["goal"], max_wait=MAX_WAIT_SECONDS))
        except AutomatioError as error:
            return str(error)
