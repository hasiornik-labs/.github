# HASIORNIK LABS - Stage 4.3.1

## Governance Requirements and Scope Definition - Revision 03

| Field | Value |
|---|---|
| Stage | 4.3.1 - Governance Requirements and Scope Definition |
| Revision | 03 |
| Status | CLOSED - APPROVED REQUIREMENTS BASELINE |
| Input revision | Stage 4.3.1 Revision 02 |
| Protected baseline | Stage 4.3.0 CLOSED - APPROVED ANALYSIS BASELINE |
| Protected commit | `40fc1b93c064c3441ed57ab01f65998ab6f54e17` |
| Enforcement | DISABLED |

## 1. Executive summary

Targeted Revision 03 applies only the approved final corrections
REV-4.3.1-011 through REV-4.3.1-019. It integrates D-GOV-019 Option B,
normalizes direct traceability, corrects unjustified normative-level escalation,
aligns the remaining acceptance criteria and separates Stage 4.5 from Stage 4.6.

The requirements baseline is formally accepted with the implementation boundary
explicitly preserved. No final HL-STD-003, repository compliance test, GitHub
configuration or enforcement mechanism was created. Stage 4.3.2 was not
started.

## 2. Verified input state

- Repository root: `C:\Users\jakub\github\HASIORNIK_LABS_Organization`.
- Branch: `devel`.
- Local relation: `devel` is ahead 1 of local `origin/devel`.
- Protected commit `40fc1b9`: locally available, title verified, GPG status `G`.
- Staging area: empty.
- Seven working artifacts: untracked in the approved semantic directory.
- Stage 4.3.0 baseline: no changes.
- HL-STD-004 v1.0.0: unchanged.
- D-GOV-004: remains conditional.
- HL-STD-003: remains `PROPOSED`.
- Stage 4.2: remains declared `CLOSED - APPROVED`; local evidence remains
  `PARTIALLY VERIFIED`.

## 3. Revision history: Revision 01 -> Revision 02 -> Revision 03

Revision 01 -> Revision 02 performed the full requirements engineering pass:
25 input requirements were atomized into 34 active proposed requirements,
source units were recorded, gaps and risks were covered, and the RTM was
created. That history is retained in the earlier change-history section below.

Revision 02 -> Revision 03 is targeted and does not repeat valid atomization:

| Requirement | Previous Revision 02 statement / level | Revision 03 statement / level | Change type | Basis and reason | Review |
|---|---|---|---|---|---|
| REQ-GOV-0012 | Branch model applied only when D-GOV-019 was resolved / MUST | Follow the organization's default `main`/`devel` model unless an authorized documented exception applies / MUST | REFINED; DECISION INTEGRATED | D-GOV-019 Option B accepted; applies default without requiring identical structures | REV-4.3.1-008, 011 |
| REQ-GOV-0014 | Release owner / MUST | Release owner / SHOULD | NORMATIVE LEVEL CORRECTED | Restores input level; atomization is not an escalation basis | REV-4.3.1-012 |
| REQ-GOV-0019 | Evidence type and owner / MUST | Evidence type, owner and retention under applicable policy / MUST | REFINED | Preserves prior retention meaning without setting a period | REV-4.3.1-013 |
| REQ-GOV-0025 | Documentation and metadata interface with metadata TBD in Stage 4.5 / MAY | Stage 4.5 owns documentation structure/authoring; Stage 4.6 owns terminology/metadata/versioning / MAY | REFINED | Correct standards boundary | REV-4.3.1-014 |
| REQ-GOV-0027 | Evidence type, owner and Stage 4.2 limitation in criterion / MUST | Required evidence; Stage 4.2 limitation remains contextual / MUST | REFINED | Removes hidden owner and historical-evidence obligation from criterion | REV-4.3.1-013 |
| REQ-GOV-0028 | Release evidence / MUST | Release evidence / SHOULD | NORMATIVE LEVEL CORRECTED | Restores input level inherited from REQ-GOV-0014 | REV-4.3.1-012 |
| REQ-GOV-0029 | Compatibility interface / MUST | Compatibility interface / SHOULD | NORMATIVE LEVEL CORRECTED | Restores input level inherited from REQ-GOV-0014 | REV-4.3.1-012, 011 |
| REQ-GOV-0034 | Owner, update trigger and non-applicability evidence in criterion | Owner/evidence plus policy-defined trigger or documented non-applicability | REFINED | Explicitly addresses GAP-GOV-013 without inventing a universal dependency rule | REV-4.3.1-005, 013 |
| REQ-GOV-0009 | Core resources with owner/exception interface | Same, with explicit link to REQ-GOV-0011 | REFINED | Removes hidden exception dependency from criterion | REV-4.3.1-013 |
| REQ-GOV-0011 | Exception record with review condition | Same targeted obligation; review detail remains future policy design | REFINED | Makes review condition traceable without setting a schedule | REV-4.3.1-013 |

