# Stage 4.3.0 — Decision Register

This register preserves D-GOV-001–005 and records the user-approved outcomes
for D-GOV-006–013. Dates are not invented: where the supplied acceptance
context did not state a date, the field is recorded as NOT STATED.

## Decision status legend

- **APPROVED** — accepted in the supplied user context;
- **APPROVED CONDITIONALLY** — accepted, with a condition recorded below;
- **NOT A NEW APPROVAL** — historical input preserved without re-approval in
  this correction task.

## Existing input decisions

| ID | Status | Acceptance date | Acceptance source | Decision |
|---|---|---|---|---|
| D-GOV-001 | APPROVED | NOT STATED | User-supplied Stage 4.3.0 context | Extend Stage 4.3 to repository and organization resource governance |
| D-GOV-002 | APPROVED | NOT STATED | User-supplied Stage 4.3.0 context | Preserve the existing `.github` structure |
| D-GOV-003 | APPROVED | NOT STATED | User-supplied Stage 4.3.0 context | Audit and gap analysis before implementation |
| D-GOV-004 | APPROVED CONDITIONALLY | NOT STATED | User-supplied Stage 4.3.0 context | Use HL-STD-003 subject to identifier/register verification |
| D-GOV-005 | APPROVED | NOT STATED | User-supplied Stage 4.3.0 context | Separate policy definition from technical enforcement |

## Corrected and accepted decisions

| ID | Status | Accepted variant | Acceptance date | Acceptance source | Conditions / consequence | Related findings |
|---|---|---|---|---|---|---|
| D-GOV-006 | APPROVED — OPTION A | HL-STD-003 is the umbrella repository-governance standard; detailed rules remain in their owning standards | NOT STATED | User-confirmed review acceptance; SRC-GOV-001 | Must define interfaces and avoid duplication | REV-4.3.0-005; GAP-GOV-001, GAP-GOV-019 |
| D-GOV-007 | APPROVED — OPTION A | Type-sensitive governance with mandatory core and class-specific controls | NOT STATED | User-confirmed review acceptance; SRC-GOV-001 | Do not replace HL-STD-004 classification | REV-4.3.0-005; GAP-GOV-003, GAP-GOV-006 |
| D-GOV-008 | APPROVED — OPTION A | Visibility based on risk, purpose and decision of an authorized owner | NOT STATED | User-confirmed review acceptance; SRC-GOV-001 | Do not assume GitHub plan features | REV-4.3.0-004; GAP-GOV-004 |
| D-GOV-009 | APPROVED — OPTION A | Every repository has defined ownership; technical reviewers/CODEOWNERS used where justified | NOT STATED | User-confirmed review acceptance; SRC-GOV-001 | Mechanism is not mandatory everywhere | REV-4.3.0-005; GAP-GOV-005 |
| D-GOV-010 | APPROVED — OPTION A | Mandatory core and conditional resources by class and technology | NOT STATED | User-confirmed review acceptance; SRC-GOV-001 | Detailed matrix is future work, not created here | REV-4.3.0-002; GAP-GOV-006 |
| D-GOV-011 | APPROVED — OPTION A | Multi-level compliance: manual, checklist, automated PR verification, technical enforcement | NOT STATED | User-confirmed review acceptance; SRC-GOV-001 | Design occurs later; enforcement remains DISABLED | REV-4.3.0-004, 008; GAP-GOV-017 |
| D-GOV-012 | APPROVED — OPTION A WITH AMENDMENT | Stage 4.2 declared CLOSED — APPROVED; local evidence PARTIALLY VERIFIED | NOT STATED | User-confirmed review acceptance; SRC-GOV-001, SRC-GOV-012 | Do not reopen Stage 4.2; preserve evidence limitation | REV-4.3.0-003; GAP-GOV-020 |
| D-GOV-013 | APPROVED — OPTION A WITH CONDITION | Keep six fixed Stage 4.3.0 artifact names as a stage-specific schema | NOT STATED | User-confirmed review acceptance; SRC-GOV-001; HL-STD-004 §10 | Condition verified: timestamped report names are SHOULD, not MUST; do not modify HL-STD-004 | REV-4.3.0-006, 008; GAP-GOV-022 |
| D-GOV-014 | APPROVED — CONDITION VERIFIED | Semantic directory naming for Stage 4.3.0 analytical artifacts | NOT STATED | User-approved directory-adjustment instruction; SRC-GOV-001 | Scope limited to Stage 4.3.0 artifacts; target uses `snake_case`; consider principle in Stage 4.5, without making it organization-wide | REV-4.3.0-008 |

## D-GOV-006 — boundary detail

HL-STD-003 owns repository governance principles, organizational consequences
of classification, responsibility, visibility, lifecycle, resource ownership,
compliance levels and exception handling. It does not own detailed naming,
documentation authoring, terminology, metadata, publication or consistency
rules assigned to other standards/stages.

## D-GOV-012 — Stage 4.2 evidence detail

Declared stage status: **CLOSED — APPROVED**. Declared acceptance date:
**2026-12-19**. Referenced decision: **D-ORG-006**. Local evidence
verification: **PARTIALLY VERIFIED**. Source: user-confirmed historical
acceptance (SRC-GOV-012). The profile file is locally present, but no formal
acceptance artifact is reconstructed or created here.

## D-GOV-013 — condition verification

HL-STD-004 §10 states that generated report filenames **SHOULD** use the
timestamp pattern; it also gives precedence to existing accepted report
schemas. The six fixed Stage 4.3.0 names are therefore retained as a
stage-specific analytical schema. HL-STD-004 was not modified.

## D-GOV-014 — Semantic Directory Naming for Analytical Artifacts

Status before verification: **APPROVED CONDITIONALLY**. After local
verification: **APPROVED — CONDITION VERIFIED**. Acceptance date: NOT STATED
in the supplied user context. Acceptance source: user-approved directory
adjustment instruction, represented by SRC-GOV-001.

The six Stage 4.3.0 analytical artifacts are stored in a directory named for
their purpose, `repository_governance_inventory`, rather than the stage number.
The scope is limited to Stage 4.3.0 analytical artifacts. Identifiability is
retained by document metadata/headings, registers and Git history. The target
name follows HL-STD-004 §10 `snake_case` guidance and does not modify HL-STD-004.
Stage 4.5 should consider the broader principle; it is not approved as an
organization-wide rule by this decision.
