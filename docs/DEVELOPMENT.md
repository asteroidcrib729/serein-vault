# Development Setup and Local Environment

[README](../README.md) · [Validation](VALIDATION.md) · [Packaging](PACKAGING.md) · [Security Design](SECURITY.md)

## VS Code Workspace

Open this repository folder in VS Code and run **Terminal → Run Task → Serein: sync environment**, or execute:

```powershell
uv sync --locked --group packaging
```

The workspace configuration in `.vscode/` points Python and `debugpy` to `.venv/Scripts/python.exe` (with Linux/macOS overrides), enables pytest discovery over `tests/`, and recommends Python, Pyrefly, Ruff, and debugpy.

If VS Code has cached a previous interpreter, run **Python: Select Interpreter** once and choose the project's `.venv`. See [VS Code Python environments](https://code.visualstudio.com/docs/python/environments).

## Refreshing After Moving or Renaming the Repository

Source files and `.vscode/` settings use workspace-relative paths, but an existing `.venv` stores absolute paths in editable installs, script trampolines, and activation scripts. After relocating the repository directory, refresh `.venv` without altering locked dependency versions:

```powershell
uv --cache-dir .venv/.uv-cache venv --allow-existing --python 3.14.7 --offline .venv
uv --cache-dir .venv/.uv-cache sync --locked --group packaging --reinstall --offline
```

Omit `--offline` if the local `.venv/.uv-cache` or Python installation is not yet populated. Reopen VS Code in the new folder and re-select `.venv` if prompted.

## Quality & Security Checks

```powershell
uv sync --locked
uv run --locked ruff check .
uv run --locked ruff format --check .
uv run --locked pytest
uv run --locked pip-audit
uv build --no-sources
```

## CI Build and Draft Releases

Both Windows installer workflows (`windows-exe.yml` and `windows-msix.yml`) run a **build → draft** pipeline:

- Pull requests run full builds and tests without creating releases.
- Pushes to `main`, `v*` tags, or manual dispatches (with `create_draft=true`) create an **unpublished** draft release pinned to the built commit SHA using tag `preview-<format>-<12-char-sha>-<run-id>-<attempt>`.
- `packaging/create_draft.py` verifies clean-tree provenance, `SHA256SUMS.txt` completeness, smoke/install reports, and uploaded GitHub asset digests before finalizing the draft.
- Both EXE and MSIX builds are unsigned previews; production code signing and Store publication remain separate manual steps. See [Windows installers](PACKAGING.md) for details.
