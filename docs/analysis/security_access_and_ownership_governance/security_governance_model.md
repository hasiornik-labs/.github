# HASIORNIK LABS — Stage 4.3.5

## Security Governance Model — Design Revision 02

| Field | Value |
|---|---|
| Status | CLOSED — APPROVED DESIGN BASELINE — REVISION 02 |
| Mode | ANALYSIS & DESIGN ONLY |
| Enforcement | DISABLED |
| Normative basis | REQ-GOV-0015, 0016, 0019, 0020, 0021, 0024, 0030; D-GOV-018, 031, 034, 037, 038, 039 |

This is a platform-neutral analytical model. It defines responsibility and
evidence interfaces for authentication, credentials, secrets, vulnerability
reporting, incidents and lifecycle-aware security. It does not inspect or
create credentials, tokens, private keys, secrets, users, permissions,
SECURITY.md files, GitHub settings, scanning, workflows or enforcement.

## 1. Authoritative registries

### 1.1 Control registry

| Control ID | Control outcome | Applicability / evidence interface | Tier boundary |
|---|---|---|---|
| CTRL-SAO-001 | Ownership and security responsibility record | owner, current owner status and security owner evidence | manual/checklist |
| CTRL-SAO-002 | Visibility and distribution assessment | purpose, audience, sensitivity and approval evidence | manual/checklist |
| CTRL-SAO-003 | Access need and least-privilege scope | request, identity, capability and bounded scope | manual/checklist/automated candidate |
| CTRL-SAO-004 | Access lifecycle evidence | authorization, provisioning, verification and revocation events | manual/checklist |
| CTRL-SAO-005 | Authentication responsibility | accountable role for applicable authentication controls | manual/checklist |
| CTRL-SAO-006 | Credential lifecycle responsibility | category, custodian, scope, rotation and revocation evidence | manual/checklist |
| CTRL-SAO-007 | Secret handling responsibility | storage interface, use/disclosure boundary and exposure route | manual/checklist/technical candidate |
| CTRL-SAO-008 | Security reporting route | discoverability, scope, responsible role, provenance and validity | manual/checklist |
| CTRL-SAO-009 | Incident and vulnerability handling | receipt, assessment, assignment, remediation and verification | manual/checklist/automated candidate |
| CTRL-SAO-010 | Lifecycle security continuity | responsibility and evidence across approved lifecycle states | manual/checklist |
| CTRL-SAO-011 | Exception and conflict evidence | scope, authority, condition, expiry and conflict record | manual/checklist |
| CTRL-SAO-012 | Protected-resource change interface | Stage 4.3.4 review, approval, signature and urgent-change interface | consumed interface |

### 1.2 Canonical operation registry

| Operation ID | Canonical operation name |
|---|---|
| OP-SAO-001 | ownership_assessment |
| OP-SAO-002 | visibility_assessment |
| OP-SAO-003 | access_request |
| OP-SAO-004 | access_provisioning |
| OP-SAO-005 | access_reassessment |
| OP-SAO-006 | access_revocation |
| OP-SAO-007 | ownership_transfer |
| OP-SAO-008 | authentication_responsibility |
| OP-SAO-009 | credential_lifecycle |
| OP-SAO-010 | secret_exposure_assessment |
| OP-SAO-011 | security_report_handling |
| OP-SAO-012 | security_incident_response |
| OP-SAO-013 | security_change_authorization |
| OP-SAO-014 | lifecycle_security_assessment |
| OP-SAO-015 | security_evidence_preservation |
| OP-SAO-016 | exception_evaluation |
| OP-SAO-017 | external_collaboration |
| OP-SAO-018 | emergency_access |

### 1.3 Typed input registry

