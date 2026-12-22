# HASIORNIK LABS — Stage 4.3.4

## Change, Review and Release Governance Model — Analytical Design

| Field | Value |
|---|---|
| Status | CLOSED — APPROVED DESIGN BASELINE — REVISION 02 |
| Scope | Change classification, review, integration, commit, release, hotfix and rollback interfaces |
| Decision status | D-GOV-028–034 APPROVED with their authorized variants |
| Normative basis | HL-STD-004; D-GOV-015–019; D-GOV-024–027; REQ-GOV-0012–0014, 0019, 0021, 0024, 0028–0029 |

## 1. Change classification

| Category | Meaning and impact | Typical path | Authority/evidence |
|---|---|---|---|
| functionality | New or materially changed behavior | feature → `devel` → reviewed `main` | Owner approval, verification, release-impact decision |
| defect correction | Corrects an identified behavior or documentation defect | fix → `devel`; stable correction when applicable | Owner approval, reproduction/result evidence |
| urgent correction | Time-sensitive defect or security-related correction | hotfix path with synchronization | Authorized urgency, minimum review, verification, follow-up review |
| documentation | Changes explanatory or governance documentation | documentation → applicable baseline | Owner review; technical review for contract impact |
| configuration | Changes build, deployment or repository configuration | feature/fix or maintenance path | Owner approval, affected-scope and verification evidence |
| governance/policy | Changes an accepted governance rule or approval policy | protected change path | Governance authority and proposed decision acceptance |
| dependency/maintenance | Bounded compatibility or dependency change | maintenance/fix path | Owner, dependency and verification evidence; detailed procedures Stage 4.3.6 |
| refactoring | Internal structure change with intended behavior preservation | feature/fix path | Scope, regression verification and owner approval |
| release preparation | Assembles a release candidate and evidence | release path | Release owner, candidate-to-baseline and compatibility evidence |
| revert/corrective | Reverses or corrects an integrated change without rewriting history | corrective path | Cause, target baseline, verification and follow-up evidence |

Categories are analytical labels with governance consequences. They are not
repository classes, lifecycle states, branch names, version increments or
control tiers. Security incident procedures remain Stage 4.3.5; dependency and
archive operations remain Stage 4.3.6.

## 2. Change lifecycle

| Step | Accountable role | Entry condition | Decision/evidence | Permitted result and failure path |
|---|---|---|---|---|
| Initiate | Author; owner accountable | Purpose or defect identified | Scope, category, owner, affected baseline and urgency | Proposed change; reject or request clarification |
| Select path | Owner | Inputs are sufficiently known | Class/state, branch model, contribution and release predicates | Selected branch/workspace; UNKNOWN blocks authorization |
| Define | Author | Path selected | Requirements/decision refs, impact, verification and release impact | Reviewable change package |
| Implement | Author | Change is authorized for work | Traceable commits and local evidence | Candidate change; failed work is revised or abandoned |
| Verify | Author/technical reviewer | Candidate exists | Tests/checks appropriate to scope, known limitations | Verified or failed candidate; failure prohibits planned integration |
| Review | Reviewer/owner | Candidate and evidence available | Comments, risk, affected baseline and requirement coverage | Reviewed or rejected; automated pass is not approval |
| Approve | Accountable owner/authority | Review completed | Explicit approval and exception evidence if needed | Approved or rejected; approval is not integration |
| Integrate | Integration role/owner | Approval, source and target valid | Integration record, method and resulting reference | Integrated or rejected; stale/unverified source cannot integrate |
| Post-verify | Owner/reviewer | Integration completed | Resulting baseline, regression, release and rollback evidence | Verified integration or corrective change |
| Close | Owner | Post-verification result recorded | Closure, rejection, supersession or preservation record | Closed, reopened or retained as historical evidence |

## 3. Roles and review models

The roles below are interfaces, not new permission assignments.

