# HASIORNIK LABS — Stage 4.3.2

## Repository Classification and Lifecycle Design — Revision 02

| Field | Value |
|---|---|
| Status | STAGE 4.3.2 — CLOSED — APPROVED DESIGN BASELINE — REVISION 02 |
| Result | DESIGN REVISION 02 COMPLETE |
| Baseline inputs | Stage 4.3.0 `40fc1b93c064c3441ed57ab01f65998ab6f54e17`; Stage 4.3.1 `83e4f8dccf1c08e91679dd1ae80a2dbdd19eea1d` |
| Approved correction authority | REV-4.3.2-001–013 approved and verified |
| Approved design decisions | D-GOV-020–023 — APPROVED — OPTION A |
| Recommendation | GO — FORMALLY ACCEPTED |

## Executive summary

Revision 02 preserves the seven existing HL-STD-004 classes and separates
repository class from lifecycle state. It models `RETIRING → ARCHIVED` as a
coordinated, explicitly approved change from a primary class to `CLS-006
Archived original`, while initializing a separate archival copy directly as
`CLS-007 / ARCHIVED`.

Final corrections restore `ACTIVE → SUSPENDED`, remove the unsupported direct
`DEVELOPMENT → LIMITED-MAINTENANCE` exit, add evidence-supported retirement
cancellation paths to DEVELOPMENT, ACTIVE, LIMITED-MAINTENANCE and SUSPENDED,
and define direct initialization for an existing `CLS-006 / ARCHIVED`
repository. The final model contains 7 states, 22 transitions, 34 RTM rows and
13 individually verified analytical scenarios.

## Correction register

| Correction | Resolution | Affected artifacts | Verification evidence | Disposition |
|---|---|---|---|---|
| REV-4.3.2-001 | Coordinated archive transition changes primary class to CLS-006 and preserves prior class/history; CLS-007 copy is direct-init and never reactivated in place | classification, lifecycle, matrix, RTM | Class/state graph and scenarios S-06–S-09 | RESOLVED — VERIFIED |
| REV-4.3.2-002 | Added LIMITED↔SUSPENDED, cancellation of RETIRING, exact groups and aligned entry/exit rules | lifecycle, matrix | Graph validation and state-exit audit | RESOLVED — VERIFIED |
| REV-4.3.2-003 | Distinguished intent, existing repository onboarding and direct archival-copy initialization | classification, lifecycle, matrix, RTM | Initialization rules and scenarios S-06–S-07 | RESOLVED — VERIFIED |
| REV-4.3.2-004 | Owner is accountable with `approval_required=No` for ordinary transitions; governance approval is explicit for exceptional/terminal paths | lifecycle, matrix, decisions | Authority/evidence audit | RESOLVED — VERIFIED |
| REV-4.3.2-005 | Replaced circular criteria with observable rationale, obligations, disposition, provenance and integrity evidence | lifecycle, matrix, risks | Evidence-field and scenario audit | RESOLVED — VERIFIED |
| REV-4.3.2-006 | Rebuilt RTM using explicit CLS, LC-STATE, LC-TRANS and RULE identifiers | RTM, all models | Identifier reconciliation; 0 orphan elements | RESOLVED — VERIFIED |
| REV-4.3.2-007 | Integrated D-GOV-020–023 as approved options and synchronized risks | report, decisions, risks, models, matrix, RTM | Cross-artifact reference audit | RESOLVED — VERIFIED |
| REV-4.3.2-008 | Restored authorized QG names and substantive methods, evidence, results and limitations | lifecycle, report | Eight gate records and direct checks | RESOLVED — VERIFIED |
| REV-4.3.2-009 | Restored ACTIVE→SUSPENDED, removed unsupported DEVELOPMENT→LIMITED exit, and defined unlisted transitions as prohibited | lifecycle, matrix, report | State-exit reconciliation and graph validation | RESOLVED — VERIFIED |
| REV-4.3.2-010 | Replaced automatic retirement cancellation with four evidence-supported return paths requiring governance approval and preserved history | lifecycle, matrix, report | Authority audit and scenarios S-02–S-05 | RESOLVED — VERIFIED |
| REV-4.3.2-011 | Added direct CLS-006/ARCHIVED initialization with legacy evidence limitation handling | classification, lifecycle, RTM, report | Scenario S-06 and initialization rule audit | RESOLVED — VERIFIED |
| REV-4.3.2-012 | Added complete Revision 01→Revision 02 transition identifier mapping and distinguished retained/refined/new paths | lifecycle, report, matrix | 16 previous IDs reconciled; no obsolete active references | RESOLVED — VERIFIED |
| REV-4.3.2-013 | Replaced expected-only scenarios with individually recorded analytical results and corrected RTM scope/interface language | report, RTM, lifecycle | 13 scenario records and RTM reference audit | RESOLVED — VERIFIED |

