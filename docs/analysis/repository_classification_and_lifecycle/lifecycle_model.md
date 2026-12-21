# Repository Lifecycle Model — Revision 02

**Status:** STAGE 4.3.2 — CLOSED — APPROVED DESIGN BASELINE — REVISION 02

## State definitions

| State ID | Name | Definition and purpose | Entry criteria | Exit criteria | Applicable class IDs | Restrictions | Terminal / reversible |
|---|---|---|---|---|---|---|---|
| LC-STATE-001 | PROPOSED | Intent to create or govern a repository; not yet an existing governed repository | Intent record only | Owner, inventory, class and scope evidence permit direct initial assignment | CLS-001–CLS-005 only | No release, production or ordinary change claim | Reversible or withdrawn |
| LC-STATE-002 | DEVELOPMENT | Active creation or substantial change | Existing repository has inventory, owner and class; development intent recorded | Owner evidence supports ACTIVE, SUSPENDED or RETIRING; LIMITED-MAINTENANCE is reached through ACTIVE | CLS-001–CLS-005 | No released-product claim without applicable evidence | Reversible |
| LC-STATE-003 | ACTIVE | Supported operational or reusable repository | Owner accepts operational scope and review evidence is current | Owner records limited maintenance, suspension or retirement decision | CLS-001–CLS-005 | Normal review and branch constraints apply | Reversible |
| LC-STATE-004 | LIMITED-MAINTENANCE | Supported only for a defined maintenance, compatibility or consumer scope | Owner records scope, reason, unresolved obligations and review point | Scope restored, suspended, or retirement decision made | CLS-001–CLS-005 | No unreviewed scope expansion; applicable consumer duties remain | Reversible |
| LC-STATE-005 | SUSPENDED | Temporarily inactive while retaining owner and evidence | Owner records reason, review point and preservation actions | Owner resumes DEVELOPMENT/ACTIVE/LIMITED or authorizes retirement | CLS-001–CLS-005 | No release, destructive cleanup or unreviewed change | Reversible |
| LC-STATE-006 | RETIRING | Approved pre-archive decision stage; final archive has not occurred | Governance authority approves retirement criteria and disposition plan | Archive completed, or owner/governance authority cancels before finalization | CLS-001–CLS-005 | Feature expansion stops; obligations are tracked | Reversible before LC-STATE-007 |
| LC-STATE-007 | ARCHIVED | Inactive retained repository or archival copy with preserved provenance | Existing primary repository: retirement evidence plus coordinated class decision to CLS-006; copy: direct CLS-007 initialization | No ordinary exit; exceptional reactivation only for CLS-006 | CLS-006, CLS-007 | Ordinary changes prohibited; copy cannot reactivate in place | Terminal by default; CLS-006 exception reversible |

## Initialization and classification coordination

`RULE-INIT-001` assigns an existing repository directly to the evidence-supported
state after inventory, owner and class evidence are recorded. It does not
require historical replay. `RULE-INIT-002` assigns a separate archival copy
directly to `CLS-007 / LC-STATE-007`. `RULE-INIT-003` assigns an existing
archived original directly to `CLS-006 / LC-STATE-007` with available identity,
inventory, owner, historical evidence, provenance and integrity evidence; it
records gaps rather than fabricating history. `RULE-ARCHIVE-001` requires a retiring
`G-PRIMARY` repository to preserve its prior class in history and execute an
explicit classification decision to `CLS-006` as part of the coordinated archive
disposition. `RULE-ARCHIVE-002` permits exceptional reactivation only from
`CLS-006 / LC-STATE-007`; the target primary class is explicitly decided from
the retained prior-class record. `CLS-007` remains archived.

## Authority and evidence

Under approved D-GOV-020, the repository owner is accountable for ordinary
decisions and provides the documented decision evidence. `approval_required=No`
means no additional governance approval; it does not remove owner
accountability. Retirement, archive and exceptional reactivation require
governance authority approval in addition to the owner’s evidence. Optional
technical review is advisory and never replaces either role.

D-GOV-021 applies proportional evidence: ordinary transition record; maintenance
limitation record; suspension/resumption record; retirement record; archive
record; or exceptional reactivation record. No arbitrary retention period is
introduced. REQ-GOV-0019 owns the later evidence-retention interface.

