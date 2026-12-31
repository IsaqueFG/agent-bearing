"""Decides whether a shell command may run."""
from __future__ import annotations

from pathlib import Path

from agent_bearing import git
from agent_bearing.guard.commands import is_destructive
from agent_bearing.rules.resolve import active_rules

RULE = "protect-uncommitted-work"
MESSAGE = (
    "agent-bearing: blocked, this command discards uncommitted work. "
    "Check `git status --porcelain` and isolate with `git worktree add`."
)


def _guarded(folder: Path) -> bool:
    enabled = any(rule.id == RULE for rule in active_rules(folder))
    return enabled and git.is_main_checkout(folder)


def check(folder: Path, command: str) -> str:
    """The block message, or an empty string."""
    return MESSAGE if is_destructive(command) and _guarded(folder) else ""
