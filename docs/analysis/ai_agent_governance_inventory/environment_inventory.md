# Development Environment Inventory

Evidence collected on 2027-01-02, Europe/Warsaw. Historical inputs dated 2026-12-24 are labelled historical and were not treated as current proof.

| Capability | Current evidence | Classification | Limitation |
|---|---|---|---|
| Windows | Supplied historical input: Windows 11 | HISTORICAL / NOT REFRESHED | OS query was not necessary for AI.0 |
| Git | `git version 2.51.0.windows.1` | INSTALLED AND VERIFIED | Version only; remote server state not fetched |
| Python | `Python 3.10.11` | INSTALLED AND VERIFIED | Interpreter is sufficient for local validator |
| VS Code | `1.151.1` | INSTALLED AND VERIFIED | A benign Crashpad access message appeared; version returned |
| Git Bash | Supplied historical input | HISTORICAL / NOT REFRESHED | Not needed for current evidence |
| GitHub Copilot Pro | Supplied historical subscription input | CONFIGURATION/ENTITLEMENT NOT VERIFIED | No account settings or billing evidence inspected |
| Copilot executable | `...\VS Code\bin\copilot-shim\copilot.exe` | DETECTED | Shim presence is not functional or entitlement verification |
| OpenAI Codex | VS Code extension executable detected | DETECTED | Not a billable capability probe; sign-in/plan not verified |
| Codex CLI PATH command | `codex` resolves to extension executable in current shell | CURRENTLY PRESENT, NOT FUNCTIONALLY VERIFIED | Historical note said unavailable; discrepancy retained |
| OpenAI VS Code extension | Extension executable path present | DETECTED | Extension settings and sign-in not inspected |
| GitHub CLI | `gh` not found | NOT INSTALLED/NOT AVAILABLE IN PATH | No installation attempted |
| Node.js/npm | `node` and `npm` not found | NOT INSTALLED/NOT AVAILABLE IN PATH | No installation attempted |
| Repository AGENTS.md | Root file present and tracked; external draft separately verified at 3800 bytes with expected SHA-256 | INSTALLED/REPOSITORY INPUT | Historical draft remains external, read-only and non-normative; it is not a repository input |
| Global `~/.codex/AGENTS.md` | Exists but zero bytes | PRESENT, EMPTY | No private content copied |
| Global `~/.codex/config.toml` | Exists | DETECTED, NOT INSPECTED | Private configuration was not copied or exposed |

## Repository integration points

- Root `AGENTS.md` provides repository guidance.
- `src/documentation_validator/` provides the read-only validator.
- `config/documentation_validator/config.json` sets `enforcement_mode` to `DISABLED` and report timezone to Europe/Warsaw.
- `.github/workflows/documentation-validator.yml` runs validation in WARNING MODE with read-only permissions and continues on error.
- `docs/standards/` contains the canonical standards index and approved/planned status boundaries.
- `docs/analysis/` contains prior inventories, decision registers, risks and evidence workpapers.

## Evidence boundary

This inventory distinguishes installed, detected, configured and functionally verified. No platform login, usage probe, installation, shim invocation, organization-setting inspection, or private configuration export was performed.

## R03 historical reconciliation

The earlier R01/R02 statement that the historical draft was unavailable is retained as historical evidence only. AI.0-R02 subsequently verified the external draft's expected size and checksum before and after read-only inspection. The artifact remains external and its continued availability is a residual dependency recorded in R-AI-011; it was not copied into the repository.
