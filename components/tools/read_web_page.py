from __future__ import annotations

from typing import Any

from automatio import AsyncAutomatio, AutomatioError
from langbot_plugin.api.definition.components.tool.tool import Tool
from langbot_plugin.api.entities.builtin.provider import session as provider_session


class ReadWebPage(Tool):
    async def call(self, params: dict[str, Any], session: provider_session.Session, query_id: int) -> str:
        # Read on every call: one plugin object serves several conversations, and the settings can change.
        config = self.get_plugin_config()
        client = AsyncAutomatio(config.get("api_key") or "")
        try:
            text = (await client.read_page(params["url"])).content
            if not text:
                return "The page has no readable text."
            limit = int(config.get("max_page_chars") or 8000)
            return (
                text
                if len(text) <= limit
                else f"{text[:limit]}\n\n[The first {limit} of {len(text)} characters.]"
            )
        except AutomatioError as error:
            return str(error)
