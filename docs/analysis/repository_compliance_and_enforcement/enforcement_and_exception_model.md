# Enforcement and Exception Model — Stage 4.3.7 Revision 02

Status: DESIGN REVISION 02 — IN PROGRESS — ENFORCING MODE DISABLED.

## 1. Mechanism selection, distinct from maturity

REQ-GOV-0020 and approved D-GOV-018 Option C identify four distinct platform-neutral tiers. These are not a sequence that must be implemented for each control. Each applicable obligation retains a platform-neutral outcome (REQ-GOV-0024). Use the lowest suitable evidence mechanism or a combination justified by scope, risk, actual capability and owning requirement. Tier choice never removes review/approval/authority obligations. A mechanism readiness result is not operational compliance.

| Tier ID | Tier | Outcome / possible mechanisms | Capability and evidence | Boundary |
| --- | --- | --- | --- | --- |
| TIER-CE-001 | Manual review | Human assessment and documented decision/review against criterion; local or equivalent record | Attributable assessor, criterion, evidence, result, required approval separately | No implicit self-approval; use Stage 4.3.4 conditions |
| TIER-CE-002 | Checklist review | Repeatable structured review/checklist, manual or assisted | Checklist version and criterion mapping, completed items, limitations, accountable reviewer | Not proof just because a checklist exists |
| TIER-CE-003 | Automated PR verification | Repeatable verification in PR change context; local checks or CI where available | Actual check result, scope/source reference, criterion and configuration provenance; required review/approval separately | A passing job is not approval; no universal workflow for non-code/archived repos |
| TIER-CE-004 | Technically enforced controls | Authorized constraint preventing disallowed operation, e.g. available Rulesets, branch protection, required checks/signatures or gated publication | Verified settings, permission/capability, authorized scope, effect and monitoring/failure evidence, equally valid alternative where permitted | No feature assumed available, no automatic configuration or enforcement activation |

Potential mechanisms include documented review, local verification, central evidence, GitHub Actions, Rulesets/branch protection, required review and checks, scoped signatures and release controls. These are design examples, not current product-capability claims. Do not mandate a plan feature, local CI, LICENSE, SECURITY.md, CODEOWNERS, universal signed working commits or a particular authentication device. Selected protected signature boundaries (D-GOV-031) and documented review/approval apply regardless of mechanism. D-GOV-047 Option B is a proposed proportionate refinement of existing platform-neutral constraints.

OP-CE-007 SELECT identifies criterion and tier, checks mechanism capability and actual target scope/effect, assesses equivalent evidence and authority, then records ready/conditional/unavailable/prohibited. DER-CE-006 requires verified equivalence and compatible owning baseline. Unavailable original feature remains unavailable even if a separately evaluated alternative passes. A manual or equivalent evidence route may satisfy the obligation only when the owning criterion and authority permit; never bypass a required approval. Scope/availability UNKNOWN => no mechanism readiness. Evidence record is EVID-CE-009, not actual configuration.

## 2. Maturity and global activation lock

The maturity model is proposed under D-GOV-048 Option B, separate from the four tiers and separate from repository class/lifecycle. Actual global ENFORCING MODE remains DISABLED, and no maturity change is authorized by Stage 4.3.7.

| Maturity | Entry/exit conditions and purpose | Decision/evidence | Restrictions |
| --- | --- | --- | --- |
| DESIGN ONLY / DISABLED | Analytical model; no setting or enforcement change. Proposed next step scoped OBSERVATION after explicit authorization. | Design and limitations only | Actual state at this stage; no routine block/activation |
| OBSERVATION | Authorized scope, non-blocking evidence collection, criteria and ownership. Exit to advisory with assessment of evidence gaps and readiness. | Scoped decision, attributable results, limitations | Readiness cannot grant control-changing authority |
| ADVISORY | Authorized non-blocking feedback and review; exit to pilot only after readiness, impact and rollback plans assessed. | Review outcomes and escalation plan | No hidden mandatory gate |
| PILOT | Explicit bounded scope and pilot approval; readiness, failure monitoring, rollback and verification. Exit toward mandatory only with verified pilot evidence and approved scope | Scoped pilot decision, actual outcome and review | No expansion by inference, no universal pilot duration |
| MANDATORY_AUTHORIZED | Applicable requirement, verified capability/equivalence, compatible baseline, scoped reviewed pilot evidence, explicit activation decision and global authorization | Separate preparation, approval, authorization, execution and postverification records | No activation with global mode DISABLED/UNKNOWN; not a new lifecycle state |
| SUSPENDED / recovery | Failure, overbreadth, invalid scope or authorized recovery; retain evidence and restore known safe authorized configuration; reassess before reactivation | Recovery authority and baseline, actual action and verification separate | Not automatic permissive bypass; no new authorization from recovery |

