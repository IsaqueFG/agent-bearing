"""Reads the hook input of any supported agent."""
from __future__ import annotations

import json
import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Event:
    folder: Path
    session: str
    command: str


def _dict(value) -> dict:
    return value if isinstance(value, dict) else {}


def _first(data: dict, *keys) -> str:
    return next((str(data[key]) for key in keys if data.get(key)), "")


def _command(data: dict) -> str:
    call = _dict(data.get("toolCall"))
    for source in (data.get("tool_input"), data.get("toolInput"), call.get("args")):
        found = _first(_dict(source), "command", "CommandLine")
        if found:
            return found
    return ""


def _folder(data: dict) -> Path:
    workspaces = data.get("workspacePaths") or [""]
    found = _first(data, "cwd", "workspaceRoot") or str(workspaces[0])
    fallback = os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()
    return Path(found or fallback)


def read(text: str) -> Event:
    try:
        data = _dict(json.loads(text))
    except ValueError:
        data = {}
    session = _first(data, "session_id", "sessionId", "conversationId")
    return Event(_folder(data), session, _command(data))
