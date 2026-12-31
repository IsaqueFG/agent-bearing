---
name: rules
description: List, enable, disable or add Agent Bearing working rules, globally or for one client or project.
---

# Manage rules

- List: `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/agent_bearing.py" rules list`
- Switch: `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/agent_bearing.py" rules enable <id>` or `disable <id>`, optionally with `--client <name>` and `--project <name>`.
- New rule: create `~/.config/agent_bearing/rules/<id>.md` with `title:` front matter. A rule with a built-in id replaces it.

Change rules only when the user asks.
