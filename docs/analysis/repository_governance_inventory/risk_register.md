# Stage 4.3.0 — Risk Register

Priority basis used here: **P0** would threaten the current stage or protected
baseline; **P1** is a significant governance or security risk; **P2** is a
standard process risk; **P3** is an improvement or low-impact ambiguity. No
quantitative likelihood is inferred where local evidence cannot support it.

| Risk ID | Description | Cause | Source/evidence | Related gaps | Decisions | Impact | Likelihood | Priority / rationale | Mitigation or proposed treatment | Responsible future stage | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| RISK-GOV-001 | Governance rules may be interpreted inconsistently | No umbrella policy | SRC-GOV-002, SRC-GOV-006, SRC-GOV-007 | GAP-GOV-001, GAP-GOV-009, GAP-GOV-018 | D-GOV-006, D-GOV-011 | High | High | P1 — cross-cutting and likely without policy | Define HL-STD-003 boundary and interfaces | 4.3.1, 4.3.9 | ACTIVE |
| RISK-GOV-002 | Branch policy may not be enforced | Platform controls unavailable locally | SRC-GOV-002, SRC-GOV-008, SRC-GOV-011 | GAP-GOV-008, GAP-GOV-017 | D-GOV-011 | High | UNKNOWN | P1 — high impact, likelihood unsupported | Obtain authorized evidence; design controls before implementation | 4.3.5, 4.3.7 | ACTIVE |
| RISK-GOV-003 | Repository accountability may be unclear | No owner register or CODEOWNERS evidence | SRC-GOV-009, SRC-GOV-011 | GAP-GOV-002, GAP-GOV-005 | D-GOV-007, D-GOV-009 | High | High | P1 — ownership precedes review and maintenance | Define owner/reviewer responsibility model | 4.3.1, 4.3.5 | ACTIVE |
| RISK-GOV-004 | Sensitive content may be exposed or mishandled | Visibility and security criteria absent | SRC-GOV-009, SRC-GOV-011 | GAP-GOV-004, GAP-GOV-011, GAP-GOV-012 | D-GOV-008, D-GOV-009 | High | UNKNOWN | P1 — high impact; no reliable likelihood evidence | Define visibility and security reporting controls without assuming plan features | 4.3.5 | ACTIVE |
| RISK-GOV-005 | Projects may remain unmaintained | No lifecycle, maintenance or dependency policy | SRC-GOV-009, SRC-GOV-007 | GAP-GOV-013, GAP-GOV-014 | D-GOV-007 | Medium | High | P1 — recurring operational exposure | Define lifecycle states and maintenance/retirement interfaces | 4.3.2, 4.3.6 | ACTIVE |
| RISK-GOV-006 | Required resources may vary unpredictably | No type-sensitive matrix | SRC-GOV-009, SRC-GOV-001 | GAP-GOV-003, GAP-GOV-006 | D-GOV-007, D-GOV-010 | Medium | High | P1 — affects every governed repository | Define core and conditional resource categories | 4.3.3 | ACTIVE |
| RISK-GOV-007 | Automation may be selected before policy is stable | Enforcement design and policy are not yet separated in artifacts | SRC-GOV-001, SRC-GOV-009, SRC-GOV-011 | GAP-GOV-010, GAP-GOV-016, GAP-GOV-017 | D-GOV-005, D-GOV-011 | Medium | Medium | P2 — avoidable sequencing risk | Design control tiers after requirements; do not implement here | 4.3.7 | ACTIVE |
| RISK-GOV-008 | HL-STD-003 may duplicate or conflict with other standards | Interfaces not previously formalized | SRC-GOV-006, SRC-GOV-007 | GAP-GOV-001, GAP-GOV-019, GAP-GOV-021 | D-GOV-004, D-GOV-006 | Medium | Medium | P2 — boundary risk with manageable design response | Use responsibility matrix and explicit proposed interfaces | 4.3.8, 4.3.9 | ACTIVE |
| RISK-GOV-009 | Stage closure may be asserted without reproducible evidence | D-ORG-006 record unavailable locally | SRC-GOV-001, SRC-GOV-003, SRC-GOV-012 | GAP-GOV-020 | D-GOV-012 | Medium | Medium | P2 — affects auditability, not declared status | Preserve CLOSED declaration and PARTIALLY VERIFIED local evidence | 4.3.8 | ACTIVE — EVIDENCE LIMITATION |
| RISK-GOV-010 | Local refs may be mistaken for live server state | Remote-tracking refs can be stale | SRC-GOV-008, SRC-GOV-011 | GAP-GOV-008, GAP-GOV-012, GAP-GOV-017 | D-GOV-008, D-GOV-011 | Medium | Medium | P2 — interpretation risk | Label refs as local and do not claim server verification | 4.3.0, 4.3.7 | ACTIVE |
| RISK-GOV-011 | Legacy migration may break consumers | Migration planning exists, governance process does not | SRC-GOV-007 | GAP-GOV-015 | D-GOV-006 | High | Medium | P1 — compatibility failure can affect consumers | Define impact, compatibility, communication and rollback gates | 4.3.4, 4.3.6 | ACTIVE |
| RISK-GOV-012 | Fixed artifact links may conflict with timestamp convention | HL-STD-004 has a report naming SHOULD | SRC-GOV-007, SRC-GOV-001 | GAP-GOV-022 | D-GOV-013 | Low | Low | P3 — stable-schema ambiguity, condition verified | Retain fixed stage schema and document rationale | 4.3.8 | ACTIVE — SCHEMA CONDITION |

No P0 risk was identified. Risks remain active; accepting a future treatment
does not close a risk. No individual owner is assigned because no formal owner
was established in the available evidence.
