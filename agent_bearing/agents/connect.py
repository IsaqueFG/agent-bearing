"""Writes project hooks for agents that do not install this repository as a plugin."""
from __future__ import annotations

from pathlib import Path

from agent_bearing import files

ENTRY = Path(__file__).resolve().parents[2] / "scripts" / "agent_bearing.py"
PIECES = ("rules", "map", "baton", "index")

# agent: hooks file, prompt event, tool event, compaction event, shell tool name
TARGETS = {
    "gemini": (".gemini/settings.json", "BeforeAgent", "BeforeTool", "PreCompress", "run_shell_command"),
    "grok": (".grok/hooks/agent-bearing.json", "UserPromptSubmit", "PreToolUse", "PreCompact", "Bash"),
    "muse": (".muse/hooks.json", "UserPromptSubmit", "PreToolUse", "PreCompact", "Bash"),
    "antigravity": (".agents/hooks.json", "PreInvocation", "PreToolUse", "", "run_command"),
}


def _hook(agent: str, *args: str) -> dict:
    command = " ".join([f'python3 "{ENTRY}"', *args, "--agent", agent])
    return {"type": "command", "command": command}


def _group(hooks: list, matcher: str = "") -> list:
    group = {"hooks": hooks}
    if matcher:
        group["matcher"] = matcher
    return [group]


def _context(agent: str) -> list:
    return [_hook(agent, "context", piece) for piece in PIECES]


def _events(agent: str) -> dict:
    _, prompt, tool, compact, shell = TARGETS[agent]
    return {
        prompt: _group(_context(agent)),
        tool: _group([_hook(agent, "guard")], shell),
        compact: _group([_hook(agent, "snapshot")]),
    }


def _merge(data: dict, agent: str) -> dict:
    """Keeps every hook that is not ours."""
    hooks = data.setdefault("hooks", {})
    for event, groups in _events(agent).items():
        others = [group for group in hooks.get(event, []) if "agent_bearing.py" not in str(group)]
        hooks[event] = others + groups
    return data


def _antigravity(data: dict, agent: str) -> dict:
    data["agent-bearing"] = {
        "PreInvocation": _context(agent),
        "PreToolUse": _group([_hook(agent, "guard")], TARGETS[agent][4]),
    }
    return data


def connect(agent: str, repo: Path) -> Path:
    path = repo / TARGETS[agent][0]
    writer = _antigravity if agent == "antigravity" else _merge
    files.write_json(path, writer(files.read_json(path), agent))
    return path