| Role | Responsibility | Not implied |
|---|---|---|
| Change author | Defines and performs the proposed change; supplies evidence | Cannot self-declare organizational approval merely by authorship |
| Repository owner | Accountable for scope, risk, approval and lifecycle applicability | Does not automatically become technical reviewer |
| Technical reviewer | Assesses technical impact and verification where assigned | Does not replace accountable approval |
| Approving authority | Accepts stable-baseline or policy-impact change | Does not imply implementation or release publication |
| Integration role | Confirms approved source/target and records integration | Does not alter approval evidence |
| Release owner | Owns release decision and release evidence where releases exist | Does not create a release obligation for non-release repositories |
| Governance authority | Owns organization-wide decisions, exceptions and protected baselines | Does not perform every technical review |

Models are selected by contribution and impact:

- single-owner personal project: owner may author, review and approve when the
  change is low-risk and evidence records the self-review rationale; a stable
  baseline, governance-policy change, protected resource or unresolved risk
  requires governance-authority review or a proposed exception decision;
- small internal team: owner approval plus technical review where impact or
  uncertainty warrants it;
- external contributor: contributor cannot provide accountable owner approval;
  owner review and approval are required, with technical review as applicable;
- shared organizational resource or protected baseline: documented review,
  accountable approval and post-integration verification are required;
- consumer-facing release: release owner, compatibility and release evidence
  apply when actual release-producing activity exists.

Self-review is therefore a conditional interface, not universal permission. It
requires author identity, owner accountability, scope, verification, known
limitations and a recorded reason why independent technical review was not
required. Automated checks may inform review but cannot replace approval.

## 4. PR or equivalent review interface

A PR or equivalent documented integration record is REQUIRED for changes to a
stable baseline, governance policy, protected resource or shared organizational
resource. It is the default for `devel` to `main`. An equivalent local review
record may be used where a platform PR is unavailable or disproportionate if it
preserves the same evidence: purpose, scope, affected baseline, requirement or
task refs, summary, verification, limitations, comments, approval, integration
decision, release impact and exception information.

Direct integration is PROHIBITED for stable-baseline changes without that
record. A controlled urgent route may use a reduced pre-integration review only
when authority, reason, minimum verification and follow-up review are recorded.
No local PR template or paid platform feature is mandated universally.

## 5. Commit and signature policy interface

Meaningful purpose, logical scope, traceability, author identity and accepted
history are required evidence interfaces. Commit message syntax is not
redefined here; HL-STD-004 and repository-local conventions remain authoritative.

Signature options remain a proposed policy decision:

| Option | Consequence |
|---|---|
| Mandatory for protected baseline commits | Strong evidence at acceptance boundaries; does not prove review or every intermediate commit |
| Mandatory for all commits in selected repositories | Stronger provenance, but may be disproportionate and operationally fragile |
| Recommended | Preserves flexibility, but weaker authenticity evidence |
| Conditional by repository/change authority | Proportionate, but requires deterministic applicability and exception evidence |

This design recommends conditional signing for protected baseline acceptance,
release approval and governance-policy changes, subject to D-GOV-031 user
acceptance. Developer signatures and integration-generated signatures are
distinct. Merge/squash/rebase behavior may create new commit identities or lose
individual signature continuity; platform-specific claims remain NOT VERIFIED
without authoritative evidence. No Git configuration is changed here.

## 6. Integration and merge strategy

| Path | Preferred analytical strategy | Basis | Limitations |
|---|---|---|---|
| Temporary branch → `devel` | Squash or merge commit, selected by traceability need | Preserve review linkage and coherent change scope | Squash may lose individual commit identities; merge commits add topology |
| `devel` → `main` | Merge commit or platform-equivalent reviewed integration | Preserve development-to-stable relationship | Signature continuity and platform behavior require verification |
| Urgent hotfix → `main` | Direct authorized integration or merge commit; then synchronize `devel` | Restore stable baseline quickly without rewriting history | Must receive follow-up review and synchronization evidence |
| Rebase-based integration | Allowed only before review/integration when history policy permits | Clean temporary history | Rewrites commit identities; prohibited after accepted integration or on protected baselines |

No single strategy is mandated. Force updates and history rewriting after
integration are PROHIBITED. Outdated, unverified or unauthorized source changes
cannot integrate. A failed integration produces a rejected/failed record and a
corrective path, not silent history alteration.

## 7. Release governance

Release governance applies only when actual release-producing activity is
present. It is RECOMMENDED/SHOULD at the approved Stage 4.3.3 strength for
current or maintenance releases and historical evidence; it is NOT APPLICABLE
to repositories with verified absence of release activity. Experiments and
proofs of concept are included when they publish releases. SUSPENDED, RETIRING
and ARCHIVED repositories may preserve historical evidence, but that does not
authorize new publication.