No identifier was renumbered, withdrawn or reused. The active proposed count
remains 34.

## 4. Revision 01 -> Revision 02 identifier history

The following history remains authoritative from Revision 02: REQ-GOV-0001,
0002, 0003, 0005, 0006, 0009, 0010, 0011, 0012, 0013, 0015, 0017, 0019,
0020, 0021, 0022, 0024 and 0025 were refined; REQ-GOV-0004 was retained;
REQ-GOV-0007, 0008, 0014, 0016, 0018 and 0023 were split; REQ-GOV-0034 was
new. New split identifiers are REQ-GOV-0026 through REQ-GOV-0033, with no
retired identifier reused. No requirements were merged, superseded, withdrawn
or deferred.

## 5. D-GOV-019 integration

| Field | Value |
|---|---|
| Decision | D-GOV-019 - Repository Branch Governance Applicability |
| Status | APPROVED - OPTION B |
| Acceptance date | 2026-12-21 |
| Acceptance source | User-provided Stage 4.3.1 Targeted Revision 03 instruction |
| Approved meaning | Default `main`/`devel` model with controlled exceptions |
| Responsible detail stage | Stage 4.3.4 |
| Related requirements | REQ-GOV-0011, REQ-GOV-0012, REQ-GOV-0013, REQ-GOV-0020, REQ-GOV-0024 |

The decision establishes `main` as the stable baseline and `devel` as the
default work/integration branch. A deviation requires documented reason,
defined scope and authorized acceptance. It does not approve any concrete
exception, require identical branch structures in every repository, define
feature/release/hotfix branch names, define merge or PR rules, or configure
protection.

## 6. Final acceptance-criteria corrections

- REQ-GOV-0009 now makes the owner/exception interface explicit and links
  exception handling to REQ-GOV-0011.
- REQ-GOV-0011 retains a review condition without inventing a review interval.
- REQ-GOV-0027 checks required transition evidence only; Stage 4.2 evidence
  limitation remains in source/context records.
- REQ-GOV-0034 retains the GAP-GOV-013 basis and makes the trigger or justified
  non-applicability a policy detail, not an ungrounded repository test.
- REQ-GOV-0019 retains evidence retention while leaving the detailed period
  and storage mechanism TBD.
- REQ-GOV-0025 assigns documentation structure/authoring to Stage 4.5 and
  terminology/metadata/detailed versioning to Stage 4.6.

## 7. Canonical traceability model and reconciliation

`requirements_register.csv` is the canonical source of direct requirement
links. The RTM contains the reverse representation of those same links. The
logical canonical tuple is:

`(requirement_id, element_type, element_id)`

RTM `link_scope` values distinguish `DIRECT`, `CONTEXTUAL`, and
`REQUIREMENT RECORD`. `DIRECT REQUIREMENT LINK` rows are generated from the
register's six reference columns. `SOURCE DISPOSITION WITHOUT REQUIREMENT`
rows explicitly record source, inventory, gap, decision, risk or dependency
elements that were considered but do not have a direct link. `SOURCE_UNIT`
rows preserve SRCU-GOV evidence and identify their parent SRC-GOV source; they
are derived source-unit context, not independent source identifiers.

| Element type | Canonical direct links A | RTM direct links B | A minus B | B minus A | Contextual/disposition rows |
|---|---:|---:|---:|---:|---:|
| SOURCE | 65 | 65 | 0 | 0 | 1 |
| INVENTORY | 55 | 55 | 0 | 0 | 3 |
| GAP | 61 | 61 | 0 | 0 | 1 |
| DECISION | 65 | 65 | 0 | 0 | 6 |
| RISK | 68 | 68 | 0 | 0 | 2 |
| DEPENDENCY | 55 | 55 | 0 | 0 | 2 |
| **Total** | **369** | **369** | **0** | **0** | **15** |

The direct-link reconciliation was computed from parsed CSV records after
Revision 03 edits. The RTM contains 155 rows: 34 requirement records, 85
direct reverse-link rows, 15 source/inventory/gap/decision/risk/dependency
disposition rows and 21 source-unit context rows. The specific
REQ-GOV-0029/GAP-GOV-010 relation is now present in both canonical sets.

