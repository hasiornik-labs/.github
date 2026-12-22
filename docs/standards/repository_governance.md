# HASIORNIK LABS

## Repository Governance Standard

| Field | Value |
|---|---|
| Document ID | HL-STD-003 |
| Target version | 1.0.0 |
| Draft revision | 01 |
| Document status | DRAFT — AWAITING REVIEW AND FORMAL ACCEPTANCE |
| Owner / governing authority | HASIORNIK LABS Organization Owner |
| Prepared | 2026-12-22 |
| Approval status | NOT APPROVED |
| Effective date | NOT EFFECTIVE — PENDING APPROVAL |
| Enforcement status | DISABLED |
| Primary language | English |

This document is a draft based on the approved Stage 4.3 design baseline. The baseline approves the design inputs; it does not approve or make this standard effective. Operational compliance has not been assessed by preparing this draft.

## 1. Purpose and scope

### 1.1 Purpose

This standard defines organization-level governance outcomes and responsibilities for repositories and shared repository resources. It establishes a mandatory governance core, conditions for additional obligations, decision authority, evidence expectations, permitted exception boundaries, and interfaces to the standards and models that own detailed semantics.

### 1.2 Governed population

When approved and effective, this standard applies to repositories created, owned, maintained, or formally governed by HASIORNIK LABS, including repositories that use shared organization resources. Repository existence, organizational control, owner, class, lifecycle, visibility, and applicable resource conditions must be established from evidence. A proposed repository intent is not treated as an existing repository.

The Organization Owner may define a bounded scope or an approved exception through the applicable authority process. No repository is declared compliant merely because it is present in an organization account or platform inventory.

### 1.3 Governance core and conditional obligations

Every in-scope existing repository has the six core resource outcomes in §7.1. Additional obligations apply only when their approved class, technology, visibility, lifecycle, release, dependency, consumer, or other owner-defined condition is satisfied. Unknown or missing applicability evidence does not establish non-applicability.

### 1.4 Exclusions and boundaries

This standard does not assign actual platform permissions, configure repositories, create workflows, implement controls, publish releases, approve an operational exception, or activate enforcement. It does not redefine HL-STD-004 names, identifiers, Topics, or classes. Detailed domain semantics remain with their approved owning models. A draft clause is not evidence that an operational control exists.

## 2. Normative terminology and references

### 2.1 Normative terms

The meanings of **MUST**, **MUST NOT**, **SHOULD**, **SHOULD NOT**, and **MAY** are those established by HL-STD-004. In this draft, MUST and MUST NOT express mandatory outcomes and prohibitions; SHOULD expresses a recommendation that may be departed from with a documented reason where the approved criterion calls for one; MAY identifies an optional choice. This draft does not define a separate meaning for SHOULD NOT and does not use it to create a requirement.

Normative strength is taken from the approved requirement and owning model. The same condition does not become mandatory merely because it appears in an example, a verification note, or an analytical model. Conditional requirements remain conditional, and MAY selection is not an obligation.

### 2.2 Governance terms

| Term | Meaning in this standard |
|---|---|
| Accountable ownership | Recorded responsibility for repository purpose and material governance decisions; it is not inferred from authorship, maintenance activity, administrative permission, or CODEOWNERS membership. |
| Delegated authority | A recorded, bounded capability to act for an approved purpose; delegation does not transfer repository ownership or expand the approving authority. |
| Technical permission | A capability provided by a tool or platform. It is not, by itself, governance approval or operation authorization. |
| Governance approval | A decision by the authority assigned to the applicable operation and supported by evidence of that authority. |
| Applicability | A result determined by the approved owner criterion for the subject and context. UNKNOWN, MISSING, NOT APPLICABLE, and FALSE remain distinct. |
| Evidence | A record bound to the requirement or control, repository or resource, scope, relevant time/version, source, owner, and limitation as applicable. |
| Exception | A separately proposed, eligible, approved, scoped, and—where required—activated disposition. Approval alone does not make an exception effective or prove compliance. |
| Compliance assessment | An evidence-based evaluation of an applicable owner criterion. It is separate from permission to perform an operation and from enforcement. |
| Enforcement maturity | A control mechanism state under the approved compliance model; it is not a repository lifecycle state. |