Each maturity change is a proposed, scope-bound transition with a recorded source and target. The allowed forward path is sequential; an approval for one edge cannot authorize another edge or a broader target.

| Source maturity | Target maturity | Eligibility and required evidence | Approval/authorization boundary |
| --- | --- | --- | --- |
| DESIGN_ONLY_DISABLED | OBSERVATION | Complete model, named scope/owner, criteria, evidence plan, capability and baseline compatibility | Separate approval and authorization for exact repository/control scope; still non-blocking |
| OBSERVATION | ADVISORY | Observation results, gaps, impact and review route assessed; preserve scope binding | New approval for this edge; no blocking behavior |
| ADVISORY | PILOT | Pilot scope, criteria, monitoring, impact, failure handling and rollback readiness verified | Explicit bounded pilot approval; execution remains separate |
| PILOT | MANDATORY_AUTHORIZED | Pilot evidence for the same scope/control set verified; pilot failure disposition resolved; applicable baseline and readiness confirmed | Fresh explicit approval and authorization for mandatory target; no generic `pilot_complete` flag or earlier approval suffices |
| OBSERVATION / ADVISORY / PILOT / MANDATORY_AUTHORIZED | SUSPENDED | Evidence of failure, unsafe scope, capability loss or authorized suspension trigger | Suspend only under applicable authority; retain state, scope and reason evidence |
| SUSPENDED | Previously authorized non-mandatory target | Cause reassessed, known safe configuration and scoped evidence verified | New authorization required; suspension itself grants no permission |
| SUSPENDED | PILOT or MANDATORY_AUTHORIZED | Fresh readiness, evidence and decision for the exact target; a prior pilot may be reused only if still verified and scope-identical | New approval and authorization; mandatory still requires eligible PILOT source and verified pilot evidence |

Direct transitions that skip a listed forward maturity are ineligible. Scope or control-set changes require a new assessment and approval. The mandatory path is not a transition from a generic disabled flag directly to mandatory. Every transition record distinguishes eligibility, approval, authorization, execution and postverification; future execution/verification is never an authorization precondition. A failed postverification returns the target to an unresolved/suspended disposition for authorized recovery. Actual global ENFORCING MODE remains DISABLED.

OP-CE-008 PREPARE checks DER-CE-007, including exact source/target edge, criterion, mechanism readiness, scope, evidence and rollback; mandatory target additionally requires source PILOT and verified pilot evidence for the identical scope/control set. APPROVE and AUTHORIZE are separate events; DER-CE-013 requires explicit approval for that exact scope and target, global mode EXPLICITLY_AUTHORIZED, valid authority and no prior execution. EXECUTE then records actual result; VERIFY records postverification. Neither actual execution nor successful postverification is an input to its own authorization. A failed implementation is not enforcement success. Do not represent a synthetic TRUE gate as actual approval. The stage instruction forbids every real activation, including observation or advisory setup.

OP-CE-009 recovery uses DER-CE-016; recorded authorized recovery authority, known compatible prior configuration and evidence plan. Authorization, execution and postverification are distinct. Recovery does not automatically disable independent controls, permit unauthorized work, or activate a new feature. Apply existing change/security/lifecycle authority, preserve evidence and escalate unresolved impact. Re-activation is a new bounded OP-CE-008 decision. No production recovery operation is performed.

## 3. Exception lifecycle and authority

