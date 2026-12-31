# Agents

Only Claude Code has been tested end to end. The other integrations follow each vendor's documentation. Please report what you find.

## Claude Code (plugin)
```bash
claude plugin marketplace add IsaqueFG/agent-bearing
claude plugin install agent-bearing@agent-bearing
```

## Codex CLI (plugin)
```bash
codex plugin marketplace add IsaqueFG/agent-bearing
```
Then install it from the plugin list and review the hooks: Codex does not run plugin hooks until you trust them.

## Gemini CLI, Antigravity, Grok Build, Muse Code
Clone this repository once, then run inside each project:
```bash
python3 /path/to/agent-bearing/scripts/agent_bearing.py connect gemini
```
Replace `gemini` with `antigravity`, `grok` or `muse`. Existing settings are kept. The file written holds the path of your clone, so do not share it with people who cloned elsewhere. Some agents ask you to trust project hooks before running them.

Known limits from vendor documentation:
- Antigravity has no pre-compaction event, so no automatic snapshot.
- Grok Build and Muse Code do not document how a hook adds context. If the memory does not show up, use `sync-rules`.
- Muse Code does not document how a hook blocks a command. Do not rely on the guardrail there.

## Any agent that reads AGENTS.md
```bash
agent-bearing sync-rules
```
Writes the active rules between `agent-bearing:start` and `agent-bearing:end` markers. Text outside them is kept. Run it again after changing rules.
