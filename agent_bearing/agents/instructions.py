"""Keeps a managed block of the active rules in AGENTS.md."""
from __future__ import annotations

import re
from pathlib import Path

from agent_bearing import files
from agent_bearing.rules.resolve import render

START = "<!-- agent-bearing:start -->"
END = "<!-- agent-bearing:end -->"


def sync(repo: Path) -> Path:
    path = repo / "AGENTS.md"
    text = files.read_text(path)
    block = f"{START}\n{render(repo)}\n{END}\n"
    pattern = re.compile(f"{re.escape(START)}.*?{re.escape(END)}\n?", re.DOTALL)
    if pattern.search(text):
        text = pattern.sub(lambda _: block, text)
    else:
        text = text + ("\n" if text else "") + block
    files.write_text(path, text)
    return path
