# Changelog

All notable changes to Serein Vault are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- Security policy ([SECURITY.md](SECURITY.md)), [CONTRIBUTING.md](CONTRIBUTING.md), [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md), `.gitattributes`, `.editorconfig`, `py.typed`, and GitHub issue/PR templates + `CODEOWNERS`.
- Dedicated GitHub Actions workflows for CodeQL, static code scanning (Ruff `S` + SARIF), dependency security (`pip-audit` + CycloneDX SBOM), secret scanning (Gitleaks), and PR/repository security review.

### Changed

- Consolidated documentation under `docs/` (including `docs/AUTHORS.md`) and build/cache outputs under `.venv/`.
- Upgraded `cryptography` to `51.0.1`, `ruff` to `0.17.8`, `pytest` to `9.2.0`, `hatchling` to `1.33.0`, and `astral-sh/setup-uv` to `v10.4.2` (`uv 0.14.0`).
- Streamlined [README.md](README.md) with CI/security/test badges and applied-cryptography positioning.

### Removed

- Removed deprecated `legacy/` archive binaries and coursework report from the active tree while preserving explicit runtime migration in `serein_vault.legacy`.

## [1.2.0] - 2026-10-27

### Added

- Dark navy/teal Tkinter/ttk interface, Windows PerMonitorV2 DPI awareness, dark titlebar, and Tk 9 `TouchpadScroll` form scrolling.
- Encrypted 80-character message labels, case-folded history filtering, streaming file byte progress, and cooperative cancellation.
- Read-only authenticated vault health check (`PRAGMA quick_check` + RSA-3072 identity verification).
- Reproducible PyInstaller + Inno Setup (`.exe`) and MakeAppx (`.msix`) packaging, checksum/MSIX block verification, synthetic `--smoke-test` probes, and GitHub Actions build → draft workflows.

### Fixed

- Resolved Tk interpreter icon ownership on Windows (`SereinVault.ico`), Linux scroll-test overflow metrics, and PowerShell module-path isolation in Inno Setup bootstrap.

## [1.1.0] - 2026-10-26

### Added

- Single-owner username/password accounts bound via Argon2id + AES-256-GCM to a random 32-byte database master key (`SVDB\x00\x02\r\n`).
- 256-bit `SRK-` recovery keys, password reset with recovery rotation, in-session recovery replacement, and explicit v1 password-only vault upgrades with pre-upgrade encrypted backups.
- MIT licensing and regression tests for account isolation, rollback, and GUI workflows.

## [1.0.0] - 2026-10-26

### Added

- Complete rebuild from the legacy EncryptZone prototype: encrypted in-memory SQLite storage, RSA-3072 OAEP key wrapping, `SEREIN1:` messages, streaming `SVFILE\x01\n` files, atomic hard-link publication, OS sidecar locking, and explicit legacy Fernet import.