### 2.3 Authoritative references

HL-STD-004 v1.0.0 is the authority for repository naming, identifiers, Topics, and existing class taxonomy. The approved Stage 4.3.2 lifecycle model owns lifecycle states, transitions, and class/state coordination. Stage 4.3.3 owns resource outcomes and applicability; Stage 4.3.4 owns branch, change, review, integration, and release governance; Stage 4.3.5 owns access, ownership, and security responsibility; Stage 4.3.6 owns maintenance, dependency, retirement, and archive operations; Stage 4.3.7 owns compliance assessment, evidence, exceptions, and enforcement design. Stage 4.3.8 defines their integration boundaries.

The detailed provisions of Stages 4.5–4.8 remain planned. This standard identifies their interfaces but does not make their future detailed provisions effective.

### 2.4 Naming and classification boundary

Repository names, identifiers, Topics, and classes MUST follow HL-STD-004 where applicable. This standard MUST NOT establish a conflicting naming convention or a competing repository-class taxonomy. The seven existing classes are consumed by identifier and meaning from HL-STD-004; they are not restated as a new taxonomy here.

### 2.5 Platform neutrality

An organizational outcome MUST NOT depend exclusively on a particular GitHub plan feature. An approved outcome may use an owner-permitted local record, central reference, review record, or other verified equivalent. The evidence must establish that the chosen representation satisfies the owner criterion. No product capability is assumed by this standard.

## 3. Responsibilities and authority

### 3.1 Organization-level governance

The Organization Owner is the organization-level governing authority for this standard, policy-level exceptions, and resolution of disputed accountability within the authority assigned by the approved governance model. This clause does not assign an actual platform role or permission.

### 3.2 Repository owner and delegated maintainer

Each in-scope repository MUST have a recorded accountable repository owner. The owner is accountable for repository purpose, class and lifecycle evidence, material visibility decisions, maintenance responsibility, escalation, and the applicable repository governance record. A delegated maintainer MAY perform only the recorded maintenance scope and does not become the accountable owner.

Ownership MUST be supported by an ownership decision record. Creation, commit authorship, administrative permission, CODEOWNERS membership, or maintenance activity alone does not establish ownership. Missing, disputed, or unknown ownership does not remove an applicable obligation. It blocks material decisions until the approved recovery authority resolves the ownership state; low-risk evidence preservation and security escalation may continue under the owning model.

### 3.3 Review, approval, and integration

Technical review, governance approval, integration authorization, execution, and post-operation verification are distinct decisions or events. A technical reviewer provides a technical assessment and does not thereby become the approving authority. The approving authority is the role assigned by the applicable approved operation. The integration role verifies the authorized source and target and records the integration result; technical capability alone does not authorize integration.

The approved model permits role multiplicity where appropriate, including proportionate owner-only work. It does not permit evidence for one role or event to be silently treated as evidence for another. Self-review is allowed only under the documented, proportionate conditions in the approved change model.

### 3.4 Ownership transfer and recovery

An ownership transfer MUST preserve evidence of the current owner or approved recovery basis, proposed owner acceptance, approval authority, access reassessment, continuity, execution, and post-transfer verification. Transfer state is recorded separately from current ownership. A missing owner does not approve the transfer or make ownership not applicable.

### 3.5 Shared resources

An owner responsible for a shared resource retains the resource's source, scope, version, provenance, authority, and verification obligations. A consuming repository owner records an applicable reference and its relationship to the repository. Central placement or assignment alone does not prove that the resource satisfies a repository outcome.

## 4. Repository identity, inventory, and classification

### 4.1 Inventory and identity

The organization MUST maintain one inventory record for each repository within governance scope. The record MUST identify the repository, purpose and audience, accountable owner, visibility, applicable HL-STD-004 class, lifecycle state, and relevant decision/evidence references. A proposed repository intent is recorded separately until repository creation and onboarding establish an existing repository.

### 4.2 Classification

Each existing in-scope repository MUST map to one existing HL-STD-004 class. A class change requires an explicit, documented, authorized, and HL-STD-004-compatible classification decision with the previous class and decision history retained. Ordinary lifecycle transitions preserve class unless the approved transition expressly coordinates a class change.