The future release path is: release intent → scope and eligible baseline →
verification and compatibility evidence → release-owner decision → version/tag
reference where applicable → notes/evidence record → publication decision →
artifact relationship → post-release verification and retention interface.
Stable baseline, release candidate, approved release, published release and
withdrawn/corrected release are process concepts, not new lifecycle states.

`CHANGELOG.md`, `VERSION`, release notes, owner information and compatibility
records are possible representations, not universal mandatory files. Detailed
version syntax, metadata and terminology remain Stage 4.6 scope. The model
does not prescribe SemVer, tag syntax or a competing release standard.

## 8. Hotfix, rollback and corrective changes

Urgency changes timing, not authority. A hotfix requires an identified affected
baseline, authorized reason, owner/authority, minimum review, verification,
integration reference and follow-up review. An attempted urgent bypass without
these inputs is PROHIBITED. Security incident detail remains Stage 4.3.5.

Rollback is a corrective operation that records the failed change, target
baseline, reason, verification and synchronization. Revert commits are
preferred to destructive history rewriting after integration. Correction of a
published release records withdrawn/corrected status and artifact relationship;
it does not delete historical evidence.

## 9. Applicability and decision semantics

Inputs include `operation_id`, `repository_existence`, `repository_class`, `lifecycle_state`,
`visibility`, `contribution_model`, `branch_model`, `source_branch_role`,
`target_branch_role`, `change_category`, `stable_baseline_impact`,
`release_activity`, `urgency`, `review_role_available`, `approval_status`,
`verification_status`, `exception_status`, `integration_status`, `branch_exists`,
`source_freshness`, `shared_resource_impact`, `signature_applicability`,
`signature_status`, `consumer_interface`, `history_phase`, `publication_status`,
`branch_role_mapping_status`
and `integration_authorization`. Permitted
values and evidence are recorded in the governance matrix. Unknown input is
UNKNOWN, not FALSE or an implicit waiver. Invalid class/state or impossible
source/target combinations are INVALID CONFIGURATION. A known no-match is NOT
APPLICABLE; a matching rule with missing evidence is not satisfied.

`operation_id` is the explicit operation dimension. Its permitted values are:
`branch_model_assessment`, `branch_creation`, `change_initiation`, `review_completion`,
`approval_decision`, `verification`, `integration_authorization`, `integration`,
`history_refinement`, `signature_verification`, `release_preparation`,
`release_candidate_verification`, `release_approval`, `release_publication`,
`historical_evidence_preservation`, `urgent_corrective_change`,
`corrective_revert`, `post_integration_verification`,
`branch_model_exception_evaluation`, `review_record`, `review_revalidation`,
`release_applicability_assessment`, `post_release_verification`,
`security_responsibility_assessment`, `retirement_archival_assessment` and
`control_tier_assessment`, `baseline_synchronization`.

The class and lifecycle groups are consumed from the authoritative Stage 4.3.2
baseline: `G-ALL-CLASS` is CLS-001–CLS-007; `G-PRIMARY` is CLS-001–CLS-005;
`G-ARCHIVED-ORIGINAL` is CLS-006; `G-ARCHIVAL-COPY` is CLS-007; and
`G-RELEASE-ELIGIBLE` is CLS-001–CLS-005 when actual release activity exists.
`ALL` in a lifecycle scope means all approved lifecycle states, not an unknown
state. `ANY` in a branch-role scope means unconstrained membership and is not a
physical branch. The approved lifecycle state definitions and transitions are
not duplicated or changed here.

