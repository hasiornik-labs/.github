# HASIORNIK LABS - Stage 4.3.1

## Source Register and Source-by-Source Analysis - Revision 03

| Field | Value |
|---|---|
| Status | CLOSED - APPROVED REQUIREMENTS BASELINE |
| Input baseline | Stage 4.3.0 CLOSED - APPROVED ANALYSIS BASELINE |
| Baseline commit | `40fc1b93c064c3441ed57ab01f65998ab6f54e17` |
| Source namespace | Existing SRC-GOV-001-012 retained; source units use `SRCU-GOV-*` |
| Normative status | Approved requirements baseline; not organizationally binding until HL-STD-003 is approved |

Revision 03 retains the Revision 02 source analysis and integrates the accepted
D-GOV-019 Option B as a decision constraint. No SRC-GOV identifier or source
unit identifier is changed.

## Analysis rules

Each source was read as a complete available artifact or as the accepted
context recorded by Stage 4.3.0. A source-level reference is not treated as
proof of every possible obligation. Concrete source units below identify the
relevant proposition, its force, affected requirements and disposition. Line
numbers are intentionally omitted where the source is a Markdown artifact
whose stable line numbering was not part of the accepted evidence.

Disposition values:

- `DERIVED`: a candidate requirement is derived from the source proposition;
- `CONSTRAINED`: the proposition limits the requirement boundary;
- `FORWARDED`: detail belongs to a later stage or owning standard;
- `LIMITED`: the source is accepted but evidence is not locally reproducible;
- `DISPOSITIONED`: considered and retained as context without a new obligation.

## Source register

| Source ID | Source | Type / status | Scope and role | Limitation | Revision 02 treatment |
|---|---|---|---|---|---|
| SRC-GOV-001 | Stage 4.3.0 accepted context and decisions | ACCEPTED DECISION | Governance direction and D-GOV-001-014 | User context, not standalone artifact | Decomposed into decision/source units; no prior decision reopened |
| SRC-GOV-002 | `README.md` | DOCUMENTED POLICY | Repository purpose, `main`/`devel`, PR integration | Does not prove server enforcement | Branch model retained only pending D-GOV-019 |
| SRC-GOV-003 | `profile/README.md` | PROTECTED RESOURCE | Public organization profile | Stage 4.2 acceptance artifact is external | Interface retained; no reopening |
| SRC-GOV-004 | Brand Identity Guidelines | PROTECTED BASELINE | Brand custody and traceability | Not a repository-governance standard | Resource interface only |
| SRC-GOV-005 | Brand asset catalog | PROTECTED RESOURCE | Asset inventory and approved release baseline | No production-process evidence | Resource interface only |
| SRC-GOV-006 | `docs/standards/README.md` | NORMATIVE INDEX | HL-STD-004 active; Stages 4.5-4.8 planned | Future scopes are not approved standards | Interfaces forwarded, not duplicated |
| SRC-GOV-007 | HL-STD-004 v1.0.0 | NORMATIVE BASELINE | Naming, classification, Topics, migration and checklist | Does not define HL-STD-003 policy | Boundary and non-duplication constraints |
| SRC-GOV-008 | Local Git references | AUDIT EVIDENCE | Commit, branch and merge evidence | Remote refs may be stale | Local evidence only |
| SRC-GOV-009 | Local inventory diagnostics | AUDIT EVIDENCE | Presence/absence of files and controls | Checked-out clone only | Gaps converted or dispositioned |
| SRC-GOV-010 | Local asset checks | AUDIT EVIDENCE | SVG/PNG/PDF structural sanity | Not visual/accessibility audit | No new governance obligation |
| SRC-GOV-011 | GitHub organization settings | NOT AVAILABLE | Potential roles, visibility, rulesets and Actions evidence | No server-state claim | Platform-neutral and evidence-conditional wording |
| SRC-GOV-012 | D-ORG-006 Stage 4.2 acceptance | DECLARED / LIMITED | Declared Stage 4.2 closure and profile status | User-confirmed; local record absent | Preserve CLOSED and PARTIALLY VERIFIED distinction |

## Source analysis units