| Input | Permitted values | Evidence | UNKNOWN / NOT_APPLICABLE semantics |
|---|---|---|---|
| repository_existence | EXISTING; PROPOSED_INTENT; UNKNOWN | inventory or intent record | unknown blocks physical obligation; intent has no technical control |
| repository_class | CLS-001…CLS-007; UNKNOWN | Stage 4.3.2 classification | unknown blocks class-dependent evaluation |
| lifecycle_state | DEVELOPMENT; ACTIVE; LIMITED-MAINTENANCE; SUSPENDED; RETIRING; ARCHIVED; PROPOSED_INTENT; UNKNOWN | lifecycle record | unknown blocks state-dependent authorization |
| visibility | PUBLIC; PRIVATE; INTERNAL; UNKNOWN; NOT_APPLICABLE | verified platform/owner evidence | INTERNAL availability is NOT_VERIFIED; unknown blocks material change |
| requested_visibility | PUBLIC; PRIVATE; INTERNAL; NONE; UNKNOWN | visibility request | NONE means no change; unknown blocks decision |
| ownership_status | CONFIRMED; MISSING; DISPUTED; UNKNOWN; NOT_APPLICABLE | current ownership record | missing/disputed/unknown is unsatisfied, not compliance |
| ownership_transfer_state | NONE; REQUESTED; IN_REVIEW; AUTHORIZED; EXECUTED; VERIFIED; REJECTED; UNKNOWN | transfer record | unknown blocks transfer; NONE means no transfer |
| proposed_receiving_owner | PRESENT; ABSENT; UNKNOWN; NOT_APPLICABLE | transfer record | absent/unknown blocks transfer eligibility |
| receiving_owner_acceptance | ACCEPTED; PENDING; REJECTED; UNKNOWN; NOT_APPLICABLE | receiving-owner record | pending/rejected/unknown blocks transfer |
| outgoing_owner_availability | AVAILABLE; UNAVAILABLE; NOT_APPLICABLE; UNKNOWN | recovery evidence | unavailable selects escalation, not routine permission |
| contribution_model | OWNER_ONLY; MULTI_PERSON_INTERNAL; EXTERNAL; AUTOMATION; UNKNOWN | collaboration record | unknown blocks access path |
| operation_id | OP-SAO-001…018; UNKNOWN | operation record and name mapping | unknown cannot be evaluated |
| accountable_role | ROLE-SAO-001…012; NONE; UNKNOWN | role assignment | none/unknown blocks required authority |
| requested_capability | READ_PUBLIC; READ_GRANTED; CONTRIBUTE; MAINTAIN; REVIEW; APPROVE; INTEGRATE; PUBLISH_RELEASE; ADMINISTER_SETTINGS; MANAGE_ACCESS; SECURITY_ADMINISTRATION; TRANSFER_OWNERSHIP; ARCHIVE_RETIRE; NONE; UNKNOWN | requested capability record | unknown blocks capability assessment; READ_PUBLIC is visibility-based |
| access_phase | NEED_IDENTIFIED; REQUESTED; IDENTITY_ASSESSED; SCOPE_ASSESSED; ELIGIBILITY_EVALUATED; AUTHORIZATION_DECIDED; PROVISIONED; VERIFIED; IN_USE; REASSESSED; SUSPENSION_REQUESTED; SUSPENDED; REVOCATION_REQUESTED; REVOKED; REVOCATION_VERIFIED; EVIDENCE_RETAINED; UNKNOWN | ordered access event record | unknown blocks phase conclusion |
| authorized_scope | NONE; DECLARED; OUTSIDE_SCOPE; UNKNOWN | request/delegation record | outside or unknown blocks execution |
| authorization_status | NONE; REQUESTED; ELIGIBLE; AUTHORIZED; DENIED; UNKNOWN | authorization decision | unknown/pending blocks execution |
| authorization_validity | NONE; VALID; EXPIRED; REVOKED; UNKNOWN | authorization validity record | expired/revoked/unknown blocks execution |
| authorization_scope | NONE; DECLARED; OUTSIDE_SCOPE; UNKNOWN | capability scope record | outside or unknown blocks execution |
| access_lifecycle_status | NONE; REQUESTED; AUTHORIZED; PROVISIONED; IN_USE; SUSPENDED; REVOKED; UNKNOWN | current access state | one current state only; it does not combine events |
| provisioning_status | NOT_REQUESTED; PROVISIONED; VERIFIED; SUSPENDED; REVOKED; UNKNOWN | provisioning result | unknown blocks post-operation conclusion |
| revocation_status | NOT_APPLICABLE; REQUESTED; EXECUTED; VERIFIED; UNKNOWN | revocation record | unknown blocks revocation closure |
| role_change_or_event | TRUE; FALSE; UNKNOWN | role/lifecycle event record | unknown blocks reassessment conclusion |
| departure_status | NONE; CONFIRMED; UNKNOWN | collaborator event evidence | unknown blocks departure conclusion |
| approval_status | APPROVED; PENDING; REJECTED; UNKNOWN; NOT_APPLICABLE | approval record | unknown blocks mandatory approval |
| exception_status | NONE; PROPOSED; APPROVED; REJECTED; EXPIRED; UNKNOWN | exception record | unknown blocks exception-dependent authorization |
| credential_category | HUMAN_ACCOUNT; SSH_KEY; SIGNING_KEY; ACCESS_TOKEN; APPLICATION; AUTOMATION; NONE; UNKNOWN | non-secret inventory | unknown blocks credential decision |
| secret_applicability | REQUIRED; NOT_REQUIRED; UNKNOWN | sensitivity/operation assessment | unknown blocks secret obligation |
| security_reporting_status | LOCAL_VERIFIED; CENTRAL_VERIFIED; CENTRAL_UNVERIFIED; ABSENT; UNKNOWN | route reference and validity | FALSE satisfaction does not remove mandatory applicability |
| incident_state | NONE; SUSPECTED_EXPOSURE; CONFIRMED_EXPOSURE; VULNERABILITY_OPEN; CONTAINMENT; REMEDIATION; VERIFIED_CLOSED; UNKNOWN | incident record without secrets | unknown blocks closure |
| identity_verification | VERIFIED; NOT_VERIFIED; NOT_APPLICABLE; UNKNOWN | identity evidence reference | unknown blocks access authorization |
| evidence_status | COMPLETE; PARTIAL; MISSING; CONFLICTING; UNKNOWN | decision/evidence record | partial/missing/conflicting cannot satisfy mandatory obligation |