## 8. Normative level reconciliation

| Current requirement | Previous level | Revision 03 level | Basis | Acceptance status |
|---|---|---|---|---|
| REQ-GOV-0014 | SHOULD | SHOULD | Input meaning retained | APPROVED |
| REQ-GOV-0028 | SHOULD (parent REQ-GOV-0014) | SHOULD | Split does not escalate obligation | APPROVED |
| REQ-GOV-0029 | SHOULD (parent REQ-GOV-0014) | SHOULD | Split does not escalate obligation | APPROVED |
| All other active requirements not listed above | Unchanged from Revision 02 | Unchanged | No targeted correction required | APPROVED |

Revision 03 counts: MUST 24, MUST NOT 3, SHOULD 6, SHOULD NOT 0, MAY 1.
There are no unjustified normative-level escalations or weakenings.

## 9. Coverage and dependency result

- Sources SRC-GOV-001-012: 12/12 considered; 21 SRCU-GOV units retained.
- Inventory INV-GOV-001-014: 14/14 considered.
- Gaps GAP-GOV-001-022: 22/22 considered with direct coverage or explicit
  contextual disposition.
- Decisions D-GOV-001-019: 19/19 considered; D-GOV-019 is approved Option B.
- Risks RISK-GOV-001-012 and RISK-REQ-001-008: 20/20 retained and reviewed.
- Dependencies DEP-GOV-001-013: 13/13 considered.
- `REQUIRES` graph: no self-reference, missing requirement or cycle.
- D-GOV-019 is a `CONSTRAINED_BY` accepted decision for REQ-GOV-0012; it is
  not an unresolved decision dependency.

## 10. Review Findings and Resolution Register

REV-4.3.1-001 through REV-4.3.1-010 remain in the Revision 02 history as
`RESOLVED - VERIFIED`. Targeted findings are recorded below.

| Review ID | Priority | Approved action | Affected artifacts | Performed correction | Verification evidence | Resolution |
|---|---|---|---|---|---|---|
| REV-4.3.1-011 | P1 | Establish canonical register and reverse RTM | requirements register; RTM; report | Rebuilt RTM direct rows from register and labelled contextual rows | A=369; B=369; A-B=0; B-A=0 | RESOLVED - VERIFIED |
| REV-4.3.1-012 | P1 | Reconcile normative levels | requirements register; report | Restored SHOULD to 0014, 0028 and 0029 | Parsed counts and targeted level table | RESOLVED - VERIFIED |
| REV-4.3.1-013 | P1 | Align remaining acceptance criteria | requirements register; RTM; report | Corrected 0009, 0011, 0019, 0027 and 0034 | Required fields and targeted semantic inspection | RESOLVED - VERIFIED |
| REV-4.3.1-014 | P2 | Correct Stage 4.5/4.6 boundary | requirements register; scope; RTM | Updated REQ-GOV-0025 and dependency interface | Cross-artifact boundary check | RESOLVED - VERIFIED |
| REV-4.3.1-015 | P1 | Reverify all quality gates | All seven artifacts | Executed CSV, reference, graph, encoding and scope checks | QG table below | RESOLVED - VERIFIED |
| REV-4.3.1-016 | P1 | Correct SOURCE_UNIT parent references | RTM | Changed all 21 parent references from SRCU-GOV-* to the verified SRC-GOV-* parent | 21/21 parent IDs exist in source register | RESOLVED - VERIFIED |
| REV-4.3.1-017 | P1 | Correct RTM record statistics | requirements_report.md | Separated 155 CSV records, 369 canonical pairs, 15 contextual records and 21 source units | Parsed RTM counts match report | RESOLVED - VERIFIED |
| REV-4.3.1-018 | P1 | Align final acceptance criteria | requirements_register.csv | Corrected SHOULD handling and targeted criteria for 0009, 0011 and 0034 without changing scope or levels | Criteria audit against statement, level and applicability | RESOLVED - VERIFIED |
| REV-4.3.1-019 | P1 | Reconcile revision history | requirements_report.md | Preserved Revision 01 -> 02 -> 03 history and six documented splits plus REQ-GOV-0034 | 34 IDs and historical parent/child map verified | RESOLVED - VERIFIED |

## 11. Quality Gate Reverification

