# Resource Policy Model — Design Revision 02

**Status:** STAGE 4.3.3 — CLOSED — APPROVED DESIGN BASELINE — REVISION 02

## Resource model and status vocabulary

`resource_outcome` is the governance obligation. A local file, central document,
explicit reference, platform facility or preserved evidence is only a possible
representation. `normative_level`, `applicability`, `satisfaction`, `placement`,
`exception_status`, `evidence_status` and `implementation_status` are separate.

Applicability values are `REQUIRED`, `RECOMMENDED`, `OPTIONAL`, `NOT APPLICABLE`,
`UNKNOWN` and `OPEN CONFLICT`. Normative values are only `MUST`, `MUST NOT`,
`SHOULD` and `MAY`. Satisfaction values are `SATISFIED`, `NOT SATISFIED`,
`EVIDENCE UNAVAILABLE`, `DOCUMENTED LIMITATION`, `CENTRALLY SATISFIED`,
`EXCEPTION APPROVED`, `NOT APPLICABLE` and `UNKNOWN`. `DESIGN ONLY` is the
implementation status in this stage.

## Input attributes and permitted values

| Attribute | Permitted values | Observable evidence |
|---|---|---|
| existence | `PROPOSED_INTENT`, `EXISTING` | intent record or repository inventory record |
| repository_class | `CLS-001`–`CLS-007`, `UNKNOWN` | HL-STD-004 classification record or approved exception |
| lifecycle_state | `LC-STATE-001`–`LC-STATE-007`, `UNKNOWN` | Stage 4.3.2 lifecycle record |
| visibility | `PUBLIC`, `PRIVATE`, `INTERNAL`, `UNKNOWN` | visibility decision evidence |
| visibility_decision | `RECORDED`, `NOT_RECORDED`, `UNKNOWN` | owner/authority visibility decision record |
| technology | `PYTHON`, `C_CPP`, `ARDUINO`, `ESP32_PLATFORMIO`, `HARDWARE_ELECTRONICS`, `INFRASTRUCTURE`, `DOCUMENTATION`, `OTHER`, `NONE`, `UNKNOWN` | repository content or owner declaration |
| technical_scope | `TECHNICAL`, `NON_TECHNICAL`, `UNKNOWN` | derived from technology and repository purpose |
| release_activity | `CURRENT_RELEASE`, `MAINTENANCE_RELEASE`, `HISTORICAL_ONLY`, `NONE`, `UNKNOWN` | release record, tags or owner evidence |
| consumer_interface | `PUBLISHED`, `NOT_PUBLISHED`, `UNKNOWN` | published interface/release evidence |
| contribution_model | `EXTERNAL`, `MULTI_PERSON_INTERNAL`, `OWNER_ONLY`, `UNKNOWN` | contribution route or owner evidence |
| dependency_use | `YES`, `NO`, `UNKNOWN` | manifest, lock file or owner evidence |
| central_reference | `EXPLICIT_VERIFIED`, `EXPLICIT_UNVERIFIED`, `NONE`, `UNKNOWN` | repository-to-resource reference and provenance |
| local_override | `AUTHORIZED`, `UNAUTHORIZED`, `NONE`, `UNKNOWN` | override record and approval evidence |
| distribution_activity | `DISTRIBUTION`, `NO_DISTRIBUTION`, `UNKNOWN` | distribution record or owner evidence |
| third_party_content | `PRESENT`, `ABSENT`, `UNKNOWN` | dependency/license/asset inspection or owner evidence |
| central_assignment | `ASSIGNED`, `NOT_ASSIGNED`, `UNKNOWN` | organization scope assignment record |
| retirement_disposition | `APPROVED`, `NOT_APPROVED`, `UNKNOWN` | approved lifecycle disposition record |
| classification_exception | `NONE`, `APPROVED`, `PENDING`, `UNKNOWN` | approved exception record under REQ-GOV-0004/0011 |

## Valid class/state combinations

The approved Stage 4.3.2 model is applied without modification:

- `PROPOSED_INTENT` uses `CLS-001`–`CLS-005 / LC-STATE-001` only and has no
  physical repository-resource obligations.
- Existing `G-PRIMARY = {CLS-001..005}` may use `LC-STATE-002..006`.
- `CLS-006 / LC-STATE-007` is an archived original.
- `CLS-007 / LC-STATE-007` is a separate archival copy.
- Other class/state combinations are invalid and produce `INVALID CONFIGURATION`,
  not a valid repository evaluation.

Other exact groups: `G-ALL-CLASS = CLS-001..007`, `G-EXISTING = LC-STATE-002..007`,
`G-OPERATING = LC-STATE-002..003`, `G-LIMITED = LC-STATE-004`,
`G-SUSPENDED = LC-STATE-005`, `G-RETIRING = LC-STATE-006`,
`G-ARCHIVED = LC-STATE-007`, `G-RELEASE-ELIGIBLE = CLS-001..005`, and
`G-CONSUMER-RELEVANT = CLS-001;CLS-004;CLS-005` when consumer activity exists.