| Input | Permitted values / meaning | Observable evidence | UNKNOWN meaning |
|---|---|---|---|
| operation_id | The 27 explicit operation identifiers listed above | operation record and ordered workflow step | Operation-specific rules cannot be evaluated |
| repository_existence | EXISTING; PROPOSED_INTENT | inventory or intent record | Cannot determine physical repository obligation |
| repository_class | CLS-001–CLS-007 | approved classification record | Class-dependent rules unresolved |
| lifecycle_state | LC-STATE-001–LC-STATE-007 | approved lifecycle record | State-dependent rules unresolved |
| visibility | PUBLIC; PRIVATE; INTERNAL; UNKNOWN | repository declaration or verified platform evidence | Visibility controls unresolved |
| contribution_model | OWNER_ONLY; MULTI_PERSON_INTERNAL; EXTERNAL; UNKNOWN | owner/contributor model record | review path unresolved |
| branch_model | DEFAULT_MAIN_DEVEL; APPROVED_ALTERNATIVE; NOT_APPLICABLE; UNKNOWN | branch evidence and exception record | default/alternative applicability unresolved |
| branch_role_mapping_status | DEFAULT; RECORDED; MISSING; UNKNOWN | semantic mapping from branch roles to physical refs | alternative branch path unresolved |
| source_branch_role / target_branch_role | MAIN; DEVEL; TEMPORARY; WORKSPACE; NONE; ANY; UNKNOWN | branch/reference record | path validity unresolved |
| branch_exists | TRUE; FALSE; UNKNOWN | branch/reference inventory | required branch existence unresolved |
| change_category | functionality; defect_correction; urgent_correction; documentation; configuration; governance_policy; dependency_maintenance; refactoring; release_preparation; revert_corrective; UNKNOWN | change record | category-dependent controls unresolved |
| stable_baseline_impact | TRUE; FALSE; UNKNOWN | impact assessment and affected reference | stable protection unresolved |
| shared_resource_impact | TRUE; FALSE; UNKNOWN | affected resource ownership/scope record | shared-resource review unresolved |
| release_activity | CURRENT_RELEASE; MAINTENANCE_RELEASE; HISTORICAL_ONLY; NONE; UNKNOWN | release record, tag/artifact evidence or owner declaration | release applicability unresolved |
| urgency | NONE; AUTHORIZED; UNAUTHORIZED; UNKNOWN | urgency rationale and authority evidence | urgent path unresolved |
| review_role_available | OWNER; TECHNICAL; BOTH; NONE; UNKNOWN | role/accountability record | review route unresolved |
| approval_status | PENDING; APPROVED; REJECTED; UNKNOWN | documented approval record | authorization unresolved |
| verification_status | PASS; FAIL; NOT_RUN; UNKNOWN | check/test/review evidence | verification unresolved |
| review_completion | COMPLETE; INCOMPLETE; NOT_REQUIRED; UNKNOWN | review record and reviewer outcome | review gate unresolved |
| review_applicability | REQUIRED; OPTIONAL; NOT_REQUIRED; UNKNOWN | applicable rule and policy outcome | cannot determine whether NOT_REQUIRED is valid |
| exception_status | NONE; PROPOSED; APPROVED; REJECTED; UNKNOWN | exception record | exception interface unresolved |
| integration_status | NOT_INTEGRATED; INTEGRATED; FAILED; UNKNOWN | integration result/reference | post-integration state unresolved |
| integration_authorization | AUTHORIZED; NOT_AUTHORIZED; UNKNOWN | explicit authorization record | integration cannot be authorized from branch match alone |
| source_freshness | CURRENT; OUTDATED; UNKNOWN | source reference and revalidation time | source validity unresolved |
| signature_applicability | NOT_REQUIRED; PROTECTED_ACCEPTANCE; GOVERNANCE_POLICY_ACCEPTANCE; RELEASE_APPROVAL; INTEGRATION_GENERATED; UNKNOWN | operation boundary decision | signature obligation unresolved |
| signature_status | VERIFIED; ABSENT; NOT_VERIFIED; NOT_APPLICABLE; UNKNOWN | resulting commit signature verification | signature evidence unresolved |
| consumer_interface | PUBLISHED; NOT_PUBLISHED; UNKNOWN | published consumer-facing interface evidence | does not establish release activity |
| history_rewrite | TRUE; FALSE; UNKNOWN | requested history operation and resulting references | history authorization unresolved |
| history_phase | PRE_REVIEW; POST_REVIEW; INTEGRATED; ACCEPTED; UNKNOWN | history/refinement event record | rewrite permission unresolved |
| publication_status | NOT_REQUESTED; REQUESTED; AUTHORIZED; PUBLISHED; WITHDRAWN; UNKNOWN | release publication record | publication state unresolved |

