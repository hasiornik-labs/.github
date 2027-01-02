# Decision Register

Approval authority for all entries below: HASIORNIK LABS Organization Owner. Approval dates are not stated in the supplied task and are intentionally not invented.

| ID | Decision statement | Status | Rationale | Scope and implications | Related risks/requirements |
|---|---|---|---|---|---|
| D-AI-001 | Use a modular agent architecture | APPROVED | Owner decision | Supports separable roles, profiles and adapters | R-AI-003, R-AI-005 |
| D-AI-002 | Define twelve specialized agent roles | APPROVED | Owner decision | Role catalog remains future AI.1/AI.3 work | R-AI-006 |
| D-AI-003 | Share role definitions and use platform adapters | APPROVED | Owner decision | Canonical definitions must not be duplicated into conflicting adapters | R-AI-003, R-AI-005 |
| D-AI-004 | Use profile-based distribution | APPROVED | Owner decision | Consumers receive selective, applicable profiles | R-AI-006 |
| D-AI-005 | Use English for instructions | APPROVED | Owner decision | Canonical package language is English | Existing repository guidance |
| D-AI-006 | Load context progressively | APPROVED | Owner decision | Detailed skills/references are loaded when relevant | R-AI-002 |
| D-AI-007 | Use one active specialist by default | APPROVED | Owner decision | Delegation is bounded and explicit | R-AI-008 |
| D-AI-008 | Use `devel` as base branch | APPROVED | Owner decision | AI.0 branch model remains unchanged | R-AI-010 |
| D-AI-009 | Use `feature/ai-agent-governance` as feature branch | APPROVED | Owner decision | Current branch is preserved | R-AI-010 |
| D-AI-010 | Use VS Code as primary client and CLI as optional | APPROVED | Owner decision | Capability analysis separates client surfaces | R-AI-003 |
| D-AI-011 | Preserve AGENTS.md v0.1.0 DRAFT as input artifact | APPROVED | Owner decision | Draft must not replace tracked repository guidance | R-AI-011 |
| DEC-AI-0-001 | Preserve the verified historical AGENTS.md draft as an external analytical artifact only | APPROVED - CLARIFIED | Owner clarification reconciled in AI.0-R02 Phase B | The 3800-byte, byte-identified draft remains outside the repository, read-only and non-normative; do not import, copy or overwrite root AGENTS.md | R-AI-011 |
| DEC-AI-0-002 | Adopt ECO/STANDARD/EXPERT budgets and the STANDARD 2000-token allocation as design targets | APPROVED | Owner decision in AI.0-R01 | Targets cover framework-controlled instructions, not provider limits or measured usage | R-AI-002, REQ-AI-BUDGET |
| DEC-AI-0-003 | Preserve separation of project stages AI.0 through AI.10 | APPROVED | Owner decision in AI.0-R01 | Deferred verification remains assigned to later stages; no later stage starts here | R-AI-009 |
| DEC-AI-0-004 | Permit read-only platform verification without settings changes or billable probes | APPROVED | Owner decision in AI.0-R01 | Account/platform evidence may be inspected only within read-only, non-billable scope | R-AI-004, R-AI-007 |
| DEC-AI-0-005 | Require standard-library unittest with successful Windows regression verification before QG-AI-00 acceptance | APPROVED | Organization Owner decision supplied for AI.0-R03; owner-supplied Windows workstation evidence records 10/10 tests passed | Successful regression evidence is a prerequisite for QG-AI-00 acceptance; no dependency installation or code modification is required | AUD-AI-007 |
| DEC-AI-0-006 | Perform protected-baseline recovery authorized in Phase A | APPROVED - EXECUTED | Owner authorization recorded in Phase A evidence | External backup and restoration were completed; no further restoration is authorized or required in Phase B | AUD-AI-001, AUD-AI-007 |