Known class/state mismatches are `INVALID CONFIGURATION`. UNKNOWN class or
state is not invalid: evaluation returns `UNKNOWN` unless an approved
classification exception provides a valid governance interface. An approved
exception does not create a new class and does not make class-dependent rules
deterministically TRUE without sufficient scope evidence.

## Deterministic evaluation model

Each predicate returns `TRUE`, `FALSE` or `UNKNOWN`. `UNKNOWN` is never treated
as FALSE or as a waiver.

- `AND`: FALSE if any operand is FALSE; TRUE if all are TRUE; otherwise UNKNOWN.
- `OR`: TRUE if any operand is TRUE; FALSE if all are FALSE; otherwise UNKNOWN.
- `NOT`: TRUE↔FALSE; UNKNOWN remains UNKNOWN.
- Equality with UNKNOWN returns UNKNOWN.
- A semicolon-separated scope list means OR membership among the listed values;
  an UNKNOWN input yields UNKNOWN, not non-membership.
- `any` is an unconstrained predicate and returns TRUE only after valid
  class/state validation; it does not convert an UNKNOWN dependent field.
- Derived predicates are named below and inherit UNKNOWN from any unknown
  source attribute.
- A valid class/state check runs before resource rules. Invalid combinations
  stop evaluation with `INVALID CONFIGURATION`.

Evaluation sequence:

1. Validate existence, class and lifecycle combination.
2. If `PROPOSED_INTENT`, evaluate only intent handling and return
   `NOT APPLICABLE` for physical resources.
3. Apply the six core outcomes to every valid existing repository.
4. Evaluate lifecycle preservation/disposition rules.
5. Evaluate resource-specific predicates using the input attributes.
6. Apply placement and inheritance rules; central availability is not
   applicability.
7. Combine results by normative strength: `MUST NOT` restriction, `MUST`,
   `SHOULD`, then `MAY`; a more specific rule refines scope but cannot weaken a
   mandatory core outcome.
8. If equally strong applicable rules conflict, return `OPEN CONFLICT` and
   create an open decision; do not select a silent priority.
9. If no resource-specific rule matches, return `NOT APPLICABLE` only when the
   predicate is observably FALSE. If any required input is UNKNOWN, return
   `UNKNOWN`; absent matching rules are never an implicit waiver.
10. Evaluate satisfaction separately: a missing or unavailable representation
    may be `NOT SATISFIED`, `EVIDENCE UNAVAILABLE` or `DOCUMENTED LIMITATION`,
    but does not change applicability.

Derived predicates used by the matrix:

| Predicate ID | Meaning | Source attributes | TRUE / FALSE / UNKNOWN |
|---|---|---|---|
| DER-RES-001 | Visibility decision exists | visibility; visibility_decision | TRUE when visibility is known and decision is RECORDED; FALSE when decision is NOT_RECORDED; UNKNOWN otherwise |
| DER-RES-002 | Technical outcome is in scope | technology; technical_scope | TRUE for a listed technical technology and TECHNICAL; FALSE for DOCUMENTATION/NONE and NON_TECHNICAL; UNKNOWN otherwise |
| DER-RES-003 | Legal/distribution context exists | distribution_activity; third_party_content | TRUE if either is PRESENT/DISTRIBUTION; FALSE if both are known absent; UNKNOWN otherwise |
| DER-RES-004 | Maintenance context applies | existence; repository_class; lifecycle_state | TRUE for EXISTING + G-PRIMARY + DEVELOPMENT/ACTIVE/LIMITED/SUSPENDED/RETIRING; FALSE for PROPOSED or archived classes; UNKNOWN if a required input is UNKNOWN |
| DER-RES-005 | Central resource assigned | central_assignment | TRUE for ASSIGNED; FALSE for NOT_ASSIGNED; UNKNOWN for UNKNOWN |
| DER-RES-006 | Verified reference and authorized override | central_reference; local_override | TRUE only for EXPLICIT_VERIFIED + AUTHORIZED; FALSE for known non-authorized combinations; UNKNOWN if either is UNKNOWN |
| DER-RES-007 | Retirement disposition approved | retirement_disposition; lifecycle_state | TRUE for APPROVED + RETIRING; FALSE for NOT_APPROVED or non-retiring state; UNKNOWN otherwise |
| DER-RES-008 | Governed contribution model | contribution_model | TRUE for EXTERNAL or MULTI_PERSON_INTERNAL; FALSE for OWNER_ONLY; UNKNOWN otherwise |
| DER-RES-009 | Release interface exists | release_activity; consumer_interface | TRUE for CURRENT_RELEASE or MAINTENANCE_RELEASE or PUBLISHED; FALSE when all are known absent; UNKNOWN otherwise |
| DER-RES-010 | No release activity | release_activity | TRUE for NONE; FALSE for any release activity; UNKNOWN otherwise |
| DER-RES-011 | Dependency use is in scope | dependency_use | TRUE for YES; FALSE for NO; UNKNOWN otherwise |
| DER-RES-012 | Archived preservation context | repository_class; lifecycle_state | TRUE for G-ARCHIVED-ORIGINAL or G-ARCHIVAL-COPY with LC-STATE-007; FALSE otherwise; UNKNOWN if class/state is UNKNOWN |
| DER-RES-013 | Historical release evidence context | release_activity | TRUE for HISTORICAL_ONLY; FALSE otherwise; UNKNOWN for UNKNOWN |

