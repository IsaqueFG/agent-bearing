import json
import subprocess
import sys

import pytest
from conftest import ROOT

from agent_bearing import cli

FILES = {
    "gemini": ".gemini/settings.json",
    "antigravity": ".agents/hooks.json",
    "grok": ".grok/hooks/agent-bearing.json",
    "muse": ".muse/hooks.json",
}


def commands(data):
    if isinstance(data, dict):
        found = [data["command"]] if "command" in data else []
        return found + [c for value in data.values() for c in commands(value)]
    if isinstance(data, list):
        return [c for item in data for c in commands(item)]
    return []


@pytest.mark.parametrize("agent", sorted(FILES))
def test_connect_writes_hooks_and_is_idempotent(repo, run, agent):
    assert run("connect", agent)[0] == 0
    first = (repo / FILES[agent]).read_text()
    run("connect", agent)
    assert (repo / FILES[agent]).read_text() == first
    assert any("guard --agent " + agent in c for c in commands(json.loads(first)))


def test_connect_keeps_existing_settings(repo, run):
    path = repo / ".gemini" / "settings.json"
    path.parent.mkdir()
    mine = {"theme": "dark", "hooks": {"BeforeTool": [{"hooks": [{"type": "command", "command": "mine"}]}]}}
    path.write_text(json.dumps(mine))
    run("connect", "gemini")
    data = json.loads(path.read_text())
    assert data["theme"] == "dark" and "mine" in commands(data)


def test_connect_refuses_to_replace_invalid_json(repo, run):
    path = repo / ".muse" / "hooks.json"
    path.parent.mkdir()
    path.write_text("{broken")
    assert run("connect", "muse")[0] == 2
    assert path.read_text() == "{broken"


def test_sync_rules_keeps_user_text(repo, run):
    agents = repo / "AGENTS.md"
    agents.write_text("# Mine\n")
    run("sync-rules")
    run("rules", "enable", "infrastructure-as-code")
    run("sync-rules")
    text = agents.read_text()
    assert text.startswith("# Mine\n") and text.count("agent-bearing:start") == 1
    assert "Infrastructure as code" in text


def load(name):
    return json.loads((ROOT / name).read_text())


def test_manifests_agree():
    manifest = load(".claude-plugin/plugin.json")
    codex = load(".codex-plugin/plugin.json")
    assert (codex["name"], codex["version"]) == (manifest["name"], manifest["version"])
    for market in (".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json"):
        assert [p["name"] for p in load(market)["plugins"]] == [manifest["name"]]


def test_plugin_hooks_run_real_commands():
    found = commands(load("hooks/hooks.json"))
    assert found
    for command in found:
        assert "${CLAUDE_PLUGIN_ROOT}/scripts/agent_bearing.py" in command
        cli.build_parser().parse_args(command.split('agent_bearing.py" ')[1].split())


def test_entry_point_runs_from_any_folder(tmp_path):
    result = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "agent_bearing.py"), "rules", "list"],
        cwd=tmp_path, capture_output=True, text=True,
    )
    assert result.returncode == 0 and "tests-first" in result.stdout