| Unit ID | Parent source | Proposition / observation | Force | Requirements | Disposition | Evidence limitation |
|---|---|---|---|---|---|---|
| SRCU-GOV-001-01 | SRC-GOV-001 | HL-STD-003 is an umbrella repository-governance policy | ACCEPTED DECISION | REQ-GOV-0001, 0002 | DERIVED | User-accepted context |
| SRCU-GOV-001-02 | SRC-GOV-001 | Governance is type-sensitive with a mandatory core | ACCEPTED DECISION | REQ-GOV-0004, 0009, 0010 | DERIVED | Detailed matrix not approved |
| SRCU-GOV-001-03 | SRC-GOV-001 | Ownership, visibility, lifecycle, resources and compliance are governance subjects | ACCEPTED DECISION | REQ-GOV-0005-0011, 0015-0021 | DERIVED | User context |
| SRCU-GOV-002-01 | SRC-GOV-002 | `main` is the stable baseline and `devel` is work/integration in the documented model | DOCUMENTED POLICY | REQ-GOV-0012 | CONSTRAINED | Applicability to other repositories unresolved |
| SRCU-GOV-002-02 | SRC-GOV-002 | Changes use a documented PR/integration path | DOCUMENTED POLICY | REQ-GOV-0013 | DERIVED | Does not prove enforcement |
| SRCU-GOV-003-01 | SRC-GOV-003 | Organization profile is a public resource | PROTECTED RESOURCE | REQ-GOV-0021 | CONSTRAINED | Acceptance evidence external |
| SRCU-GOV-004-01 | SRC-GOV-004 | Brand assets require custody and traceability | PROTECTED BASELINE | REQ-GOV-0021 | DERIVED | Not governance standard text |
| SRCU-GOV-005-01 | SRC-GOV-005 | Approved assets have a catalog/release baseline | PROTECTED RESOURCE | REQ-GOV-0021 | DERIVED | Production process not evidenced |
| SRCU-GOV-006-01 | SRC-GOV-006 | HL-STD-004 is active and later standards are planned | NORMATIVE INDEX | REQ-GOV-0002, 0021, 0025 | CONSTRAINED | Future standards not standalone |
| SRCU-GOV-007-01 | SRC-GOV-007 | Existing naming and identifier rules belong to HL-STD-004 | NORMATIVE BASELINE | REQ-GOV-0002, 0022, 0033 | CONSTRAINED | HL-STD-004 unchanged |
| SRCU-GOV-007-02 | SRC-GOV-007 | Existing repository classes and Topics are inputs, not a new taxonomy | NORMATIVE BASELINE | REQ-GOV-0004, 0023 | CONSTRAINED | Class consequences future work |
| SRCU-GOV-007-03 | SRC-GOV-007 | Legacy name migration requires planning and compatibility treatment | NORMATIVE BASELINE | REQ-GOV-0029, 0032 | DERIVED | Operational procedure future |
| SRCU-GOV-007-04 | SRC-GOV-007 | Review checklist is evidence input, not a complete governance policy | NORMATIVE BASELINE | REQ-GOV-0019, 0020 | FORWARDED | Detailed control design future |
| SRCU-GOV-008-01 | SRC-GOV-008 | Baseline commit and local branch relationship are inspectable | AUDIT EVIDENCE | REQ-GOV-0012, 0013 | LIMITED | Local refs can be stale |
| SRCU-GOV-009-01 | SRC-GOV-009 | Inventory lacks a complete organization-wide owner/lifecycle/control register | AUDIT FINDING | REQ-GOV-0003, 0005, 0007, 0017 | DERIVED | Clone scope only |
| SRCU-GOV-009-02 | SRC-GOV-009 | Security, templates and enforcement evidence are locally absent | AUDIT FINDING | REQ-GOV-0015, 0016, 0020, 0024 | DERIVED / LIMITED | Absence is not server-state proof |
| SRCU-GOV-009-03 | SRC-GOV-009 | This repository has no runtime dependency set | AUDIT FINDING | REQ-GOV-0034 | CONSTRAINED | Organization-wide applicability remains conditional |
| SRCU-GOV-010-01 | SRC-GOV-010 | Local asset structure passes limited sanity checks | AUDIT EVIDENCE | REQ-GOV-0021 | DISPOSITIONED | Not a full audit |
| SRCU-GOV-011-01 | SRC-GOV-011 | Organization roles, visibility and enforcement settings are unavailable | EVIDENCE LIMITATION | REQ-GOV-0006, 0016, 0020, 0024 | LIMITED | No server-state claim |
| SRCU-GOV-012-01 | SRC-GOV-012 | Stage 4.2 is declared CLOSED - APPROVED | DECLARED STATUS | REQ-GOV-0021, 0032 | CONSTRAINED | Local record absent |
| SRCU-GOV-012-02 | SRC-GOV-012 | Local Stage 4.2 evidence is PARTIALLY VERIFIED | EVIDENCE LIMITATION | REQ-GOV-0021, 0032 | LIMITED | Do not reopen Stage 4.2 |

## Finding-family coverage

| Family | Coverage result |
|---|---|
| INV-GOV-001-014 | Each item receives an RTM row and is represented in scope, evidence or ownership analysis. |
| GAP-GOV-001-022 | Each gap receives one disposition and reverse reference; `COVERED` is used only for a substantive obligation. |
| D-GOV-001-014 | Preserved as accepted constraints; no baseline decision is changed. |
| RISK-GOV-001-012 | Preserved active and tested against requirements; no automatic closure. |
| DEP-GOV-001-013 | Preserved and typed in the RTM; future-stage allocation is not authorization. |
| REV-4.3.0-001-008 | Treated as historical quality evidence, not as requirements. |

## Interpretation rules

Normative words in HL-STD-004 govern HL-STD-004. Draft levels in this package
remain proposed. D-GOV-015 adopts the meanings available in HL-STD-004 as a
drafting convention; any undefined term remains a limitation rather than an
invented definition. GitHub settings are `NOT AVAILABLE`, not evidence of a
specific server configuration.