## Design rule registry

| Rule ID | Definition |
|---|---|
| RULE-BOUNDARY-001 | Governance covers in-scope repositories and shared repository resources. |
| RULE-BOUNDARY-002 | HL-STD-004 and later stages retain their own detailed ownership; this design states interfaces only. |
| RULE-BOUNDARY-003 | Visibility is a conditional input to later governance controls. |
| RULE-BOUNDARY-004 | Core repository resources are deferred to Stage 4.3.3. |
| RULE-BOUNDARY-005 | Conditional repository resources are deferred to Stage 4.3.3. |
| RULE-BOUNDARY-006 | D-GOV-019 Option B constrains branch applicability without implementing branch controls. |
| RULE-BOUNDARY-007 | Security reporting responsibility is deferred to Stage 4.3.5. |
| RULE-BOUNDARY-008 | Secret handling responsibility is deferred to Stage 4.3.5 and 4.3.7. |
| RULE-BOUNDARY-009 | Compliance control tiers are deferred to Stage 4.3.7. |
| RULE-BOUNDARY-010 | Protected resources retain their existing ownership and evidence limitations. |
| RULE-BOUNDARY-011 | Roles and evidence in this model are platform-neutral. |
| RULE-BOUNDARY-012 | Documentation and metadata detail remains with Stage 4.5 and 4.6. |
| RULE-BOUNDARY-013 | Authentication controls are deferred to Stage 4.3.5 and 4.3.7. |
| RULE-INIT-003 | An existing archived original is directly assigned to CLS-006/ARCHIVED from available evidence; missing legacy evidence is recorded, not invented. |
| RULE-AUTH-001 | The repository owner is accountable for ownership and ordinary maintenance decisions. |
| RULE-AUTH-002 | Governance authority approval is additional to owner evidence for retirement, archive and exceptional reactivation. |
| RULE-EVIDENCE-001 | Every applicable transition identifies a decision record, evidence type and evidence-owner interface. |
| RULE-EVIDENCE-002 | Maintenance limitation and suspension/resumption use proportional evidence, not retirement-only evidence. |
| RULE-EVIDENCE-003 | Archive/reactivation evidence includes disposition, provenance and integrity where applicable. |
| RULE-CLASS-002 | Release, compatibility and versioning interfaces are conditional and preserve their approved SHOULD strength. |

## Quality Gates — Revision 02

| Gate | Verification method and criteria | Evidence examined | Result | Limitation |
|---|---|---|---|---|
| QG-GOV-LC-01 Requirements Coverage | Compare 34 approved IDs to design RTM; each has element, disposition and criterion | Stage 4.3.1 register; design RTM | PASS | Coverage is not satisfaction or implementation |
| QG-GOV-LC-02 Classification Alignment | Compare class names and archive rules to HL-STD-004 §11; inspect exact groups | HL-STD-004 v1.0.0; classification model | PASS | No external platform state verified |
| QG-GOV-LC-03 Lifecycle State Consistency | Check every state entry/exit, applicability and terminal rule against matrix | lifecycle model; matrix | PASS | Analytical model only |
| QG-GOV-LC-04 Transition Model Consistency | Validate graph references, types, authority, evidence, reversibility and prohibited paths | matrix; 15 scenarios | PASS | No operational procedure tested |
| QG-GOV-LC-05 Responsibility and Evidence | Inspect owner/approval distinction and proportional evidence by transition type | D-GOV-020/021; matrix | PASS | Detailed roles and retention deferred |
| QG-GOV-LC-06 Requirements-to-Design Traceability | Reconcile every RTM design element with an explicit rule, class, state, transition or interface | RTM; all seven artifacts | PASS | No Stage 4.3.1 RTM modification |
| QG-GOV-LC-07 Scope and Interface Alignment | Inspect protected baselines, downstream allocations and closed-stage boundaries | protected-path diff; report; RTM | PASS | Stage 4.3.3–4.3.10 not started |
| QG-GOV-LC-08 Design-Only Compliance | Directly inspect files, encoding, whitespace, conflicts, staging and implementation scope before commit | seven files; direct checks; staged diff | PASS | No implementation or enforcement occurred |