Conflict fixture `CF-RES-001` is an analytical test input, not a production
rule: two equal-strength applicable placement rules assert mutually exclusive
LOCAL and CENTRAL representations for the same outcome with no precedence.
Its expected result is `OPEN CONFLICT`; the evaluator must not select a silent
fallback.

The matrix `additional_condition` cells refer to these derived predicates;
they are not free-text Boolean claims.

## Explicit design rules

| Rule ID | Definition |
|---|---|
| RULE-RES-001 | Existing valid repositories receive six core outcomes; a local file is not universally required. |
| RULE-RES-002 | PROPOSED_INTENT is not an existing repository and has no physical resource obligations. |
| RULE-RES-003 | Core outcomes apply before conditional rules and cannot be removed by a specific condition. |
| RULE-RES-004 | A conditional MUST remains mandatory when TRUE; SHOULD and MAY retain their approved strength. |
| RULE-RES-005 | Predicates use only listed attributes and observable evidence; UNKNOWN never becomes FALSE. |
| RULE-RES-006 | Lifecycle state adds preservation or disposition evidence without changing the approved state graph. |
| RULE-RES-007 | Central satisfaction requires explicit identity, discoverable reference, applicable version, provenance, owner, scope and verification. |
| RULE-RES-008 | An authorized local override meets the same outcome and records provenance and approval. |
| RULE-RES-009 | Archived originals and copies preserve historical evidence; no retroactive resource creation or in-place copy reactivation. |
| RULE-RES-010 | Missing applicable resource is not NOT APPLICABLE; exceptions require REQ-GOV-0011 evidence. |
| RULE-RES-011 | Equal-strength conflicting rules produce OPEN CONFLICT; the conflict is not resolved by file availability. |
| RULE-RES-012 | No resource rule creates a competing taxonomy, naming, Topics, versioning, documentation or enforcement standard. |

## Downstream interface registry

| Interface ID | Boundary |
|---|---|
| INTERFACE-RES-001 | Stage 4.3.4 owns branch, change, review and release procedures. |
| INTERFACE-RES-002 | Stage 4.3.5 owns security, access and operational ownership controls. |
| INTERFACE-RES-003 | Stage 4.3.6 owns maintenance, dependency update, archive and retirement operations. |
| INTERFACE-RES-004 | Stages 4.3.7–4.3.8 own compliance, enforcement and standards integration. |
| INTERFACE-RES-005 | Stages 4.5–4.8 own detailed documentation, terminology, metadata, publication and consistency rules. |

## Ownership, placement and exceptions

The accountable repository owner owns local evidence and decisions. Governance
authority owns governance approvals. Security, release, maintenance and
documentation owners are downstream role interfaces, not newly assigned
permissions. Local resources are preferred for repository-specific information.
Central resources require explicit reference and provenance. Platform facilities
are `NOT VERIFIED` without authoritative evidence. Historical resources are
preserved, not rewritten.

An exception records the resource/outcome, repository scope, reason, owner,
approval, review condition, risk and compensating evidence. It is distinct from
NOT APPLICABLE, missing resource, central satisfaction and documented
limitation. No real exception is approved in this stage.

## Quality Gates — Revision 02

| Gate | Criteria, method and evidence | Result | Limitation |
|---|---|---|---|
| QG-GOV-RES-01 Requirements Coverage | Compare 34 approved IDs with RTM and semantic allocations | PASS | Coverage is not implementation |
| QG-GOV-RES-02 Resource Catalog Completeness | Inspect candidate evaluation and 14 resource outcomes with owner/evidence fields | PASS | No production resource created |
| QG-GOV-RES-03 Applicability Rule Consistency | Evaluate input domain, three-valued predicates, precedence, unknowns and conflicts against 16 rules and scenarios | PASS | Proposed decisions remain accepted inputs, not new approvals |
| QG-GOV-RES-04 Classification and Lifecycle Alignment | Validate all class/state groups, archive rules and release-state restrictions against Stage 4.3.2 | PASS | Baseline not modified |
| QG-GOV-RES-05 Ownership, Placement and Inheritance | Audit every catalog item for owner, placement, central-reference evidence and override semantics | PASS | Platform inheritance remains NOT VERIFIED |
| QG-GOV-RES-06 Exceptions and Evidence | Check satisfaction vocabulary, limitation/exception/N-A distinction and retention interface | PASS | Retention periods deferred |
| QG-GOV-RES-07 Traceability and Standards Interfaces | Reconcile 34 requirements, all resource/rule references, decision/risk links and downstream boundaries | PASS | HL-STD-003 remains proposed |
| QG-GOV-RES-08 Design-Only Compliance | Directly inspect seven files, scope, encoding, whitespace, conflicts and Git state | PASS | No implementation or enforcement; formal acceptance recorded on 2026-12-22 |