## 2. Logical semantics and validity

Conditions use typed expressions. `=` is equality; `!=` is inequality; `IN {a|b}`
is set membership; `AND`, `OR` and `NOT` have their ordinary Boolean meaning;
parentheses group expressions. Semicolon-separated values in a domain are
membership alternatives, never implicit conjunction. For example,
`authorization_validity IN {EXPIRED|REVOKED} OR departure_status=CONFIRMED`
does not require an already revoked assignment before departure reassessment.

Invalid configuration is evaluated before authorization: a proposed intent
cannot have an existing-only access execution; an archived copy cannot have
in-place reactivation; a transfer cannot have `ownership_transfer_state=NONE`
and `receiving_owner_acceptance=ACCEPTED`; and an operation outside its class
or lifecycle group is invalid or prohibited. `UNKNOWN` is distinct from
`FALSE` and `NOT_APPLICABLE`. A known no-match never grants authorization.

Precedence is: invalid configuration → explicit prohibition → mandatory
applicability → unsatisfied mandatory evidence → conflict → valid authority
and eligibility → explicit authorization → execution → post-operation
verification. A control may be applicable while its evidence is FALSE. A
matching rule identifies an obligation, not permission.

Approved group mappings are `G-ALL-CLASS = CLS-001…CLS-007`,
`G-PRIMARY = CLS-001…CLS-005`, `G-ARCHIVED-ORIGINAL = CLS-006`,
`G-ARCHIVAL-COPY = CLS-007`, and `EXISTING_STATES = DEVELOPMENT, ACTIVE,
LIMITED-MAINTENANCE, SUSPENDED, RETIRING, ARCHIVED`. `PROPOSED_INTENT` is not
in `EXISTING_STATES`. These groups are references to Stage 4.3.2, not new
classes or lifecycle states.

## 3. Derived predicates

| Predicate ID | Definition |
|---|---|
| DER-SAO-001 | ownership_confirmed: TRUE only for ownership_status=CONFIRMED; FALSE for MISSING/DISPUTED; UNKNOWN otherwise |
| DER-SAO-002 | material_authority: TRUE only when current ownership is confirmed and accountable role is recorded; FALSE for missing/disputed/outside scope; UNKNOWN otherwise |
| DER-SAO-003 | visibility_decision_applicable: TRUE for requested change/reassessment; FALSE for PROPOSED_INTENT with no repository; UNKNOWN otherwise |
| DER-SAO-004 | access_scope_valid: TRUE for authorized_scope=DECLARED; FALSE for OUTSIDE_SCOPE; UNKNOWN otherwise |
| DER-SAO-005 | identity_valid: TRUE for VERIFIED; FALSE for NOT_VERIFIED; UNKNOWN otherwise |
| DER-SAO-006 | approval_complete: TRUE for APPROVED; FALSE for PENDING/REJECTED; UNKNOWN otherwise |
| DER-SAO-007 | reporting_route_usable: TRUE for LOCAL_VERIFIED/CENTRAL_VERIFIED; FALSE for ABSENT/CENTRAL_UNVERIFIED; UNKNOWN otherwise; applicability remains mandatory in all existing governed repositories |
| DER-SAO-008 | secret_response_required: TRUE for REQUIRED or exposure state; FALSE for NOT_REQUIRED with no exposure; UNKNOWN otherwise |
| DER-SAO-009 | lifecycle_security_applicable: TRUE for existing repositories in approved states; FALSE for PROPOSED_INTENT technical controls; UNKNOWN otherwise |
| DER-SAO-010 | evidence_satisfied: TRUE for COMPLETE; FALSE for MISSING/CONFLICTING; UNKNOWN for PARTIAL/UNKNOWN |
| DER-SAO-011 | transfer_eligible: TRUE only for current ownership CONFIRMED or authorized recovery, proposed owner PRESENT, acceptance ACCEPTED, transfer AUTHORIZED and authority valid; FALSE for incomplete/rejected; UNKNOWN otherwise |
| DER-SAO-012 | authority_valid: TRUE when accountable role is recorded, authorized_scope=DECLARED and approval_status=APPROVED; FALSE for NONE/OUTSIDE_SCOPE/REJECTED; UNKNOWN otherwise |
| DER-SAO-013 | ownership_recovery_authorized: TRUE when ownership is MISSING/DISPUTED/UNKNOWN or outgoing owner UNAVAILABLE, governance authority is recorded, recovery scope is DECLARED, exception is APPROVED and approval is APPROVED; FALSE when explicitly rejected; UNKNOWN otherwise |

