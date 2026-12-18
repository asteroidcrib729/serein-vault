## Summary

Describe the change and why it is needed.

## Verification

- [ ] `uv run --locked ruff check .`
- [ ] `uv run --locked ruff format --check .`
- [ ] `uv run --locked ruff check src packaging --select S`
- [ ] `uv run --locked --group packaging pytest`
- [ ] `uv run --locked --all-groups pip-audit`

## Security & Hygiene Checklist

- [ ] No real `.svdb`, `.svault`, `.lock`, or secret/credential files are included.
- [ ] Any new GitHub Actions are pinned to a full 40-character commit SHA.
- [ ] Documentation (`README.md`, `docs/`, `CHANGELOG.md`) is updated if behavior or structure changed.
