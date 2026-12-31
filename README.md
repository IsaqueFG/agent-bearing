# Agent Bearing

**Project memory, working rules and safety guardrails for AI coding agents.**

[Português](README.pt-BR.md)

Agents forget between sessions, and one careless command can erase work that was never committed. Agent Bearing gives any project three things:

| | |
|---|---|
| **Memory** | A short project map, a memory index and a hand-off note ("baton"), loaded when a session starts and saved before the context is compacted. |
| **Rules** | Working rules you switch on or off for everything, for one client, or for one project. Add your own in Markdown. |
| **Guardrail** | Blocks git commands that discard uncommitted work in your main checkout. |

Your clients, projects and rules stay on your computer, in `~/.config/agent-bearing/`. The repository ships none.

## Quick start (Claude Code)

```bash
claude plugin marketplace add IsaqueFG/agent-bearing
claude plugin install agent-bearing@agent-bearing
```

Then ask: *"Set up Agent Bearing for this project."* Requires Python 3.9+ and git. No other dependencies.

## Supported agents

| Agent | How | Status |
|---|---|---|
| Claude Code | Plugin | Tested |
| Codex CLI | Plugin | Built from vendor docs, not tested yet |
| Gemini CLI | `connect gemini` | Built from vendor docs, not tested yet |
| Google Antigravity | `connect antigravity` | Built from vendor docs, not tested yet |
| Grok Build | `connect grok` | Built from vendor docs, not tested yet |
| Muse Code | `connect muse` | Partly documented by the vendor, not tested yet |

Any other agent that reads `AGENTS.md` gets the rules with `sync-rules`. See [Agents](docs/en/agents.md).

## Documentation

- [Getting started](docs/en/getting-started.md)
- [Rules, clients and projects](docs/en/rules.md)
- [Agents](docs/en/agents.md)
- [Architecture](docs/en/architecture.md)
- [Contributing](CONTRIBUTING.md) and [Security](SECURITY.md)

## What the guardrail is not

It is a safety net against mistakes, not a security sandbox. A command hidden in a script or in `bash -c` gets through.

## Services and support

Help with setup, team rules and training: [Services](docs/en/services.md).

## Credits and license

The memory layout is inspired by the [Hipocampo](https://ksmit.com.br/en/blog/hipocampo) technique. Released under the [MIT License](LICENSE).
