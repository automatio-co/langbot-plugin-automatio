from __future__ import annotations

from automatio import Task
from langbot_plugin.api.definition.plugin import BasePlugin


class Automatio(BasePlugin):
    async def initialize(self) -> None:
        pass

    @staticmethod
    def describe(task: Task) -> str:
        """The text the model gets about a task."""
        if task.status == "running":
            return f"The task is still running. Task ID: {task.id}"
        return f"Task {task.id}: {task.status}\n\n{task.result or 'It has no result.'}"