## 4. Authoritative design-rule registry

Ownership rules are authoritative in `ownership_and_access_model.md` as
`RULE-SAO-101–111`. Security rules are authoritative here as
`RULE-SAO-201–215`. The original Revision 01 identifiers are preserved in
each supersession note and are not silently reused.

| Rule ID | Rule |
|---|---|
| RULE-SAO-201 | A matching control identifies an obligation and evidence interface; it never grants operation authorization. |
| RULE-SAO-202 | UNKNOWN is not FALSE or NOT_APPLICABLE; a mandatory unknown blocks authorization. |
| RULE-SAO-203 | A known no-match is NOT_APPLICABLE, never implicit permission. |
| RULE-SAO-204 | Explicit prohibition and mandatory controls precede conditional permission; an out-of-scope exception cannot override them. |
| RULE-SAO-205 | Conflicting applicable rules block authorization and require resolution evidence. |
| RULE-SAO-206 | Authorization eligibility, explicit authorization, execution and post-operation verification are separate events. |
| RULE-SAO-207 | Ownership, maintenance, permission, security responsibility and approval are distinct evidence dimensions. |
| RULE-SAO-208 | Authentication, authorization, identity verification, signature verification and approval are distinct facts. |
| RULE-SAO-209 | D-GOV-031 selected-boundary signatures remain applicable and never replace review, approval or ownership evidence. |
| RULE-SAO-210 | Exposure routes to non-secret incident evidence, containment, authorized remediation and verification; no secret value is recorded. |
| RULE-SAO-211 | Security reporting remains mandatory; ABSENT or CENTRAL_UNVERIFIED is unsatisfied, not NOT_APPLICABLE. |
| RULE-SAO-212 | Security changes consume Stage 4.3.4 review, approval, verification and urgent-change interfaces. |
| RULE-SAO-213 | Archived repositories retain accountability and evidence obligations; ordinary development and CLS-007 reactivation are prohibited. |
| RULE-SAO-214 | Unverified platform capabilities are marked NOT_VERIFIED/NOT_AVAILABLE; no paid feature is required. |
| RULE-SAO-215 | Proposed policy decisions and unresolved evidence keep affected conclusions conditional. |

## 5. Design-element registry

| Design element ID | Authoritative element |
|---|---|
| SAO-ELEM-001 | Repository existence, class and lifecycle applicability |
| SAO-ELEM-002 | Accountable ownership and delegated roles |
| SAO-ELEM-003 | Ownership transfer and recovery |
| SAO-ELEM-004 | Visibility decision and distribution assessment |
| SAO-ELEM-005 | Access capability, authorization and lifecycle |
| SAO-ELEM-006 | Authentication responsibility and mechanism selection |
| SAO-ELEM-007 | Credential custody and lifecycle |
| SAO-ELEM-008 | Secret applicability and exposure response |
| SAO-ELEM-009 | Security reporting route |
| SAO-ELEM-010 | Incident and vulnerability responsibility |
| SAO-ELEM-011 | Security-related change authorization |
| SAO-ELEM-012 | Evidence, exceptions and conflict semantics |
| SAO-ELEM-013 | Platform-neutral control tiers and downstream interfaces |

## 6. Capability and control relationships

Conceptual capabilities are `READ_PUBLIC`, `READ_GRANTED`, `CONTRIBUTE`,
`MAINTAIN`, `REVIEW`, `APPROVE`, `INTEGRATE`, `PUBLISH_RELEASE`,
`ADMINISTER_SETTINGS`, `MANAGE_ACCESS`, `SECURITY_ADMINISTRATION`,
`TRANSFER_OWNERSHIP` and `ARCHIVE_RETIRE`. They are not GitHub permission
mappings. Each capability requires applicable ownership, scope, authority,
authorization and evidence; provisioning and post-operation verification are
separate. `CTRL-SAO-001–012` are mapped to `GOV-SAO-001–026` by the matrix
`control_refs` field.

Authentication responsibility, credential custody, secret response and
reporting ownership are conceptual roles only. D-GOV-037 preserves
risk-based mechanism selection; D-GOV-038 names custody with owner oversight;
D-GOV-039 accepts either a verified local or verified central reporting route.
No actual mechanism, route, permission or secret operation is implemented.

Stage 4.3.4 review/approval/urgent-change interfaces remain consumed. Stage
4.3.6 owns maintenance, retirement and archival operations; Stage 4.3.7 owns
implementation/enforcement; Stage 4.3.8 owns reconciliation of the four known
Stage 4.3.4 observations.