REQ-GOV-0011 requires the control, reason, affected scope, accountable owner and approval evidence. Proposed D-GOV-049 adds explicit validity/effectiveness, review and closure conditions as design refinements (no universal days or numerical thresholds). Existing branch/lifecycle/security exceptions remain subject to their own approved constraints; do not introduce a universal exception for all controls. The model never permits waiver of a non-waivable prohibition. Scope-compatible exception can be reviewed where the owning baseline permits. Approval evidence is not technical capability, and an effective exception is not unconditional compliance.

| Phase / status | Required input or record | Authority / output | Invalid / unresolved disposition |
| --- | --- | --- | --- |
| REQUEST / PROPOSED | Exact control, reason, affected scope, accountable owner, risk/impact, compensating measure where applicable, proposed validity condition | ROLE-SAO-002 submits; attributable request EVID-CE-005 | Missing information -> incomplete request; no waiver |
| REVIEW / IN_REVIEW | Owning baseline eligibility, scope, constraints, justification, relevant review | Applicable reviewer; technical review alone confers no approval authority | PROHIBITED_BY_BASELINE cannot be approved; unknown remains unresolved |
| DECIDE / APPROVED or REJECTED | DER-CE-012 checks baseline eligibility and request completeness only. DER-CE-020 separately checks authority valid at decision time, actual approval and exact request/scope binding. | ROLE-SAO-001 or evidenced permitted delegate; accountable owner recorded; EVID-CE-006. ROLE-SAO-005 may provide technical review but is not approving authority by that role. | Reject or defer may be recorded independently of positive eligibility; approval cannot be inferred from request, ownership, reviewer or executor |
| ACTIVATE / ACTIVE | Existing approved decision, complete linked record, exact scope and effective validity, current authority and baseline compatibility | Record effective applicability; DER-CE-005 after active record exists | Approved but not effective => NOT_EFFECTIVE; cannot silently broaden scope |
| REVIEW / RENEW | Current risk, purpose, evidence, scope, validity and owning authority; material change/new conditions require appropriate new authorized decision | Review or bounded renewal record; no automatic continuation on UNKNOWN | Expired/revoked not active; new review cannot retroactively waive failure |
| EXPIRE / EXPIRED | Verified expiry condition reached | Record expiry and reassess original obligation; no continued authority | Unknown validity cannot prove current exception |
| REVOKE / REVOKED | Authorized revocation or owning constraint makes exception invalid | Record end of exception and linked affected scope | Never infer active from stale approval |
| CLOSE / CLOSED | Disposition, relevant reassessment, retained evidence, actual closure decision | Authorized closure record; distinguish closing exception from closing finding | Closure does not prove satisfied criterion; reassess separately |

The typed exception status contains NONE, PROPOSED, IN_REVIEW, APPROVED, ACTIVE, EXPIRED, REVOKED, REJECTED, CLOSED and UNKNOWN. EXCEPTION_APPLIES is an assessment disposition only. No exception is currently approved or active as a result of these documents. Non-waivable constraints include the protected taxonomy/naming boundaries, the archived-copy prohibition and owning authorization boundaries. If inability to comply is not an allowed exception, record an unresolved/confirmed finding and escalate rather than grant permission.

## 4. Findings, remediation and reassessment

Proposed D-GOV-050 Option B uses documented qualitative impact, evidence, accountable owner and justified review priority rather than unsupported universal scores or deadlines. Preserve distinctions between confirmed mandatory non-compliance, missing/insufficient evidence, a documented SHOULD departure (or review required), and assessment conflict. A missing resource with verified proof of absence may establish a failed criterion; missing proof about resource availability is insufficient evidence, not proof of absence.