| Gate | Original result | Revision 02 result | Revision 03 method | Actual evidence | Final result | Remaining limitation |
|---|---|---|---|---|---|---|
| GOV-REQ-QG-01 Source Coverage | PASS | PASS | Source and source-unit coverage audit | 12 sources; 21 source units; 14 inventory; 22 gaps; 20 risks; 13 dependencies | PASS | External GitHub settings unavailable |
| GOV-REQ-QG-02 Requirements Atomicity | PASS | PASS | Targeted statement/subject/applicability review | 34 active rows; no new compound requirement introduced | PASS | Final policy wording remains future work |
| GOV-REQ-QG-03 Requirements Verifiability | PASS | PASS | Statement-level method/criterion inspection | All 34 records have non-empty aligned fields; MAY remains permissive | PASS | Detailed future evidence owners/periods remain TBD |
| GOV-REQ-QG-04 Requirements Traceability | PASS | PASS | Parse and compare canonical tuple sets | A=369; B=369; A-B=0; B-A=0; contextual rows labelled | PASS | Future semantic edits require rerun |
| GOV-REQ-QG-05 Normative Consistency | PASS | PASS | Compare Revision 02 levels and targeted split parents | 24 MUST; 3 MUST NOT; 6 SHOULD; 1 MAY; no unjustified changes | PASS | HL-STD-003 remains proposed and unimplemented |
| GOV-REQ-QG-06 Scope and Baseline Alignment | PASS | PASS | Protected-path and responsibility-boundary inspection | Stage 4.3.0 and HL-STD-004 unchanged; Stage 4.5/4.6 split explicit | PASS | D-GOV-004 remains conditional |
| GOV-REQ-QG-07 Allocation and Dependencies | PASS | PASS | Typed relation and REQUIRES graph analysis | No self-reference, missing requirement or cycle; D-GOV-019 integrated | PASS | Stage 4.3.4 details not started |
| GOV-REQ-QG-08 Analysis-Only Compliance | PASS | PASS | Git/status and artifact-scope audit | No implementation, enforcement, Stage 4.3.2 or protected-baseline change | PASS | Artifacts remain untracked |

## 12. Open limitations and risks

- D-GOV-019 resolves the default-model decision but does not approve concrete
  repository exceptions or implement branch controls.
- GitHub organization settings remain unavailable locally.
- Detailed branch categories, exception procedures, reviewer counts, merge
  strategy and protection mechanisms remain Stage 4.3.4 work.
- Detailed retention period and evidence storage remain future design.
- RISK-GOV-001-012 and RISK-REQ-001-008 remain active; resolving decision
  uncertainty is not the same as implementing or enforcing policy.
- Stage 4.2 remains declared CLOSED - APPROVED with local evidence PARTIALLY
  VERIFIED.

## 13. Formal Acceptance and Closure

| Field | Value |
|---|---|
| Stage ID | 4.3.1 |
| Revision | 03 |
| Acceptance authority | User / Project Owner |
| Acceptance date | 2026-12-21 |
| Acceptance source | User-provided Final Corrections, Acceptance Audit and Formal Closure instruction |
| Accepted artifacts | All seven Stage 4.3.1 artifacts in this directory |
| Accepted requirements | 34, status `APPROVED`, all `NOT IMPLEMENTED` |
| Accepted RTM | 155 records; 369 canonical direct links; A-B = 0; B-A = 0 |
| Accepted decisions | D-GOV-001 through D-GOV-019, with D-GOV-004 conditional and D-GOV-019 Option B |
| Review findings | REV-4.3.1-001 through REV-4.3.1-019 - RESOLVED - VERIFIED |
| Quality Gates | GOV-REQ-QG-01 through GOV-REQ-QG-08 - PASS |
| Accepted risks | RISK-GOV-001-012 and RISK-REQ-001-008 accepted as non-blocking active risks |
| Final stage status | CLOSED - APPROVED REQUIREMENTS BASELINE |

Acceptance is limited to the requirements baseline. It does not activate
HL-STD-003, implement or enforce any requirement, verify repository compliance,
or authorize Stage 4.3.2. HL-STD-003 remains `PROPOSED`; `ENFORCING MODE`
remains `DISABLED`.

## 14. Final recommendation

**STAGE 4.3.1 - CLOSED**

**APPROVED REQUIREMENTS BASELINE - REVISION 03**

**APPROVED REQUIREMENTS: 34**

The targeted corrections and final acceptance audit are complete. Stage 4.3.2
remains not started. The requirements are approved as a baseline but remain not
implemented and not enforced.
