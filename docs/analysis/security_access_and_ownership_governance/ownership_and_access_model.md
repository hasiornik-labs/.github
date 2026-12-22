# HASIORNIK LABS — Stage 4.3.5

## Ownership and Access Model — Design Revision 02

| Field | Value |
|---|---|
| Status | CLOSED — APPROVED DESIGN BASELINE — REVISION 02 |
| Mode | ANALYSIS & DESIGN ONLY |
| Enforcement | DISABLED |
| Normative basis | REQ-GOV-0005, 0006, 0008, 0011, 0013, 0019, 0020, 0024, 0030, 0031; D-GOV-017, 018, 019, 030 |

## 1. Design boundary

This document defines conceptual ownership, accountability, visibility and
access interfaces. It does not assign a real person, permission, team,
membership, token, platform setting or ownership transfer. A conceptual role
is not an actual permission, and a technical permission is not governance
authorization. One person MAY hold several roles where the evidence keeps each
decision distinct. No mandatory separation of duties is imposed on owner-only
projects.

The seven approved repository classes and lifecycle states from Stage 4.3.2
remain authoritative. `PROPOSED_INTENT` is not a technical repository;
`ARCHIVED` preserves accountability and evidence; `CLS-007` archival copies
cannot be reactivated in place.

## 2. Authoritative role registry

| Role ID | Role | Purpose and responsibility | Accountability / decision scope | Boundaries and delegation | Evidence / transfer / escalation |
|---|---|---|---|---|---|
| ROLE-SAO-001 | Organization governance authority | Owns organization-wide governance interfaces and exceptions | Decides policy-level exceptions and disputed accountability | Does not receive routine technical permissions by this definition; delegation must be recorded | decision, exception and escalation record; successor must be named |
| ROLE-SAO-002 | Accountable repository owner | Owns repository purpose, class, lifecycle, visibility and material decisions | Accountable for repository governance and owner evidence | Cannot infer ownership from creation, commits, admin permission or CODEOWNERS | ownership record; transfer requires accepting owner and approval evidence |
| ROLE-SAO-003 | Delegated maintainer | Performs bounded operational maintenance | Accountable only for delegated scope and evidence | Delegation has explicit scope, duration/condition and revocation path; does not transfer ownership | delegation record, work evidence; escalate outside scope |
| ROLE-SAO-004 | Contributor | Proposes or performs an authorized change | Accountable for supplied change evidence | Cannot approve own material operation solely by authorship | identity, scope and contribution record; escalate access or security concern |
| ROLE-SAO-005 | Technical reviewer | Assesses technical impact and verification evidence | Accountable for review opinion, not ownership or approval | May be omitted for proportionate low-impact self-review only when D-GOV-030 conditions are recorded | review record; escalate uncertainty or conflict |
| ROLE-SAO-006 | Approving authority | Makes the applicable governance approval decision | Accountable for approval within delegated authority | Approval does not imply integration, publication or security ownership | approval and authority evidence; escalate beyond scope |
| ROLE-SAO-007 | Integration role | Verifies source/target and records integration | Accountable for integration authorization and result record | Technical capability does not itself authorize the operation | authorization, resulting reference and post-verification evidence |
| ROLE-SAO-008 | Release owner | Owns release decision where actual release activity exists | Accountable for release evidence and publication decision | Does not create release obligations for non-release repositories | candidate, approval and publication evidence |
| ROLE-SAO-009 | Security responsibility owner | Owns security applicability, reporting and incident interfaces | Accountable for security decision routing and non-secret evidence | Does not automatically administer access or approve all changes | security assessment and incident records; escalate to governance authority |
| ROLE-SAO-010 | Credential / secret custodian | Owns credential and secret lifecycle interface | Accountable for storage, scope, rotation/revocation responsibility and exposure routing | Never exposes values in governance records; does not replace authentication or approval | non-secret identifier, custody and revocation evidence |
| ROLE-SAO-011 | Access administrator | Provisions, changes or revokes access through an approved interface | Accountable for execution evidence, not policy authorization | Must act only on authorized scope; cannot infer owner approval from a request | request, authorization, provisioning and verification evidence |
| ROLE-SAO-012 | External collaborator | Contributes under explicit bounded collaboration | Accountable for contribution and confidentiality within scope | No administrative or ownership authority is implied | identity, scope, authorization and revocation evidence |

## 3. Ownership and accountability rules

