# Stage 4.3.3 — Proposed Decision Register

**Status:** STAGE 4.3.3 — CLOSED — APPROVED DESIGN BASELINE — REVISION 02

All four decisions were approved by the user for integration in Revision 02.
Approval of the design decisions does not mean implementation, legal compliance,
platform verification or enforcement.

| ID | Context / question | Options | Recommended option | Rationale | Requirements / resources | Downstream effect | Status |
|---|---|---|---|---|---|---|---|
| D-GOV-024 | Should a legal/distribution interface be mandatory for every repository or conditional? | A universal legal file; B conditional outcome with local/central reference; C no governance interface | B — conditional outcome | Public visibility does not prove reuse authorization; avoids selecting a license without approval | REQ-GOV-0009;0011;0021 / RES-GOV-0009;APPL-RES-005 | Stage 4.3.7/4.3.8 and legal policy interface | APPROVED — OPTION B |
| D-GOV-025 | How must a security reporting route be represented when SECURITY.md is absent? | A mandatory local SECURITY.md; B outcome satisfied by local or central reference; C owner-only record | B — local or central route with responsible role | Preserves REQ-GOV-0015 without mandating a file or unverified platform behavior | REQ-GOV-0015 / RES-GOV-0006;APPL-RES-001 | Stage 4.3.5 defines operational route | APPROVED — OPTION B |
| D-GOV-026 | What evidence is sufficient for a technical resource predicate? | A technology-specific file list; B observable outcome and documented limitation; C universal build/test requirement | B — outcome and limitation | Proportional and platform-neutral; avoids universal layouts | REQ-GOV-0010;0019 / RES-GOV-0013;APPL-RES-004 | Stage 4.3.5/4.3.7 verification detail | APPROVED — OPTION B |
| D-GOV-027 | What evidence permits central resource inheritance? | A implicit `.github` inheritance; B explicit reference plus provenance/version and owner; C no central satisfaction | B — explicit reference and provenance | Current local evidence cannot independently verify platform inheritance | REQ-GOV-0021;0022;0025 / RES-GOV-0014;APPL-RES-011;APPL-RES-015 | Stage 4.3.8 and documentation standards | APPROVED — OPTION B |

Approved D-GOV-001–023 remain unchanged, including D-GOV-016 Option C,
D-GOV-017 Option B, D-GOV-018 Option C, D-GOV-019 Option B and D-GOV-020–023
Option A. No real repository exception or resource implementation is approved.
