---
title: Protect uncommitted work
title_pt: Proteger trabalho não commitado
default: on
---
- A working checkout may hold changes that exist nowhere else. Never discard them.
- Do not hard-reset, force-clean, restore files over local edits or drop stashes there.
- To work in isolation, use `git worktree add` or a temporary clone.
- Before switching branches, run `git status --porcelain`. If a change is not yours, stop and report it.

<!-- pt-BR -->
- Um checkout de trabalho pode ter mudanças que não existem em nenhum outro lugar. Nunca as descarte.
- Não faça reset forçado, limpeza forçada, restauração por cima de edições locais nem descarte de stash nele.
- Para trabalhar isolado, use `git worktree add` ou um clone temporário.
- Antes de trocar de branch, rode `git status --porcelain`. Se houver mudança que não é sua, pare e avise.