| Existing class ID | Class identity consumed by this standard |
|---|---|
| CLS-001 | Production or normal product |
| CLS-002 | Dedicated experiment |
| CLS-003 | Proof of concept |
| CLS-004 | Template |
| CLS-005 | Library |
| CLS-006 | Archived original |
| CLS-007 | Separate archival copy |

These labels identify the existing HL-STD-004 classes and their approved Stage 4.3.2 lifecycle use; HL-STD-004 remains the taxonomy owner.

### 4.3 Repository intent and initialization

Repository intent records proposed purpose, owner candidate, and target class. They do not claim an existing repository, inventory completion, access, or lifecycle transition. Initial assignment of an existing repository records its observed identity and evidence. Direct initialization of an archived original as CLS-006/ARCHIVED or a separate archival copy as CLS-007/ARCHIVED is an initialization decision, not an LC-TRANS operation. Missing legacy evidence is recorded as missing; it is not fabricated.

### 4.4 Identity and lifecycle are separate

Repository class and lifecycle state are separate attributes. A platform archive flag alone is not an organizational lifecycle transition. The class/state pair and any transition must be valid under the Stage 4.3.2 model before class-dependent governance is assessed.

## 5. Visibility and access governance

### 5.1 Visibility decisions

A visibility decision MUST record the repository purpose, audience and distribution context, risk rationale, applicable owner, approving authority, and decision evidence. A visibility increase, especially private-to-public, is a material governance decision and is not ordinary branch or release activity. Unknown or disputed ownership, scope, or authority leaves the decision unresolved; it does not grant permission.

### 5.2 Access authorization and provisioning

Access MUST be provisioned only after need, identity, scope, responsible owner, and explicit valid authorization are evidenced. Provisioning is execution of an approved decision and is recorded separately from the request and approval. A technical permission or organization membership does not establish governance authorization. External collaboration is bounded and revocable; external status does not confer administrative or ownership authority.

### 5.3 Suspension, revocation, transfer, and recovery

Access suspension or revocation is considered when authorization ends, scope changes, ownership changes, or departure is confirmed. The governance assessment does not require the revocation to have already occurred. Emergency access, where permitted by the approved model, has explicit scope and follow-up review. Transfer and recovery use the evidence in §3.4; they do not grant unrestricted access while authority remains unresolved.

### 5.4 Security reporting and credentials

Each governed repository MUST identify a security-vulnerability reporting route and responsible role. A verified local route or verified central reference may satisfy the outcome where the owning criterion permits it. The route and responsible role remain required when an expected local representation is absent. Secret-handling responsibility and authentication responsibility are recorded for the applicable access model. Governance records MUST NOT contain secret values. This standard does not configure authentication or access controls.

## 6. Repository lifecycle governance

### 6.1 Approved states

The approved lifecycle model contains seven states. The terms below summarize their policy meaning; the owning model controls detailed semantics.

| State ID | State | Policy meaning |
|---|---|---|
| LC-STATE-001 | PROPOSED | Repository intent; no existing governed repository is asserted. |
| LC-STATE-002 | DEVELOPMENT | Creation or substantial change under an existing repository record. |
| LC-STATE-003 | ACTIVE | Supported operational or reusable repository. |
| LC-STATE-004 | LIMITED-MAINTENANCE | Support is restricted to a recorded maintenance, compatibility, or consumer scope. |
| LC-STATE-005 | SUSPENDED | Temporarily inactive with owner, evidence, preservation, and review point retained. |
| LC-STATE-006 | RETIRING | Approved pre-archive disposition stage; final archive has not occurred. |
| LC-STATE-007 | ARCHIVED | Inactive retained repository or evidence-preserving archival copy. |

### 6.2 Canonical transitions

Only the following Stage 4.3.2 transitions are recognized. An unlisted transition is not permitted. “Conditional” means the stated owner criteria, authority, and evidence must be met; it does not mean automatic permission.

