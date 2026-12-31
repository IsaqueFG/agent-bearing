"""Remembers which pieces a session already received."""
from __future__ import annotations

import hashlib
from pathlib import Path

from agent_bearing import files
from agent_bearing.rules import config


def already_sent(folder: Path, session: str, piece: str) -> bool:
    """Marks the piece as sent; True if it had been sent before."""
    if not session:
        return False
    key = hashlib.sha256(f"{folder}|{session}|{piece}".encode()).hexdigest()[:24]
    mark = config.home() / "state" / key
    if mark.exists():
        return True
    files.write_text(mark, "")
    return False
