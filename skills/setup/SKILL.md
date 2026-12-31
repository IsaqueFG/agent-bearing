---
name: setup
description: Set up Agent Bearing for the current project. Use when the user wants project memory, or to register a client or project.
---

# Set up Agent Bearing

1. Ask for the client and project names. Never invent them.
2. Run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/agent_bearing.py" init` in the repository.
3. Register: `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/agent_bearing.py" client add <client>` and `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/agent_bearing.py" project add <client> <project> --path .`
4. Show `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/agent_bearing.py" rules list` and ask which rules to switch.
5. Review the files in `.agent-bearing/map/`. Leave the commit to the user's normal flow.