| Rule ID | Rule |
|---|---|
| RULE-SAO-101 | Every existing governed repository MUST satisfy the accountable-ownership obligation. `CONFIRMED` ownership with valid evidence satisfies it; `MISSING`, `DISPUTED` and `UNKNOWN` remain applicable but unsatisfied states and require governance escalation. Revision 02 renumbers the original Revision 01 RULE-SAO-001. |
| RULE-SAO-102 | Owner status MUST be supported by an ownership decision record; repository creation, commit authorship, administrative permission, CODEOWNERS membership and maintenance activity are insufficient alone. Supersedes Revision 01 RULE-SAO-002. |
| RULE-SAO-103 | A delegated maintainer MAY act only within recorded scope and does not become the accountable owner. Supersedes Revision 01 RULE-SAO-003. |
| RULE-SAO-104 | Governance authority, technical capability, actual permission and operation authorization are separate facts. Supersedes Revision 01 RULE-SAO-004. |
| RULE-SAO-105 | Missing, disputed or unavailable ownership blocks material visibility, access, transfer, retirement and security decisions until a scoped recovery authority resolves the state; low-risk evidence preservation and security escalation MAY continue. Supersedes Revision 01 RULE-SAO-005. |
| RULE-SAO-106 | Role multiplicity is allowed for proportionate owner-only projects, but the evidence for review, approval, access execution and security responsibility remains distinct. Supersedes Revision 01 RULE-SAO-006. |
| RULE-SAO-107 | Ownership transfer requires current-owner, proposed-owner, acceptance, authority, access-reassessment and continuity evidence; transfer state is separate from current ownership status. Supersedes Revision 01 RULE-SAO-007. |
| RULE-SAO-108 | External collaboration requires bounded scope and revocable authorization; external status does not by itself grant administrative access. Supersedes Revision 01 RULE-SAO-008. |
| RULE-SAO-109 | Visibility increase, especially private-to-public, is a material governance decision and cannot be treated as ordinary branch or release activity. Supersedes Revision 01 RULE-SAO-009. |
| RULE-SAO-110 | Access MUST be provisioned only after need, scope, identity responsibility and valid explicit authorization are evidenced; emergency access requires explicit scope and follow-up review. Supersedes Revision 01 RULE-SAO-010. |
| RULE-SAO-111 | Access suspension or revocation is applicable when authorization ends, scope changes, ownership changes or departure is confirmed; the operation does not require revocation to have already occurred. Supersedes Revision 01 RULE-SAO-011. |

## 4. Ownership transfer and visibility decision model

Current ownership is represented by `ownership_status` and is limited to
`CONFIRMED`, `MISSING`, `DISPUTED`, `UNKNOWN` or `NOT_APPLICABLE`. Transfer is
represented separately by `ownership_transfer_state`:
`NONE`, `REQUESTED`, `IN_REVIEW`, `AUTHORIZED`, `EXECUTED`, `VERIFIED`,
`REJECTED` or `UNKNOWN`. The proposed receiving owner, receiving acceptance,
outgoing-owner availability and approving authority are separate inputs.
`DER-SAO-002` evaluates current ownership only; `DER-SAO-011` evaluates
transfer eligibility. Therefore `TRANSFER_PENDING` is never a value of
`ownership_status` and cannot contradict confirmed current ownership.

A transfer sequence is: request → current-owner / recovery assessment →
receiving-owner acceptance → approval → access reassessment → execution →
post-transfer verification. If the owner is missing or unavailable, governance
authority may authorize a recovery path; the operation does not require an
unavailable owner to approve its own recovery. Routine unrestricted access is
not granted during recovery.

The permitted conceptual values are `PUBLIC`, `PRIVATE`, `INTERNAL`, `UNKNOWN`
and `NOT_APPLICABLE`. `INTERNAL` is a model value only; its availability on a
current GitHub plan is `NOT_VERIFIED`. The owner records repository identity,
purpose, class, lifecycle, audience, sensitivity, distribution restrictions,
dependency/third-party considerations, security assessment and proposed
visibility. The approving authority is required for a visibility increase,
private-to-public change, restriction affecting collaborators, or disputed
state. An archived repository retains its recorded visibility and evidence;
new publication is governed by lifecycle and release rules.

Unknown visibility blocks a material visibility or access decision. A known
no-match is `NOT_APPLICABLE`, not permission. Legal and licensing questions
remain interfaces to their owning policy and are not resolved here.

## 5. Access lifecycle

The platform-neutral lifecycle is: need identification → scope definition →
identity verification responsibility → request → review and authorization →
provisioning interface → access verification → event-triggered reassessment →
modification → suspension/revocation → evidence retention. Least privilege,
delegation, temporary access, automation identities, role change, departure,
ownership transfer and exception expiry are applicability factors, not assumed
platform features. The design does not prescribe review frequency or expiry
duration.

## 6. Downstream interfaces

Authentication and secret responsibility are defined in the security model;
security operations remain Stage 4.3.5 design interfaces; detailed maintenance,
retirement and archival operations remain Stage 4.3.6; control implementation
remains Stage 4.3.7. Stage 4.3.4 review, approval, integration, signature and
urgent-change semantics remain consumed inputs. The known Stage 4.3.4
observations are recorded in the report and are not silently corrected here.
