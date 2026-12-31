"""Command line definition."""
from __future__ import annotations

import argparse
import sys

from agent_bearing import commands
from agent_bearing.agents.connect import TARGETS
from agent_bearing.agents.output import AGENTS
from agent_bearing.errors import UserError
from agent_bearing.memory.context import PIECES
from agent_bearing.rules.config import LANGUAGES


def _command(subparsers, name: str, function, help_text: str):
    parser = subparsers.add_parser(name, help=help_text)
    parser.set_defaults(function=function)
    return parser


def _hook_commands(subparsers) -> None:
    context = _command(subparsers, "context", commands.show_context, "print one piece of context")
    context.add_argument("piece", choices=["rules", *PIECES])
    context.add_argument("--force", action="store_true")
    guard = _command(subparsers, "guard", commands.guard, "check a shell command (hook)")
    snapshot = _command(subparsers, "snapshot", commands.snapshot, "save git state in the baton")
    for parser in (context, guard, snapshot):
        parser.add_argument("--agent", choices=AGENTS, default="claude")


def _project_commands(subparsers) -> None:
    for name, function, text in (
        ("init", commands.init, "create the project memory"),
        ("check-caps", commands.check_caps, "fail when a memory file is too large"),
        ("sync-rules", commands.sync_rules, "write active rules into AGENTS.md"),
    ):
        _command(subparsers, name, function, text).add_argument("path", nargs="?", default=".")
    connect = _command(subparsers, "connect", commands.connect_agent, "write hooks for an agent")
    connect.add_argument("target", choices=sorted(TARGETS))
    connect.add_argument("path", nargs="?", default=".")


def _rule_commands(subparsers) -> None:
    rules = subparsers.add_parser("rules", help="list, enable or disable rules")
    actions = rules.add_subparsers(dest="action", required=True)
    _command(actions, "list", commands.list_rules, "show rules for this folder")
    for action in ("enable", "disable"):
        parser = _command(actions, action, commands.switch_rule, f"{action} a rule")
        parser.add_argument("id")
        parser.add_argument("--client")
        parser.add_argument("--project")


def _registry_commands(subparsers) -> None:
    client = subparsers.add_parser("client", help="register a client")
    client_actions = client.add_subparsers(dest="action", required=True)
    _command(client_actions, "add", commands.add_client, "add a client").add_argument("name")
    project = subparsers.add_parser("project", help="register a project")
    project_actions = project.add_subparsers(dest="action", required=True)
    add = _command(project_actions, "add", commands.add_project, "add a project")
    add.add_argument("client")
    add.add_argument("name")
    add.add_argument("--path", default=".")
    language = _command(subparsers, "language", commands.language, "language of the rules")
    language.add_argument("value", choices=LANGUAGES)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="agent-bearing")
    subparsers = parser.add_subparsers(dest="command", required=True)
    for register in (_hook_commands, _project_commands, _rule_commands, _registry_commands):
        register(subparsers)
    return parser


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return args.function(args)
    except UserError as error:
        print(f"agent-bearing: {error}", file=sys.stderr)
        return 2
