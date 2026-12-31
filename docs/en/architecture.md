# Architecture

```
agent hook -> scripts/agent_bearing.py -> cli -> commands
                                                |-- agents/  input and output of each agent
                                                |-- rules/   catalog, settings, precedence
                                                |-- guard/   destructive command detection
                                                |-- memory/  files, caps, context pieces
```

- `rules`, `guard` and `memory` know nothing about any agent. A new agent changes only `agents/`.
- Standard library only.
- Hooks fail open on input they do not understand: a broken payload never stops your work.
- A linked git worktree is never blocked, so there is always a place to work freely.
