# Contributing to Serein Vault

Thank you for contributing to Serein Vault. Please keep changes aligned with the project's offline-first design, minimal runtime dependency boundary (`cryptography` only), and explicit verification standards.

## Development Environment

Requires Python **3.14.7** (with Tcl/Tk) and [uv](https://docs.astral.sh/uv/getting-started/installation/).

```powershell
uv python install 3.14.7
uv --cache-dir .venv/.uv-cache sync --locked --group packaging
```

See [docs/DEVELOPMENT.md](docs/DEVELOPMENT.md) for VS Code configuration and repository-relocation instructions.

## Before Opening a Pull Request

Run the full local validation suite:

```powershell
uv --cache-dir .venv/.uv-cache run --locked ruff check .
uv --cache-dir .venv/.uv-cache run --locked ruff format --check .
uv --cache-dir .venv/.uv-cache run --locked ruff check src packaging --select S
uv --cache-dir .venv/.uv-cache run --locked --group packaging pytest
uv --cache-dir .venv/.uv-cache run --locked --all-groups pip-audit
uv --cache-dir .venv/.uv-cache build --no-sources --out-dir .venv/dist
```

## Coding & Security Guidelines

- **Dependencies:** Do not add runtime dependencies without a clear cryptographic or platform justification; keep build/test tools in dependency groups.
- **Cryptography & Storage:** Preserve authenticated envelope versions (`SVDB\x00\x02\r\n`, `SEREIN1:`, `SVFILE\x01\n`), bounded header parsing, atomic publication, and transactional rollback.
- **UI & Threading:** Keep Tkinter/ttk updates strictly on the main thread; run vault and I/O operations on the single background worker.
- **GitHub Actions:** Pin every external action to its full 40-character commit SHA and use least-privilege `permissions`.
- **Vulnerability Reports:** Never report security issues in public issues or PRs; follow [SECURITY.md](SECURITY.md).
