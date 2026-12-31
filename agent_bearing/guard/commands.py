"""Recognizes git commands that destroy uncommitted work."""
from __future__ import annotations

import shlex

PUNCTUATION = "();<>|&\n"
SEPARATOR_CHARS = set("();|&\n")
OPTIONS_WITH_VALUE = {"-C", "-c"}


def _split(line: str) -> list:
    lexer = shlex.shlex(line, posix=True, punctuation_chars=PUNCTUATION)
    lexer.whitespace = " \t\r"
    lexer.whitespace_split = True
    commands = [[]]
    for token in lexer:
        if set(token) <= SEPARATOR_CHARS:
            commands.append([])
        else:
            commands[-1].append(token)
    return commands


def _git_args(words: list) -> list:
    while words and "=" in words[0]:
        words = words[1:]
    if words[:1] != ["git"]:
        return []
    args = words[1:]
    while args and args[0].startswith("-"):
        args = args[2:] if args[0] in OPTIONS_WITH_VALUE else args[1:]
    return args


def _has_flag(args: list, short: str, long: str) -> bool:
    return any(
        arg == long or (arg[:1] == "-" and arg[:2] != "--" and short in arg)
        for arg in args
    )


def _restores_files(args: list) -> bool:
    unstage_only = "--staged" in args and not _has_flag(args, "W", "--worktree")
    return not unstage_only


RULES = {
    "reset": lambda args: "--hard" in args,
    "clean": lambda args: _has_flag(args, "f", "--force"),
    "checkout": lambda args: "--" in args or "." in args or _has_flag(args, "f", "--force"),
    "switch": lambda args: "--discard-changes" in args or _has_flag(args, "f", "--force"),
    "restore": _restores_files,
    "stash": lambda args: args[:1] in (["drop"], ["clear"]),
}


def _destroys(words: list) -> bool:
    args = _git_args(words)
    return bool(args) and args[0] in RULES and RULES[args[0]](args[1:])


def is_destructive(line: str) -> bool:
    try:
        commands = _split(line)
    except ValueError:
        return False
    return any(map(_destroys, commands))
