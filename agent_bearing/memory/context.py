"""The pieces of memory handed to the agent at the start of a session."""
from __future__ import annotations

import re
from datetime import datetime
from pathlib import Path

from agent_bearing import files, git
from agent_bearing.memory import paths

SNAPSHOT = "## Automatic snapshot"


def project_map(repo: Path) -> str:
    texts = [files.read_text(path) for path in paths.slices(repo)]
    if not texts:
        return ""
    return "\n".join([*texts, "### Git now", git.summary(repo)])


def _sections(text: str) -> list:
    return [part for part in re.split(r"(?m)^(?=## )", text) if part.strip()]


def baton(repo: Path) -> str:
    sections = _sections(files.read_text(paths.baton(repo)))
    sections.sort(key=lambda part: not part.startswith("## Status"))
    return "".join(sections)


def index(repo: Path) -> str:
    return files.read_text(paths.index(repo))


def snapshot(repo: Path) -> None:
    """Saves the git state in the baton before the context is compacted."""
    if not paths.root(repo).is_dir():
        return
    sections = _sections(files.read_text(paths.baton(repo)))
    kept = "".join(part for part in sections if not part.startswith(SNAPSHOT))
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    block = f"{SNAPSHOT} ({stamp})\n{git.summary(repo)}\n"
    files.write_text(paths.baton(repo), kept.rstrip("\n") + "\n\n" + block)


PIECES = {"map": project_map, "baton": baton, "index": index}
