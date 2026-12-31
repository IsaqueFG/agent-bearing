# Agentes

Só o Claude Code foi testado de ponta a ponta. As outras integrações seguem a documentação de cada fabricante. Conte o que encontrar.

## Claude Code (plugin)
```bash
claude plugin marketplace add IsaqueFG/agent-bearing
claude plugin install agent-bearing@agent-bearing
```

## Codex CLI (plugin)
```bash
codex plugin marketplace add IsaqueFG/agent-bearing
```
Depois instale pela lista de plugins e revise os hooks: o Codex não roda hooks de plugin antes de você confiar neles.

## Gemini CLI, Antigravity, Grok Build, Muse Code
Clone este repositório uma vez e rode dentro de cada projeto:
```bash
python3 /caminho/do/agent-bearing/scripts/agent_bearing.py connect gemini
```
Troque `gemini` por `antigravity`, `grok` ou `muse`. As configurações existentes são mantidas. O arquivo gravado contém o caminho do seu clone, então não o compartilhe com quem clonou em outro lugar. Alguns agentes pedem que você confie nos hooks do projeto antes de rodá-los.

Limites conhecidos pela documentação dos fabricantes:
- O Antigravity não tem evento antes da compactação, então não há registro automático.
- Grok Build e Muse Code não documentam como um hook acrescenta contexto. Se a memória não aparecer, use `sync-rules`.
- O Muse Code não documenta como um hook bloqueia um comando. Não conte com a proteção nele.

## Qualquer agente que leia AGENTS.md
```bash
agent-bearing sync-rules
```
Grava as regras ativas entre os marcadores `agent-bearing:start` e `agent-bearing:end`. O texto fora deles é mantido. Rode de novo depois de mudar regras.