| Operation phase | Criterion / record | Authority / output |
| --- | --- | --- |
| RECORD | Target, requirement, normative level, assessment result, evidence limitation, distinct finding type, linked exception disposition | Attributable finding; ROLE-SAO-002 accountable |
| TRIAGE | Actual impact on scope, consumers, obligations, security, lifecycle, recurrence and uncertainty; qualitative priority rationale | Owner routes security issues to ROLE-SAO-009 and escalates disputed ownership or policy conflicts to ROLE-SAO-001 |
| PROPOSE | Corrective action or evidence acquisition, accountable responsible person, expected evidence and review trigger | Proposed plan; no implicit approval |
| APPROVE | Applicable owning change/access/lifecycle authority and evidence; exact scope | Separate approval under existing baseline; not implied by plan or exception |
| EXECUTE | Approved scope and operation-specific authorization; actual evidence | Execution record only under existing authority; no CE-specific bypass |
| VERIFY | Actual linked corrective or evidence-gap resolution record and attributable verification | Verified/unverified result; failed effort stays unresolved |
| REASSESS | Re-run applicable criterion with new evidence and preserve previous result; confirmed failure requires verified satisfied criterion to resolve; evidence-gap closure requires resolved evidence gap, potentially a linked confirmed finding | Reassessment record; unresolved/recurring finding escalated; exception separately recorded |
| CLOSE | DER-CE-008; specific resolved finding and closure authority; retained reassessment evidence | Close only on verified resolution and authorized record; exception alone never sufficient |

Finding statuses OPEN, IN_REMEDIATION, AWAITING_REASSESSMENT and CLOSED are not repository lifecycle states. Failed/unverified corrective action or unknown authority cannot close a finding. For evidence gap resolution that discovers confirmed failure, the evidence-gap finding may close only if it is actually resolved, with an explicit linked confirmed finding kept open; this is not compliance. A departure from SHOULD is not treated as an unauthorized mandatory deviation. Do not make a discretionary MAY selection into a universal duty. Review timing and mitigation effectiveness remain unverified in actual repositories.

## 5. Required cross-model interfaces

- Stage 4.3.2 owns all approved class/state combinations and 22 transition records. CE never authorizes LC-TRANS-018, an unapproved state transition or ordinary archived change.
- Stage 4.3.3 owns resource conditions, including six core outcomes and explicit centrally inherited evidence. No universal file list, unverified local inheritance or unconditional obligation added.
- Stage 4.3.4 owns branch, review, approval, signature, integration, release and urgent change governance; D-GOV-030–034 remain unchanged, including conditional proportionate self-review and release activity-dependent SHOULD evidence.
- Stage 4.3.5 owns access, visibility, owner, authentication/secret responsibility, vulnerability route and security escalation. D-GOV-037–039 remain; no credential values, universal authentication mechanism or unverified reporting route.
- Stage 4.3.6 owns maintenance and dependency activity, suspension, retirement, cancellation and archive/reactivation. Evidence of nonexecuted or unresolved update disposition is not proof of execution or completion.
- HL-STD-004 owns naming, identifiers, Topics and classes. Stages 4.5–4.8 own detailed documentation, terminology, metadata/versioning, review/publication and consistency interfaces; no new detailed rules.
- Preserve the Stage 4.3.4 outstanding integration observations for Stage 4.3.8. The local scope/authority and final cross-model reconciliation must be verified there; no observation closure claimed here.

For Stage 4.3.3 resource interfaces, `CENTRALLY SATISFIED` is supported only by an explicit assignment/reference with matching resource identity and applicable version, verified provenance, accountable owner, discoverability where required, target/outcome scope and verification. A local representation can satisfy an outcome when the owning criterion permits it. A local override is accepted only when authorized and evidences the same outcome, provenance and approval. `EXPLICIT_UNVERIFIED`, no assignment, mismatched identity/version, `UNAUTHORIZED` override, missing evidence and UNKNOWN remain distinct unresolved or unsatisfied conditions according to the verified owning criterion; resource placement alone is never satisfaction. Do not infer universal central assignment or a specific GitHub capability. These distinctions consume RULE-RES-007/008 without redefining their semantics.

For evidence and corrective action, each record binds one exact target, requirement/criterion, control and phase. A verification or approval record is reusable only when its subject and scope match the current decision. Finding closure binds corrective evidence to the same finding and reassessment; otherwise closure is blocked. Approval, authorization, execution and postverification remain separate attributed events, and no future event is a prerequisite to authorize the operation that will create it.

All statements are proposed analytical design within the approved baseline; no platform configuration, access, permission, actual exception, risk acceptance or enforcing action is performed.