Precedence: invalid configuration → explicit prohibition → protected-baseline
and mandatory controls → approved exception within its explicit scope →
conditional permission → recommendation → no-match. Equal-strength incompatible
rules produce OPEN CONFLICT. ALLOWED means only that the operation is allowed
in principle. `AUTHORIZED TO PROCEED` additionally requires completed review,
approval, verification, valid source/target, current source, required signature
and explicit integration authorization. `COMPLETED` requires an actual result
and post-integration verification. A no-match never grants authorization.

Derived predicates used by the governance matrix:

| Predicate | Source attributes | TRUE / FALSE / UNKNOWN |
|---|---|---|
| DER-BCR-001 valid branch model | branch_model; exception_status; branch_role_mapping_status | TRUE for DEFAULT_MAIN_DEVEL + DEFAULT mapping or APPROVED_ALTERNATIVE + APPROVED exception + RECORDED mapping; FALSE for unauthorized/missing mapping; UNKNOWN when required input is unknown |
| DER-BCR-002 stable baseline impact | stable_baseline_impact | TRUE/FALSE as recorded; UNKNOWN when impact is not established |
| DER-BCR-003 review available | review_role_available; contribution_model | TRUE when an applicable owner/reviewer path exists; FALSE when explicitly unavailable; UNKNOWN otherwise |
| DER-BCR-004 approval complete | approval_status; review_completion; review_applicability | TRUE for APPROVED + COMPLETE; TRUE for APPROVED + NOT_REQUIRED only when review_applicability=NOT_REQUIRED; FALSE for PENDING/REJECTED/INCOMPLETE or invalid NOT_REQUIRED; UNKNOWN otherwise |
| DER-BCR-005 verification complete | verification_status | TRUE for PASS; FALSE for FAIL or NOT_RUN; UNKNOWN otherwise |
| DER-BCR-006 authorized urgency | urgency | TRUE for AUTHORIZED; FALSE for UNAUTHORIZED or NONE; UNKNOWN otherwise |
| DER-BCR-007 history phase | history_rewrite; history_phase | FALSE is not a rewrite; TRUE + PRE_REVIEW may be refined before review; TRUE + INTEGRATED/ACCEPTED is prohibited; UNKNOWN otherwise |
| DER-BCR-008 actual release activity | release_activity | TRUE only for CURRENT_RELEASE or MAINTENANCE_RELEASE; FALSE for HISTORICAL_ONLY or NONE; UNKNOWN otherwise |
| DER-BCR-009 verified no release activity | release_activity | TRUE only for NONE; FALSE for any other value; UNKNOWN otherwise |
| DER-BCR-010 protected signature required | signature_applicability | TRUE for PROTECTED_ACCEPTANCE, GOVERNANCE_POLICY_ACCEPTANCE or RELEASE_APPROVAL; FALSE for NOT_REQUIRED; UNKNOWN otherwise |
| DER-BCR-011 pre-integration eligibility | DER-BCR-001; DER-BCR-003; DER-BCR-004; DER-BCR-005; source_freshness; signature_applicability; signature_status | TRUE when model/role mapping, review, approval, verification and CURRENT source are valid and any required existing-commit signature is VERIFIED; FALSE when a mandatory gate is FALSE; UNKNOWN when a mandatory gate is UNKNOWN |
| DER-BCR-012 explicit integration authorization | integration_authorization | TRUE for AUTHORIZED; FALSE for NOT_AUTHORIZED; UNKNOWN otherwise; it is evaluated only after DER-BCR-011 |

The matrix also references DER-RES-009, DER-RES-010 and DER-RES-013 from the
approved Stage 4.3.3 resource policy for release-interface and historical-
evidence semantics. No predicate is executable in this stage. Semicolon lists
are OR membership; `any` is unconstrained after valid class/state checks.

## 10. Design rules and downstream boundaries

### Model element registry

The RTM `design_element_id` values are exact model-section keys in this
registry, not free-text findings. Their corresponding design rules and
applicability rules are recorded in the RTM and matrix.

