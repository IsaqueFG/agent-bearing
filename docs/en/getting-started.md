# Getting started

## 1. Install
For Claude Code, see the [quick start](../../README.md#quick-start-claude-code). For other agents, clone this repository and follow [Agents](agents.md). In the commands below, `agent-bearing` means `python3 /path/to/agent-bearing/scripts/agent_bearing.py`.

## 2. Create the project memory
```bash
agent-bearing init
```
This adds `.agent-bearing/` to your repository and never overwrites existing files.

| File | Purpose |
|---|---|
| `map/1..4-*.md` | Who we are, where we are, what is decided, what we do |
| `memory/MEMORY.md` | One line per memory, 200 lines at most |
| `baton.md` | Work in progress. The `## Status` section is always loaded first |

Review the generated files and commit them like any other file. Do not put secrets in them.

## 3. Keep it small
Each file stays under 9,500 characters. Add `agent-bearing check-caps` to a pre-commit hook or to CI to enforce it.

## 4. Choose your rules
```bash
agent-bearing rules list
```
See [Rules, clients and projects](rules.md).