| Transition | Source → target | Disposition and decision authority / essential condition | Required evidence |
|---|---|---|---|
| LC-TRANS-001 | PROPOSED → DEVELOPMENT | Allowed; repository owner records inventory, class, and development intent. | Owner decision and onboarding record. |
| LC-TRANS-002 | DEVELOPMENT → ACTIVE | Conditional; owner confirms operational scope, review, and maintenance responsibility. | Owner decision, review, and applicable release evidence. |
| LC-TRANS-003 | ACTIVE → LIMITED-MAINTENANCE | Conditional; owner records reduced scope, reason, obligations, and review point. | Limitation decision, scope, and obligation review. |
| LC-TRANS-004 | LIMITED-MAINTENANCE → ACTIVE | Conditional; owner confirms restored support scope, capacity, and review obligations. | Resumption decision and support evidence. |
| LC-TRANS-005 | LIMITED-MAINTENANCE → SUSPENDED | Conditional; owner records inactivity, preservation, and review point; obligations remain. | Suspension decision, preservation record, and review point. |
| LC-TRANS-006 | SUSPENDED → LIMITED-MAINTENANCE | Conditional; owner confirms scope remains necessary and obligations are understood. | Resumption decision, scope, and obligation review. |
| LC-TRANS-007 | DEVELOPMENT → SUSPENDED | Conditional; owner records inactivity, preservation, and review point. | Suspension decision, preservation record, and review point. |
| LC-TRANS-008 | SUSPENDED → DEVELOPMENT | Conditional; owner confirms intent, inventory, ownership, and class evidence. | Resumption decision and owner/class evidence. |
| LC-TRANS-009 | SUSPENDED → ACTIVE | Conditional; owner confirms operational scope, capacity, and review evidence. | Resumption decision, support evidence, and review record. |
| LC-TRANS-010 | PROPOSED → RETIRING | Prohibited; unassigned intent cannot bypass onboarding. | Not applicable; ordinary approval cannot override the prohibition. |
| LC-TRANS-011 | DEVELOPMENT → RETIRING | Conditional; governance authority approves rationale, obligations, disposition, and evidence. | Owner decision, approval, obligation review, successor/disposition, and retained evidence. |
| LC-TRANS-012 | ACTIVE → RETIRING | Conditional; governance authority approves retirement criteria and disposition; consumer/release obligations are resolved or assigned. | Owner decision, approval, obligation review, successor/disposition, and retained evidence. |
| LC-TRANS-013 | LIMITED-MAINTENANCE → RETIRING | Conditional; governance authority approves rationale, obligations, disposition, and evidence; limited-maintenance evidence is not retirement evidence. | Owner decision, approval, boundary review, successor/disposition, and retained evidence. |
| LC-TRANS-014 | SUSPENDED → RETIRING | Conditional; governance authority records why resumption is not selected and approves disposition. | Owner decision, suspension review, approval, successor/disposition, and retained evidence. |
| LC-TRANS-015 | RETIRING → ARCHIVED | Conditional; governance authority approves final disposition and coordinated class change to CLS-006, preserving history, provenance, and integrity. A platform archive flag alone is insufficient. | Retirement approval, disposition, retained history, provenance, and integrity. |
| LC-TRANS-016 | RETIRING → ACTIVE | Conditional cancellation before archive; authority approves and prior/current ACTIVE criteria, scope, and obligations are evidenced. | Cancellation decision and approval, prior state, scope, and obligation review. |
| LC-TRANS-017 | ARCHIVED original → DEVELOPMENT | Conditional exceptional reactivation; governance authority approves an exception, active purpose, owner, prior class, provenance, and explicit CLS-001–CLS-005 target. | Exception approval, archive evidence, provenance, and target-class decision. |
| LC-TRANS-018 | ARCHIVED copy (CLS-007) → DEVELOPMENT | Prohibited; an archival copy cannot be reactivated in place. A separate governed repository is required for development. | Not applicable; ordinary approval cannot override the prohibition. |
| LC-TRANS-019 | ACTIVE → SUSPENDED | Conditional; owner records rationale, preservation actions, and review point; no release or destructive cleanup follows by implication. | Suspension decision, preservation record, and review point. |
| LC-TRANS-020 | RETIRING → DEVELOPMENT | Conditional cancellation before archive; authority approves and prior/current DEVELOPMENT intent and obligations are evidenced. | Cancellation decision and approval, prior state, intent, and obligations review. |
| LC-TRANS-021 | RETIRING → LIMITED-MAINTENANCE | Conditional cancellation before archive; authority approves and prior/current limited scope and obligations are evidenced. | Cancellation decision and approval, prior scope, boundary, and obligations review. |
| LC-TRANS-022 | RETIRING → SUSPENDED | Conditional cancellation before archive; authority approves and prior/current suspension and preservation evidence are recorded. | Cancellation decision and approval, prior state, preservation, and obligations review. |

