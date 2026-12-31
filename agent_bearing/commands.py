"""One function per CLI command."""
from __future__ import annotations

import sys
from pathlib import Path

from agent_bearing.agents import connect, instructions, output, payload
from agent_bearing.errors import UserError
from agent_bearing.guard.check import check
from agent_bearing.memory import caps, context, scaffold, session
from agent_bearing.rules import catalog, config, resolve


def _event() -> payload.Event:
    return payload.read("" if sys.stdin.isatty() else sys.stdin.read())


def show_context(args) -> int:
    event = _event()
    render = resolve.render if args.piece == "rules" else context.PIECES[args.piece]
    text = render(event.folder)
    if not text:
        return 0
    if not args.force and session.already_sent(event.folder, event.session, args.piece):
        return 0
    return output.context(args.agent, caps.cut(text))


def guard(args) -> int:
    event = _event()
    return output.block(args.agent, check(event.folder, event.command))


def snapshot(args) -> int:
    context.snapshot(_event().folder)
    return 0


def check_caps(args) -> int:
    errors = caps.check(Path(args.path))
    for error in errors:
        print(f"agent-bearing: over the limit: {error}", file=sys.stderr)
    return 1 if errors else 0


def init(args) -> int:
    scaffold.init(Path(args.path).resolve())
    print("Project memory is ready in .agent-bearing/")
    return 0


def list_rules(args) -> int:
    active = {rule.id for rule in resolve.active_rules(Path.cwd())}
    language = config.load()["language"]
    for rule in catalog.catalog().values():
        print(f"[{'x' if rule.id in active else ' '}] {rule.id}: {rule.title(language)}")
    return 0


def switch_rule(args) -> int:
    if args.id not in catalog.catalog():
        raise UserError(f"unknown rule: {args.id}")
    data = config.load()
    config.scope(data, args.client, args.project)[args.id] = args.action == "enable"
    config.save(data)
    return 0


def add_client(args) -> int:
    config.add_client(args.name)
    return 0


def add_project(args) -> int:
    config.add_project(args.client, args.name, args.path)
    return 0


def language(args) -> int:
    data = config.load()
    data["language"] = args.value
    config.save(data)
    return 0


def connect_agent(args) -> int:
    print(f"Hooks written to {connect.connect(args.target, Path(args.path).resolve())}")
    return 0


def sync_rules(args) -> int:
    print(f"Rules written to {instructions.sync(Path(args.path).resolve())}")
    return 0
