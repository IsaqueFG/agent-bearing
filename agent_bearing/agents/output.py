"""Writes answers in the format each agent expects."""
from __future__ import annotations

import json
import sys

AGENTS = ("claude", "codex", "gemini", "antigravity", "grok", "muse")


def _gemini(text: str) -> str:
    return json.dumps({"hookSpecificOutput": {"additionalContext": text}})


def _antigravity(text: str) -> str:
    return json.dumps({"injectSteps": [{"systemMessage": text}]})


CONTEXT = {"gemini": _gemini, "antigravity": _antigravity}


def context(agent: str, text: str) -> int:
    if text:
        print(CONTEXT.get(agent, str)(text))
    return 0


def block(agent: str, message: str) -> int:
    if not message:
        return 0
    if agent == "antigravity":
        print(json.dumps({"decision": "deny", "reason": message}))
        return 0
    print(message, file=sys.stderr)
    return 2
