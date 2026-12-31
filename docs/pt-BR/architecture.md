# Arquitetura

```
hook do agente -> scripts/agent_bearing.py -> cli -> commands
                                                    |-- agents/  entrada e saída de cada agente
                                                    |-- rules/   catálogo, configuração, prioridade
                                                    |-- guard/   detecção de comando destrutivo
                                                    |-- memory/  arquivos, tetos, peças de contexto
```

- `rules`, `guard` e `memory` não conhecem nenhum agente. Um agente novo muda só `agents/`.
- Somente a biblioteca padrão.
- Os hooks deixam passar entradas que não entendem: uma entrada quebrada nunca para o seu trabalho.
- Um worktree ligado do git nunca é bloqueado, então sempre há um lugar para trabalhar à vontade.
