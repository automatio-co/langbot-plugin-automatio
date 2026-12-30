from __future__ import annotations

from typing import Any

from automatio import AsyncAutomatio, AutomatioError
from langbot_plugin.api.definition.components.tool.tool import Tool
from langbot_plugin.api.entities.builtin.provider import session as provider_session


class SearchWeb(Tool):
    async def call(self, params: dict[str, Any], session: provider_session.Session, query_id: int) -> str:
        # Read on every call: one plugin object serves several conversations, and the settings can change.
        config = self.get_plugin_config()
        client = AsyncAutomatio(config.get("api_key") or "")
        try:
            found = await client.search(
                params["query"],
                country=config.get("country") or None,
                language=config.get("language") or None,
            )
            if not found:
                return "No results for that query."
            return "\n\n".join(
                "\n".join(line for line in (page.title, page.url, page.date, page.description) if line)
                for page in found
            )
        except AutomatioError as error:
            return str(error)
