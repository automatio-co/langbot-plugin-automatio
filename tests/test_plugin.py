import asyncio
import importlib
import sys
from pathlib import Path

import pytest
import yaml
from automatio import AsyncAutomatio, AutomatioError, Page, Screenshot, SearchResult, Task

ROOT = Path(__file__).parents[1]
sys.path.insert(0, str(ROOT))
MANIFESTS = sorted((ROOT / "components/tools").glob("*.yaml"))


def tool(name, **config):
    """The tool as LangBot builds it: the class its manifest names, with the plugin on it."""
    manifest = yaml.safe_load((ROOT / f"components/tools/{name}.yaml").read_text())
    entry = manifest["execution"]["python"]
    module = importlib.import_module(f"components.tools.{Path(entry['path']).stem}")
    made = getattr(module, entry["attr"])()
    made.plugin = importlib.import_module("main").Automatio()
    made.plugin.config = {"api_key": "k", **config}
    return made


def call(made, **params):
    return asyncio.run(made.call(params, None, 0))


@pytest.mark.parametrize("path", MANIFESTS, ids=lambda p: p.stem)
def test_manifest(path):
    manifest = yaml.safe_load(path.read_text())
    assert manifest["metadata"]["name"] == f"automatio_{path.stem}"
    parameters = manifest["spec"]["parameters"]
    assert set(parameters["required"]) <= set(parameters["properties"])
    assert all(value["description"] for value in parameters["properties"].values())
    assert tool(path.stem)


def test_search(monkeypatch):
    seen = {}

    async def search(self, query, *, country=None, language=None):
        seen.update(query=query, country=country, language=language)
        return [SearchResult("A", "https://a.example", "about a", None)]

    monkeypatch.setattr(AsyncAutomatio, "search", search)
    assert (
        call(tool("search_web", country="de", language=""), query="cats") == "A\nhttps://a.example\nabout a"
    )
    assert seen == {"query": "cats", "country": "de", "language": None}


def test_long_page_says_that_it_is_cut(monkeypatch):
    async def read_page(self, url):
        return Page(url, "T", "x" * 900)

    monkeypatch.setattr(AsyncAutomatio, "read_page", read_page)
    answer = call(tool("read_web_page", max_page_chars=500), url="https://a.example")
    assert answer.endswith("[The first 500 of 900 characters.]")


def test_screenshot(monkeypatch):
    async def screenshot(self, url, *, device=None, full_page=None):
        return Screenshot("https://p.example/1.png", device, None)

    monkeypatch.setattr(AsyncAutomatio, "screenshot", screenshot)
    assert call(tool("take_screenshot"), url="https://a.example") == "https://p.example/1.png"


def test_task_that_outlasts_the_call_keeps_its_id(monkeypatch):
    async def run_task(self, goal, *, max_wait):
        assert max_wait < 180
        return Task("t1", "running", None, 0)

    async def get_task(self, task_id):
        return Task(task_id, "completed", "144", 3)

    monkeypatch.setattr(AsyncAutomatio, "run_task", run_task)
    monkeypatch.setattr(AsyncAutomatio, "get_task", get_task)
    assert call(tool("run_task"), goal="g") == "The task is still running. Task ID: t1"
    assert call(tool("get_task"), task_id="t1") == "Task t1: completed\n\n144"


def test_refusal_and_missing_key_reach_the_model(monkeypatch):
    assert "Create a key at" in call(tool("search_web", api_key=""), query="q")

    async def search(self, query, **_):
        raise AutomatioError("Automatio (402): Out of credits.", 402)

    monkeypatch.setattr(AsyncAutomatio, "search", search)
    assert call(tool("search_web"), query="q") == "Automatio (402): Out of credits."


def test_langbots_own_loader_finds_every_tool(monkeypatch):
    from langbot_plugin.cli.commands.runplugin import discover_plugin_components
    from langbot_plugin.utils.discover.engine import ComponentDiscoveryEngine

    monkeypatch.chdir(ROOT)
    engine = ComponentDiscoveryEngine()
    plugin = engine.load_component_manifest(path="manifest.yaml", owner="builtin", no_save=True)
    found = discover_plugin_components(plugin, engine)
    assert plugin.get_python_component_class().__name__ == "Automatio"
    assert sorted(component.metadata.name for component in found) == [
        f"automatio_{path.stem}" for path in MANIFESTS
    ]
    assert all(component.get_python_component_class() for component in found)
