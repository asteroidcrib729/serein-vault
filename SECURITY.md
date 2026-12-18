# Security Policy

## Supported Versions

Security fixes and dependency updates are applied to the latest release line on `main`:

| Version | Supported |
| --- | --- |
| `1.2.x` | Yes |
| `< 1.2.0` (including v1 password-only vaults & legacy prototype data) | Upgrade via in-app migration |

## Reporting a Vulnerability

Please **do not** open a public GitHub issue for suspected security vulnerabilities, cryptographic weaknesses, or privilege/file-handling bugs.

Instead, report vulnerabilities privately through one of the following channels:

1. **GitHub Private Vulnerability Reporting (Preferred):** Use the **Report a vulnerability** button on the repository's **Security** tab (`https://github.com/asteroidcrib729/serein-vault/security/advisories/new`).
2. **Direct Maintainer Contact:** Email **Faraz Hussain** at `farazhussain5000@gmail.com` with `[Serein Vault Security]` in the subject line.

### What to Include

- A clear description of the vulnerability and its potential impact.
- Step-by-step reproduction instructions, proof-of-concept inputs, or failing test case.
- Affected version or commit SHA, operating system, and Python/Tk environment.

### Response Expectations

- **Acknowledgment:** Within **72 hours** of report receipt.
- **Triage & Assessment:** Within **7 days**, including confirmation of scope and severity.
- **Remediation & Disclosure:** Coordinated fix on `main`, regression test coverage, and advisory publication once a patched release/commit is available.

## Threat Model & Scope Boundaries

For full cryptographic and format specifications, see [development-plans/SECURITY.md](development-plans/SECURITY.md).

- **In Scope:** Credential derivation/wrapping (`Argon2id` + `AES-256-GCM`), whole-image encrypted SQLite storage (`SVDB\x00\x02\r\n`), message/file hybrid envelopes (`SEREIN1:`, `SVFILE\x01\n`, `RSA-3072 OAEP`), atomic publication, rollback, path/input validation, session authorization, and build/release integrity.
- **Out of Scope / Known Environment Limits:** Compromised host OS or privileged administrators, malware with process-memory access, OS swap/hibernation files, screen capture, third-party clipboard history managers, and unsigned preview installer prompts (signing requires a trusted certificate outside the repository).

## Automated Security Controls

This repository enforces:
- **GitHub Advanced Security:** Dependabot alerts, Dependabot security updates, Secret Scanning with Push Protection, and Private Vulnerability Reporting.
- **CI Security Workflows:** CodeQL (`python`, `actions`), static code scanning (Ruff security rules + SARIF), `pip-audit` dependency auditing, PR dependency review, Gitleaks secret scanning, and workflow/release provenance checks.