### 6.3 Transition authority and evidence

Each transition MUST identify its accountable decision authority and required evidence. Ordinary owner-authorized transitions remain distinct from transitions requiring governance-authority approval. Proposal, approval, authorization to execute, execution, and post-transition verification are separate records where the owning model requires them. Class and state are checked independently and as a valid pair.

### 6.4 Retirement cancellation and archive initialization

LC-TRANS-016 and LC-TRANS-020–022 cancel retirement only before final archive and only to their specified targets. History and the evidence supporting the prior or current target state remain. They are not valid after archive. A directly initialized archived original or copy has no transition ID; it must carry the appropriate class, state, identity, provenance, integrity, and available evidence.

## 7. Required repository resources

### 7.1 Mandatory core outcomes

Every in-scope existing repository MUST provide these six outcomes. A permitted local record or central reference may provide an outcome when the owning criterion allows it; six identical local files are not required.

| Core outcome | Required information or result |
|---|---|
| Repository identity and inventory | Stable repository identity and inventory linkage. |
| Purpose and audience | Understandable purpose, intended consumers, and scope. |
| Accountable owner | Identified owner and escalation interface, distinct from an optional reviewer. |
| Classification and lifecycle | One approved class and one valid state with decision provenance. |
| Compliance evidence | Discoverable evidence type, location/reference, owner, status, and limitation where applicable. |
| Security reporting route | Identifiable vulnerability reporting route and responsible role. |

### 7.2 Conditional resources

Conditional resources MUST have an explicit owner-defined applicability condition based on relevant class, technology, visibility, lifecycle, release activity, dependency use, consumer impact, or other approved criterion. Applicability and resource satisfaction are evaluated separately. For a conditional MUST, a verified false condition can establish NOT APPLICABLE; missing, unknown, or conflicting facts cannot. SHOULD and MAY retain their approved strength.

### 7.3 Resource representation and central references

The approved resource model governs README, LICENSE, SECURITY, CONTRIBUTING, CODEOWNERS, release, compatibility, and other resource interfaces. This standard creates no unconditional requirement for any identical local file. It selects no concrete license and assumes no platform inheritance behavior.

A central resource satisfies an outcome only when the explicit reference is discoverable and matches the resource identity, applicable version, provenance, accountable owner, scope, and verification. An authorized local override must evidence the same outcome and approval. Placement, assignment, or a link alone is not satisfaction. Unknown, missing, unavailable, and verified negative results remain distinct.

## 8. Branch and change governance

### 8.1 Branch model

The default repository branch model is `main`/`devel`. A different model requires an authorized, documented exception naming affected repositories, scope, reason, and approval. Temporary branches use the applicable purpose-based and time/scope controls in HL-STD-004 and the approved Stage 4.3.4 model. Branch naming remains governed by HL-STD-004.

### 8.2 Change classification and review

Changes to a stable repository baseline MUST use a documented review and approval path before integration. The path identifies change category and scope, reviewer or authorized equivalent review record, required evidence, approval authority, verification, and integration authorization. A pull request is one possible record; an equivalent record is permitted only where the approved model permits it and provides the required evidence. A signed commit alone does not prove review, approval, or authorization.

Self-review is conditional and proportionate; it is not a universal substitute for review. Review, approval, verification, and integration authorization remain distinct even when one person may hold more than one role under the approved model.

### 8.3 Integration and signatures

Integration requires the applicable approval, verification, and explicit integration authorization. A technical permission or passing automated check alone is not authorization. A required signature applies to the resulting commit only at the selected protected acceptance, governance-policy acceptance, or release-approval boundary. Signature is not required for every commit and does not replace review or approval. If a selected boundary requires a signature, it must verify against the applicable identity and result.

Temporary history refinement is permitted only under the approved freshness and revalidation conditions. Accepted or protected history is not destructively rewritten. Changed reviewed content, source, or target requires applicable re-review and verification before authorization.