| Model element key | Authoritative content |
|---|---|
| branch governance model | This document §2 and `branch_governance_model.md` §§2–6 |
| stage interface model | This document §12 and downstream boundary table |
| branch evidence model | This document §§2–4 stable-baseline evidence |
| classification branch interface | This document §9 class/state groups |
| owner and authority roles | This document §3 role table |
| branch model input domain | This document §9 input table |
| lifecycle branch interface | This document §9 lifecycle group reference |
| approval and exception path | This document §§3 and 9 |
| review evidence interface | This document §4 PR/equivalent interface |
| release and review predicates | This document §§7 and 9 |
| default branch model | This document §2 |
| review lifecycle and PR equivalent | This document §§2–4 |
| release owner path | This document §7 release process |
| review evidence route | This document §4 and Stage 4.3.5 boundary |
| secret and security responsibility interface | RULE-BCR-023 and Stage 4.3.5 boundary |
| maintenance change category | This document §1 and Stage 4.3.6 boundary |
| retirement and archival criteria interface | RULE-BCR-024 and Stage 4.3.6 boundary |
| evidence requirements | This document §§3–4 and REQ-GOV-0019 interface |
| normative vocabulary | RULE-BCR-025 and HL-STD-004 interface |
| stable baseline protection | This document §5 and RULE-BCR-002 |
| branch naming authority | This document §7 and HL-STD-004 |
| exception and migration evidence | This document §6 |
| equivalent review interface | This document §4 |
| review and release evidence records | This document §§4 and 7 |
| branch lifecycle path | This document §9 and Stage 4.3.2 interface |
| branch exception and hotfix evidence | This document §§6 and 8 |
| branch and urgent exception interfaces | This document §§6 and 8; GOV-BCR-005; GOV-BCR-021; GOV-BCR-022 |
| release process evidence | This document §7 |
| release interface | This document §7 and Stage 4.6 interface |
| authentication responsibility interface | RULE-BCR-023 and Stage 4.3.5 boundary |
| retirement approval interface | RULE-BCR-024 and Stage 4.3.6 boundary |
| historical baseline preservation | This document §5 and Stage 4.3.3 archive interface |
| HL-STD-004 interface | This document §7 |
| maintenance change path | This document §1 and Stage 4.3.6 interface |

| Rule ID | Definition |
|---|---|
| RULE-BCR-011 | Review approval is distinct from integration authorization and post-integration verification. |
| RULE-BCR-012 | Stable-baseline changes require documented review and accountable approval before integration. |
| RULE-BCR-013 | Automated verification cannot replace required accountable approval. |
| RULE-BCR-014 | Self-review is conditional, documented and proportionate; it is not universal independent review. |
| RULE-BCR-015 | Release evidence applies according to actual release activity and preserves approved SHOULD strength. |
| RULE-BCR-016 | Urgent change is not an undocumented bypass; minimum evidence and follow-up review remain required. |
| RULE-BCR-017 | Temporary history refinement may occur before review only when source freshness and content revalidation are recorded; accepted or protected history cannot be destructively rewritten. |
| RULE-BCR-018 | Detailed security, dependency, archive, enforcement, standards, documentation and versioning controls remain downstream interfaces. |
| RULE-BCR-019 | A protected-boundary signature is mandatory only when the operation has signature_applicability PROTECTED_ACCEPTANCE, GOVERNANCE_POLICY_ACCEPTANCE or RELEASE_APPROVAL; it applies to the resulting commit. |
| RULE-BCR-020 | Release preparation, candidate verification, release approval, publication and post-release verification are separate operations; consumer_interface alone does not establish release activity. |
| RULE-BCR-021 | An approved exception modifies only its recorded scope and cannot silently override protected-baseline or lifecycle prohibitions. |
| RULE-BCR-022 | An outdated source, changed reviewed content or changed target requires re-verification and applicable re-review before integration authorization. |
| RULE-BCR-023 | Secret handling, authentication and detailed security responsibility remain Stage 4.3.5 interfaces; this design does not implement them. |
| RULE-BCR-024 | Retirement and archival criteria, authority and operations remain Stage 4.3.6 interfaces; this design preserves their lifecycle restrictions. |
| RULE-BCR-025 | MUST, MUST NOT, SHOULD and MAY retain the HL-STD-004 meanings; this design does not silently escalate a control tier. Manual review, checklist verification, automated PR verification and technical enforcement remain distinct platform-neutral mechanisms. |
