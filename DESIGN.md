# nakih design notes

Scope: merge base for Git repositories, nothing else.

- Deterministic output: findings are sorted before printing.
- No network access and no dependencies.
- Merged branches are not always deleted on the remote, so the parser treats that case explicitly.