## 9. Release, hotfix, and rollback governance

### 9.1 Release applicability and ownership

Release governance applies to actual release-producing activity, not merely because a repository has a consumer interface. A repository that publishes releases SHOULD identify an accountable release owner. A non-release repository records the resource as not applicable when that disposition is verified.

### 9.2 Release evidence and compatibility

For release-producing repositories, release evidence SHOULD be retained in proportion to the release decision. A compatibility and versioning interface SHOULD be identified where releases or consumers make it relevant. A reasoned departure from a SHOULD is recorded where required by the approved criterion. This standard does not prescribe a versioning scheme owned by another standard and does not activate planned Stage 4.6 or 4.7 detail.

### 9.3 Release sequence

Where release activity applies, preparation, candidate verification, release approval, publication, and post-release verification are separate events with attributable evidence. Approval does not prove publication; publication does not prove post-release verification. A release decision names the accountable owner and applicable authority.

### 9.4 Urgent change and rollback

An urgent or corrective change is not an undocumented bypass. Before integration, the applicable minimum review, approval, verification, and authorization remain. Follow-up review and synchronization are recorded as required by the approved urgent-change path. A rollback is an authorized change with scope, decision, integration, and verification evidence; it does not silently erase the original release or change history.

## 10. Security governance

### 10.1 Authentication responsibility

Governed repositories MUST identify the responsibility for authentication controls appropriate to their access model. This is a responsibility and evidence outcome, not a requirement for a particular platform feature, authentication device, or configuration.

### 10.2 Credential and secret responsibility

The applicable access model records the responsible secret-handling role and custody interface. Governance records contain non-secret identifiers and responsibility evidence, never secret values. A credential custodian does not replace the accountable owner, authentication responsibility, or operation-specific approval.

### 10.3 Vulnerability and incident routing

The reporting route and responsible security role in §5.4 remain identifiable and verified for the repository scope. If a local file or route is absent or unverified, the organization must preserve the reporting outcome through a verified permitted central reference or record the unresolved route and escalate through the approved security responsibility. No incident response procedure or secret-handling mechanism is invented here.

### 10.4 Access and security boundary

Visibility and access decisions use §§3 and 5. Security reporting, access provisioning, authentication responsibility, and credential custody have distinct owners and evidence. This standard does not claim that platform settings, memberships, or security controls are implemented or verified.

## 11. Maintenance and dependency governance

### 11.1 Maintenance responsibility and scope

Each lifecycle state that requires maintenance MUST have an accountable maintenance responsibility. A delegated maintainer acts within recorded scope. Limited maintenance states its reduced scope, reason, outstanding obligations, and review point. Work outside that scope returns to the applicable change and approval path; limited-maintenance authorization does not authorize feature development.

Suspension records its reason, preservation actions, obligations, and review point. Resumption is an explicit decision to an approved target after reassessment; it does not automatically make a repository ACTIVE.

### 11.2 Dependency updates

Where dependencies apply, the repository MUST identify responsibility for dependency-update governance and its evidence. A dependency update records the dependency identity and use, reason, affected components, impact assessment, disposition, applicable review/approval, bounded authorization, execution, and verification. An UNKNOWN dependency-use state is not ABSENT. Proposal, technical review, approval, authorization, execution, and verification are not collapsed into one event.

### 11.3 Verification and disposition

Completion evidence is tied to the authorized work item and subject. Verification is separate from execution and is performed under the approved operation model. A rejected or deferred update records its rationale and remaining obligation; a proposed update is not represented as executed or verified.

## 12. Retirement, archiving, and reactivation

### 12.1 Retirement

Archiving or retirement MUST use documented criteria appropriate to repository class and lifecycle. The owner proposes rationale, obligations, successor or maintenance disposition, and evidence. The governance authority approves the applicable LC-TRANS-011–014 path. Approval, transition authorization, execution, and verification remain separate. Feature expansion stops in RETIRING; unresolved consumer or release obligations are resolved or assigned.

### 12.2 Retirement cancellation

Before final archive, an authorized cancellation may use only LC-TRANS-016 or LC-TRANS-020–022 to the specified target. The approval record establishes the reason, prior or current target-state criteria, scope, obligations, preservation, and evidence. A cancellation is unavailable after final archive.

