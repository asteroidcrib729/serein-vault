# Serein Vault

**Offline-first encrypted desktop vault using Argon2id, AES-256-GCM, and RSA-3072 with 117 automated tests.**

[![Validate](https://github.com/asteroidcrib729/serein-vault/actions/workflows/ci.yml/badge.svg)](https://github.com/asteroidcrib729/serein-vault/actions/workflows/ci.yml)
[![Windows EXE](https://github.com/asteroidcrib729/serein-vault/actions/workflows/windows-exe.yml/badge.svg)](https://github.com/asteroidcrib729/serein-vault/actions/workflows/windows-exe.yml)
[![Windows MSIX](https://github.com/asteroidcrib729/serein-vault/actions/workflows/windows-msix.yml/badge.svg)](https://github.com/asteroidcrib729/serein-vault/actions/workflows/windows-msix.yml)
[![CodeQL](https://github.com/asteroidcrib729/serein-vault/actions/workflows/codeql.yml/badge.svg)](https://github.com/asteroidcrib729/serein-vault/actions/workflows/codeql.yml)
[![Tests](https://img.shields.io/badge/tests-117%20passed-2ea44f)](development-plans/VALIDATION.md)
[![Python](https://img.shields.io/badge/python-3.14.7-3776ab)](pyproject.toml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

Serein Vault protects personal messages and large files inside an encrypted, single-owner local SQLite vault (`*.svdb`) with zero network services, zero plaintext database files on disk, and only one direct runtime dependency: PyCA `cryptography`.

![Serein Vault workspace](development-plans/assets/serein-vault.png)

## Quick Start

Requires [uv](https://docs.astral.sh/uv/getting-started/installation/) and desktop Python 3.14.7 with Tcl/Tk (Tk 9.0 on Windows).

```powershell
uv python install 3.14.7
uv sync --locked
uv run --locked python -m serein_vault
```

Alternate entry points: `uv run --locked python main.py` or `uv run --locked serein-vault`. See [development setup](development-plans/DEVELOPMENT.md) for VS Code integration and repository-relocation instructions.

## Features

| Area | Implementation |
| --- | --- |
| **Accounts** | Local signup, username/password login, 10-minute idle sign-out, and recovery-key password reset |
| **Authorization** | `VaultService` validates an open session and matching vault owner before every operation |
| **Messages** | Exact UTF-8 encryption (`SEREIN1:`), 1 B–1 MiB tokens, optional 80-char labels, and case-folded search |
| **Files** | Streaming 1 MiB chunk AES-256-GCM (`SVFILE\x01\n`) with progress, cooperative cancellation, and atomic hard-link publication |
| **Storage** | Whole-image AES-256-GCM encrypted in-memory SQLite (`SVDB\x00\x02\r\n`, up to 64 MiB), atomic saves, rollback, and sidecar locking |
| **Recovery & Backups** | 256-bit `SRK-` recovery keys, key rotation, read-only health checks, encrypted backups, and v1/EncryptZone key imports |
| **Interface** | Dark navy/teal Tkinter/ttk UI, PerMonitorV2 Windows DPI awareness, Tk 9 `TouchpadScroll`, and keyboard navigation |
| **Packaging & CI** | Reproducible PyInstaller + Inno Setup EXE and MakeAppx MSIX builds with provenance, checksums, and smoke probes |

## Security Architecture

Account credentials are separated from a randomly generated 32-byte database master key so password changes and recovery resets never re-key stored item identities:

```mermaid
flowchart LR
    A[Username + password] --> B[Argon2id]
    B --> C[Password-wrapped vault key]
    R[Saved recovery key] --> D[Recovery-wrapped vault key]
    C --> K[Random vault encryption key]
    D --> K
    K --> V[Encrypted SQLite image]
    V --> I[Account, password hash, RSA identity, item keys and history]
```

| Layer | Design |
| --- | --- |
| **Key Derivation** | Argon2id (16 B salt, 64 MiB memory, 3 iterations, 4 lanes) bound to `canonical_username + NUL + password` |
| **Password Hash** | Separately salted Argon2id PHC hash stored inside encrypted SQLite |
| **Vault Image** | In-memory SQLite (`temp_store=MEMORY`, `trusted_schema=OFF`) serialized and encrypted with AES-256-GCM |
| **Item Wrapping** | Fresh 32-byte AES-256-GCM key per message/file wrapped under RSA-3072 OAEP (`SHA-256` / `MGF1-SHA-256`) |
| **Persistence** | Temp-file `fsync`, atomic `os.replace` / non-clobbering `os.link`, rollback on error, sidecar lock, SHA-256 external-change guard |

Plaintext SQLite, WAL, and journal files are never intentionally written to disk. For full format specifications, threat boundaries, and vulnerability reporting, see [SECURITY.md](SECURITY.md) and [security design](development-plans/SECURITY.md).

## Account Lifecycle & Daily Use

![Serein Vault signup](development-plans/assets/serein-signup.png)

- **Signup & Login:** Usernames are 3–32 ASCII letters, numbers, `.`, `-`, or `_` (normalized to lowercase); passwords are 12–1024 exact UTF-8 characters. One owner per `.svdb` file.
- **Default Vault Path:** `%LOCALAPPDATA%\SereinVault\vault.svdb` (Windows), `~/Library/Application Support/SereinVault/vault.svdb` (macOS), or `$XDG_DATA_HOME/SereinVault/vault.svdb` (Linux).
- **Recovery Keys:** Signup generates a 256-bit `SRK-` recovery key shown once for offline storage. Resetting a forgotten password requires username + recovery key and rotates the recovery key while preserving RSA identity, item keys, and history.
- **Messages:** Encrypt text into `SEREIN1:` tokens with optional 80-character encrypted labels and instant case-insensitive history search.
- **Files:** Stream inputs to separate `.svault` / `.recovered` outputs without modifying originals or overwriting existing files. Decrypted files publish only after full GCM authentication.
- **Backups & Health:** Create verified encrypted `.svdb` backups and run read-only `PRAGMA quick_check` + RSA identity validation from **Account & backups**. Older `.svdb` v1 vaults and user-supplied EncryptZone JSON key files can be imported explicitly ([migration guide](development-plans/MIGRATION.md)).

![Serein Vault files](development-plans/assets/serein-files.png)

### Keyboard Shortcuts & Accessibility

| Shortcut | Action |
| --- | --- |
| `Tab` / `Shift+Tab` | Move focus across controls and message areas |
| `Ctrl+1`–`4` | Switch workspace tabs |
| `Ctrl+Enter` / `Ctrl+Shift+Enter` | Encrypt / decrypt message input |
| `Ctrl+Shift+L` | Sign out and clear clipboard/secrets |
| `Ctrl+A` / `Ctrl+Tab` | Select all / insert literal tab in message input |
| `F1` | Open keyboard shortcut help |

Palette contrast targets 4.5:1 for text and 3:1 for focus/field boundaries; app-copied clipboard values auto-clear after 45 seconds or on sign-out.

## Windows Installers

Build reproducible **x64 Windows EXE** (Inno Setup) and **MSIX preview** packages locally with Windows SDK `MakeAppx`:

```powershell
uv --cache-dir .uv-cache sync --locked --group packaging
uv --cache-dir .uv-cache run --locked --group packaging python packaging/build_windows.py
```

Outputs, `SHA256SUMS.txt`, `provenance.json`, `Analysis-00.toc`, and `--smoke-test` evidence are written to `packaged-releases/`. Both packages are currently unsigned; see [PACKAGING.md](development-plans/PACKAGING.md) for signing boundaries and installer verification.

[Validation CI](https://github.com/asteroidcrib729/serein-vault/actions/workflows/ci.yml) · [EXE build/draft](https://github.com/asteroidcrib729/serein-vault/actions/workflows/windows-exe.yml) · [MSIX build/draft](https://github.com/asteroidcrib729/serein-vault/actions/workflows/windows-msix.yml)

## Project Structure

```text
src/serein_vault/
  accounts.py     Username normalization and password/recovery key wrappers
  storage.py      Encrypted in-memory SQLite, resets, v1 upgrades, backups
  crypto.py       SEREIN1 messages and streaming SVFILE encryption
  filesystem.py   Atomic publication (os.replace / os.link) and sidecar locks
  service.py      Owner-authorized application service layer
  legacy.py       Explicit EncryptZone JSON key import and Fernet recovery
  gui.py          Tkinter/ttk presentation and single-worker polling loop
  desktop.py      Windows PerMonitorV2 DPI, dark titlebar, Tk 9 TouchpadScroll
  operations.py   Cooperative cancellation and progress reporting
  smoke.py        Synthetic runtime and installer verification probe
tests/            117 regression, cryptography, GUI, layout, and draft checks
packaging/        PyInstaller, Inno Setup, MSIX, checksum, and draft tooling
development-plans/ Architecture, security, migration, packaging, and validation docs
```

## Validation & Security CI

```powershell
uv run --locked ruff check .
uv run --locked ruff format --check .
uv run --locked pytest
uv run --locked pip-audit
uv build --no-sources
```

Automated workflows verify Windows/Linux test runs (117 tests, 0 skips), Ruff lint/format, `pip-audit`, CodeQL & static code scanning, dependency security review, secret scanning, and Windows EXE/MSIX packaging. Detailed evidence and remaining acceptance checks are tracked in [VALIDATION.md](development-plans/VALIDATION.md) and [development-plan-02.md](development-plans/development-plan-02.md).

## License & Attribution

Released under the [MIT License](LICENSE), copyright **2024–2026 Faraz Hussain and contributors**.

*Historical provenance: Serein Vault evolved from the June 2024 EncryptZone coursework prototype by Tameem Zahid, Faraz Hussain, and Muhammad Abbas; see [AUTHORS.md](AUTHORS.md) for full acknowledgments.*