## Model statistics

- Classes: 7 existing HL-STD-004 classes; 4 exact applicability groups.
- Lifecycle states: 7 (`PROPOSED`, `DEVELOPMENT`, `ACTIVE`, `LIMITED-MAINTENANCE`, `SUSPENDED`, `RETIRING`, `ARCHIVED`).
- Transitions: 22 total — 1 `ALLOWED`, 19 `CONDITIONALLY ALLOWED`, 2 `PROHIBITED`.
- Requirements RTM: 34 unique approved requirements, 34 rows, 0 missing and 0 duplicate IDs.
- Design elements: all RTM identifiers resolve to an explicit class, state, transition, rule or documented interface.

## Transition identifier history

All 16 Revision 01 identifiers are reconciled below. Current IDs retain the
same semantic purpose unless marked `REFINED`; new IDs are explicit.

| Previous ID | Previous source→target | Previous purpose | Current ID | Current source→target | Disposition | Rationale |
|---|---|---|---|---|---|---|
| LC-TRANS-001 | PROPOSED→DEVELOPMENT | Start development | LC-TRANS-001 | PROPOSED→DEVELOPMENT | RETAINED | Same initialization path |
| LC-TRANS-002 | DEVELOPMENT→ACTIVE | Activate | LC-TRANS-002 | DEVELOPMENT→ACTIVE | RETAINED | Same owner decision |
| LC-TRANS-003 | ACTIVE→LIMITED | Limit maintenance | LC-TRANS-003 | ACTIVE→LIMITED | RETAINED | Same maintenance limitation |
| LC-TRANS-004 | LIMITED→ACTIVE | Restore active | LC-TRANS-004 | LIMITED→ACTIVE | RETAINED | Same resumption path |
| LC-TRANS-005 | DEVELOPMENT→SUSPENDED | Suspend development | LC-TRANS-007 | DEVELOPMENT→SUSPENDED | REFINED | Renumbered around added maintenance cycle |
| LC-TRANS-006 | ACTIVE→SUSPENDED | Suspend active | LC-TRANS-019 | ACTIVE→SUSPENDED | RETAINED | Restored lost transition with new unique ID |
| LC-TRANS-007 | SUSPENDED→DEVELOPMENT | Resume development | LC-TRANS-008 | SUSPENDED→DEVELOPMENT | RETAINED | Same resumption path |
| LC-TRANS-008 | SUSPENDED→ACTIVE | Resume active | LC-TRANS-009 | SUSPENDED→ACTIVE | RETAINED | Same resumption path |
| LC-TRANS-009 | PROPOSED→RETIRING | Retire unassigned intent | LC-TRANS-010 | PROPOSED→RETIRING | RETAINED | Same prohibition, renumbered |
| LC-TRANS-010 | DEVELOPMENT→RETIRING | Enter retirement | LC-TRANS-011 | DEVELOPMENT→RETIRING | RETAINED | Same retirement path |
| LC-TRANS-011 | ACTIVE→RETIRING | Enter retirement | LC-TRANS-012 | ACTIVE→RETIRING | RETAINED | Same retirement path |
| LC-TRANS-012 | LIMITED→RETIRING | Enter retirement | LC-TRANS-013 | LIMITED→RETIRING | RETAINED | Same retirement path |
| LC-TRANS-013 | SUSPENDED→RETIRING | Enter retirement | LC-TRANS-014 | SUSPENDED→RETIRING | RETAINED | Same retirement path |
| LC-TRANS-014 | RETIRING→ARCHIVED | Archive | LC-TRANS-015 | RETIRING→ARCHIVED | REFINED | Adds coordinated class change to CLS-006 |
| LC-TRANS-015 | ARCHIVED→DEVELOPMENT | Reactivate original | LC-TRANS-017 | ARCHIVED→DEVELOPMENT | REFINED | Adds exception, provenance and target-class evidence |
| LC-TRANS-016 | ARCHIVED→DEVELOPMENT | Reactivate archival copy | LC-TRANS-018 | ARCHIVED→DEVELOPMENT | RETAINED | Same prohibition, renumbered |

New transitions are LC-TRANS-005 (LIMITED→SUSPENDED), LC-TRANS-006
(SUSPENDED→LIMITED), LC-TRANS-016/020/021/022 (retirement cancellation paths),
and LC-TRANS-019 (restored ACTIVE→SUSPENDED). No active reference points to an
obsolete or undefined transition identifier.