### 12.3 Archive

For a coordinated existing-original archive, the governance authority approves LC-TRANS-015 and the class change to CLS-006 with final disposition, history, provenance, and integrity evidence. A platform archive flag by itself is insufficient. Archive preparation, approval, authorization, transition execution, and independent verification are separate.

An archived original initialized directly is CLS-006/ARCHIVED. A separate archival copy initialized directly is CLS-007/ARCHIVED and records source identity, provenance, integrity, scope, and retained evidence. Neither initialization is assigned a lifecycle transition identifier.

### 12.4 Reactivation

Only an archived original (CLS-006) may be considered for exceptional reactivation through LC-TRANS-017. Eligibility requires the authority's exception decision, active purpose, accountable owner, prior class and provenance, and explicit CLS-001–CLS-005 target. Eligibility is not operation authorization or execution; reassessment, approval, authorization, transition, and post-verification remain distinct.

In-place reactivation of a separate archival copy (CLS-007) is prohibited by LC-TRANS-018 and RULE-CLS-005. An exception cannot waive this prohibition. A new development repository, if separately authorized, is not the archival copy being reactivated.

### 12.5 Evidence and retention

Retirement records MUST identify successor or maintenance disposition and retained evidence references. Evidence owner, type, scope, source, and limitation are recorded as applicable. Retention follows the applicable approved policy period; this standard creates no duration, deletion schedule, or universal storage mechanism.

## 13. Compliance assessment and evidence

### 13.1 Applicability and subject

The approved owner criterion determines whether a requirement applies. Matrix or caller labels do not override it. Assessment binds the requirement, repository/resource, class/state or operation context, criterion, and evidence scope. Missing owner evidence does not remove an applicable obligation. Unknown, missing, not applicable, false, invalid, and conflicting inputs remain distinct.

### 13.2 Evidence sufficiency

Applicable governance controls MUST identify an observable evidence type and evidence owner. Evidence is sufficient only when its identity, subject, scope, source/provenance, version or relevant time, status, and limitation satisfy the owner criterion. Missing assessment evidence is not automatically proof of failure; independently verified absence can be a failure when the criterion makes the absent fact mandatory. For REQ-GOV-0019, applicable evidence retention is assessed against the period defined by applicable policy; no duration is invented here.

### 13.3 Assessment outcomes

The assessor preserves raw evidence satisfaction separately from the normative result. Verified satisfaction of an applicable MUST or MUST NOT criterion is compliant when the prohibition is respected. A verified MUST or MUST NOT failure is non-compliant. A SHOULD departure is recorded as a departure or review-required outcome under its criterion. A MAY not selected is optional non-selection, not non-compliance. Insufficient evidence, unknown applicability, invalid context, conflict, and confirmed failure are not interchangeable.

For MUST NOT, satisfaction means the prohibited condition was not present; an evidenced prohibited condition is failure. The assessor does not invert the result a second time. No unresolved result grants permission for an operation.

### 13.4 Findings and remediation

A finding identifies the criterion, subject, evidence, result, responsible owner, and applicable disposition. Remediation is tied to the exact finding and action. Closure requires sufficient subject-bound evidence, reassessment against the owning criterion, and the applicable closure authority. An exception alone does not establish compliance or close a finding. Previous assessments remain traceable when a later reassessment supersedes their current result.

### 13.5 Evidence retention

Evidence retention follows the period established by applicable approved policy. The record identifies the evidence type, owner, location/reference, status, and applicable retention basis. A retention deficit or unknown retention basis remains separately visible; it is not silently treated as satisfied.

## 14. Exceptions and enforcement governance

### 14.1 Mechanism tiers

The standard distinguishes manual review, checklist review, automated pull-request verification, and technically enforced controls as platform-neutral tiers. Mechanism selection depends on risk, applicability, scope, evidence, and verified capability. Automated verification does not replace required human approval. A GitHub feature is not presumed available.

### 14.2 Enforcement maturity and activation lock

Compliance enforcement maturity is separate from repository class and lifecycle. Maturity changes follow only the canonical source-to-target edges, readiness and evidence conditions in the approved Stage 4.3.7 model. A skipped edge or direct transition to mandatory enforcement without the approved prerequisites is not allowed. Mandatory enforcement requires explicit authorized decisions, scoped readiness and pilot evidence where specified, and the approved activation process.

**ENFORCING MODE IS DISABLED.** This draft does not authorize a maturity transition, platform setting, workflow, branch rule, required check, or enforcement activation. Formal standard approval alone would not prove implementation or activate enforcement.

### 14.3 Exception lifecycle

An exception identifies the owner criterion or control, reason, affected repository/resource and scope, accountable owner, evidence, authority, approval, validity or termination condition, and linked finding/remediation where applicable. Request, eligibility assessment, technical review, approval, activation eligibility, authorized activation, effectiveness, reassessment, and termination are distinct states or events under the approved model.

An approved but inactive, expired, revoked, rejected, or closed exception is not effective. An effective exception is bounded to its recorded scope; it does not turn insufficient evidence into compliance, close a finding, authorize another operation, override an approved prohibition, or create a new class or lifecycle transition.

### 14.4 Remediation and reassessment

Remediation records the authorized corrective action, owner, scope, evidence, and review path. Reassessment applies the owner criterion to the same subject and verifies the corrective evidence. Exception review and finding closure remain distinct. A mandatory finding remains open until the criterion is verified as satisfied and the applicable closure authority records disposition.

### 14.5 Recovery

Recovery from a suspended enforcement state uses an allowed canonical transition and valid authority. Recovery is not activation: subsequent readiness, assessment, approval, and authorization are evaluated separately. The global mode remains DISABLED unless a later authorized process changes it.

### 14.6 No operational exception or implementation by this draft

This standard approves no actual repository exception, mechanism, target, pilot, platform configuration, or control implementation. Enforcing Mode remains DISABLED. Operational compliance requires separate evidence and assessment.

## 15. Interfaces with organizational standards

| Owner | Interface consumed by HL-STD-003 | Boundary preserved |
|---|---|---|
| Stage 4.1 — Brand Identity | Accepted identity and approved asset provenance where relevant to an organizational resource. | No redesign, renaming, or new brand approval. |
| Stage 4.2 — Public Organization Profile | Declared organization context and public profile interface. | Stage 4.2 remains declared CLOSED — APPROVED; local evidence is PARTIALLY VERIFIED because D-ORG-006 acceptance evidence is unavailable in this clone. |
| HL-STD-004 v1.0.0 | Names, identifiers, Topics, and existing class taxonomy. | No competing naming/classification rules. |
| Stage 4.5 — planned | Documentation structure and authoring responsibility interface. | No detailed authoring convention is made effective. |
| Stage 4.6 — planned | Terminology, metadata, and detailed versioning responsibility interface. | No detailed metadata or versioning rule is made effective. |
| Stage 4.7 — planned | Review, maintenance, and publication responsibility interface. | No detailed publication process or duplicated authority is made effective. |
| Stage 4.8 — planned | Organization-resource consistency and compliance interface. | No detailed resource consistency rule is inferred from planned status. |

An interface names the owner and consumes its approved outcome or evidence relationship; it does not transfer ownership or duplicate detailed semantics. Planned standards remain dependencies and are not current normative requirements.

## 16. Standard maintenance and change control

### 16.1 Owner and changes

The Organization Owner governs this standard and its approval process. Changes to this standard follow the applicable approved repository change, review, approval, and release governance. Requirements and model owners retain authority for their approved content; a revision to HL-STD-003 does not silently revise an upstream requirement, decision, or model.

### 16.2 Review, approval, and effective publication

This document remains a draft until the formal acceptance process is completed. Stage 4.3.10 is reserved for that acceptance audit and any authorized publication decision. The standards index is not updated by this draft stage. No review interval, tooling, publication mechanism, or effective date is created here. Until formal approval and effective publication are recorded, HL-STD-003 is NOT APPROVED and NOT EFFECTIVE.

## References

- HL-STD-004 v1.0.0, *Naming Convention*.
- Approved Stage 4.3.1–4.3.8 models and integrated contracts, pinned by `docs/analysis/repository_governance_standard/standard_development_report.md`.
- Detailed lifecycle, resource, branch/change/release, security/access, maintenance/archive/retirement, and compliance semantics remain in their respective approved Stage 4.3 source models.