## Analytical scenario validation

| ID | Initial class/state | Rule or transition | Conditions | Expected result | Actual analytical result | Evidence / disposition | Limitation |
|---|---|---|---|---|---|---|---|
| S-01 | CLS-001 / DEVELOPMENT | LC-TRANS-001, 002 | Inventory, owner, class and owner decision evidence | ACTIVE | Path valid; no extra approval | onboarding record; PASS | No implementation |
| S-02 | CLS-001 / RETIRING, prior DEVELOPMENT | LC-TRANS-020 | Governance approval, prior-state record, cancellation rationale and obligation review | DEVELOPMENT | Returns to DEVELOPMENT, not automatically ACTIVE | cancellation and prior-state evidence; PASS | Procedure deferred |
| S-03 | CLS-001 / RETIRING, prior ACTIVE | LC-TRANS-016 | Governance approval and ACTIVE entry evidence | ACTIVE | Returns to ACTIVE only when criteria are met | scope, obligations and approval evidence; PASS | History retained |
| S-04 | CLS-005 / RETIRING, prior LIMITED | LC-TRANS-021 | Governance approval and maintenance-boundary evidence | LIMITED-MAINTENANCE | Restores limited scope, not full support | limitation and consumer evidence; PASS | Retention detail deferred |
| S-05 | CLS-002 / RETIRING, prior SUSPENDED | LC-TRANS-022 | Governance approval and preservation evidence | SUSPENDED | Returns to SUSPENDED | preservation and review evidence; PASS | No automatic resumption |
| S-06 | CLS-006 / ARCHIVED | RULE-INIT-003 | Identity, inventory, owner, class, available history, provenance and integrity | Direct initial assignment | Valid without fictional historical replay; gaps recorded | archive inventory and limitation record; PASS | Legacy evidence may be incomplete |
| S-07 | CLS-007 / ARCHIVED | RULE-INIT-002 | Copy provenance, source reference and integrity | Direct initial assignment | Valid; no PROPOSED/DEVELOPMENT replay | provenance/integrity evidence; PASS | Copy remains archival |
| S-08 | CLS-006 / ARCHIVED | LC-TRANS-017 | Exception, governance approval, prior class and provenance | DEVELOPMENT | Valid exceptional reactivation | exception and target-class decision; PASS | No actual reactivation |
| S-09 | CLS-007 / ARCHIVED | LC-TRANS-018 | In-place reactivation attempted | PROHIBITED | Correctly rejected | prohibition row and class rule; PASS | New repository is separate |
| S-10 | CLS-001 / ACTIVE | LC-TRANS-019 | Owner rationale, preservation and review point | SUSPENDED | Valid reversible suspension | suspension evidence; PASS | No release while suspended |
| S-11 | CLS-001 / ACTIVE | LC-TRANS-003 | Reduced scope, obligations and review point | LIMITED-MAINTENANCE | Valid; no retirement evidence required | limitation record; PASS | Operational cadence deferred |
| S-12 | CLS-001 / DEVELOPMENT | Unlisted DEVELOPMENT→LIMITED | Direct jump attempted | Prohibited; use ACTIVE path | Correctly rejected; LC-TRANS-002 then 003 required | state-exit audit; PASS | No numerical target imposed |
| S-13 | Incompatible class/state | RULE-CLS-002/003 | Class change lacks explicit HL-STD-004 decision | Prohibited | Ordinary transition cannot reclassify | class history and decision rule; PASS | Exception procedure downstream |

All 13 scenarios have explicit actual analytical results. They are analytical
checks, not implementation tests or authorization to archive/reactivate.

## Quality Gates and limitations

QG-GOV-LC-01–08 are recorded in `lifecycle_model.md`; all eight are `PASS`
after substantive re-verification. The design does not implement inventory,
roles, permissions, resource matrices, branch controls, security controls,
retention periods, enforcement, HL-STD-003 or later Stage 4.3 work. Detailed
operations remain downstream. RISK-LC-001–005 remain OPEN / ACTIVE residual
risks, accepted as non-blocking together with evidence limitations.

## Formal acceptance

`STAGE 4.3.2 — CLOSED`
`APPROVED DESIGN BASELINE — REVISION 02`
`Recommendation: GO — FORMALLY ACCEPTED`

Formal acceptance date: 2026-12-22. Acceptance provenance: explicit user
authorization for REV-4.3.2-009–013, D-GOV-001–023 and closure after successful
final verification. This does not imply implementation, operational compliance
or enforcement.
