# HASIORNIK LABS

## Repository Governance Standard

| Field | Value |
|---|---|
| Document ID | HL-STD-003 |
| Target version | 1.0.0 |
| Draft revision | 02 |
| Approved source baseline | Draft Revision 02 |
| Document status | APPROVED |
| Owner / governing authority | HASIORNIK LABS Organization Owner |
| Prepared | 2026-12-22 |
| Approval status | APPROVED |
| Approval authority | HASIORNIK LABS Organization Owner |
| Approval date | 2026-12-23 |
| Effective date | Upon first authorized publication on main |
| Enforcement status | DISABLED |
| Primary language | English |

This document is HL-STD-003, Repository Governance Standard v1.0.0, formally approved by the HASIORNIK LABS Organization Owner on 2026-12-23 from the approved Draft Revision 02 baseline. It becomes effective upon its first authorized publication on main. Formal approval does not constitute operational implementation, repository compliance acceptance, or enforcement activation. Operational compliance has not been assessed.

## 1. Purpose and scope

### 1.1 Purpose

This standard defines organization-level governance outcomes and responsibilities for repositories and shared repository resources. It establishes a mandatory governance core, conditions for additional obligations, decision authority, evidence expectations, permitted exception boundaries, and interfaces to the standards and models that own detailed semantics.

### 1.2 Governed population

When effective, this standard applies to repositories created, owned, maintained, or formally governed by HASIORNIK LABS, including repositories that use shared organization resources. Repository existence, organizational control, owner, class, lifecycle, visibility, and applicable resource conditions must be established from evidence. A proposed repository intent is not treated as an existing repository.

The Organization Owner may define a bounded scope or an approved exception through the applicable authority process. No repository is declared compliant merely because it is present in an organization account or platform inventory.

### 1.3 Governance core and conditional obligations

Every in-scope existing repository has the six core resource outcomes in §7.1. Additional obligations apply only when their approved class, technology, visibility, lifecycle, release, dependency, consumer, or other owner-defined condition is satisfied. Unknown or missing applicability evidence does not establish non-applicability.

### 1.4 Exclusions and boundaries

This standard does not assign actual platform permissions, configure repositories, create workflows, implement controls, publish releases, approve an operational exception, or activate enforcement. It does not redefine HL-STD-004 names, identifiers, Topics, or classes. Detailed domain semantics remain with their approved owning models. A draft clause is not evidence that an operational control exists.

## 2. Normative terminology and references

### 2.1 Normative terms

HL-STD-004 defines **MUST**, **MUST NOT**, **SHOULD**, and **MAY**. **SHOULD NOT remains undefined in HL-STD-004**; this standard does not claim otherwise, define it independently, or use it to create a requirement. MUST and MUST NOT express mandatory outcomes and prohibitions. SHOULD expresses a recommendation; departure is handled with the documented reason required by the applicable approved criterion. MAY identifies an optional choice.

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

HL-STD-004 v1.0.0 is the authority for names, identifiers, Topics, and existing class taxonomy. The approved models below remain authoritative for their domains; this standard states the organizational interface and does not replace them.

| Authority | Primary approved source |
|---|---|
| Requirements | [Stage 4.3.1 requirements register](../analysis/repository_governance_requirements/requirements_register.csv) |
| Classification and lifecycle | [Stage 4.3.2 lifecycle model](../analysis/repository_classification_and_lifecycle/lifecycle_model.md); [transition matrix](../analysis/repository_classification_and_lifecycle/lifecycle_transition_matrix.csv) |
| Resources | [Stage 4.3.3 resource catalog](../analysis/repository_resource_requirements/resource_catalog.csv); [applicability matrix](../analysis/repository_resource_requirements/resource_applicability_matrix.csv); [policy model](../analysis/repository_resource_requirements/resource_policy_model.md) |
| Branch, change and release | [Stage 4.3.4 branch model](../analysis/branch_change_and_release_governance/branch_governance_model.md); [change/release model](../analysis/branch_change_and_release_governance/change_review_and_release_model.md) |
| Ownership, access and security | [Stage 4.3.5 ownership model](../analysis/security_access_and_ownership_governance/ownership_and_access_model.md); [security model](../analysis/security_access_and_ownership_governance/security_governance_model.md) |
| Maintenance, dependency and archive | [Stage 4.3.6 maintenance model](../analysis/maintenance_archiving_and_retirement_governance/maintenance_and_dependency_governance_model.md); [retirement/archive model](../analysis/maintenance_archiving_and_retirement_governance/retirement_and_archiving_model.md) |
| Compliance, evidence and enforcement | [Stage 4.3.7 assessment model](../analysis/repository_compliance_and_enforcement/compliance_assessment_model.md); [enforcement/exception model](../analysis/repository_compliance_and_enforcement/enforcement_and_exception_model.md) |
| Integration boundaries | [Stage 4.3.8 integration report](../analysis/repository_governance_integration/integration_report.md) |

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

| Existing class ID | Class identity consumed from HL-STD-004 | Approved governance consequence |
|---|---|---|
| CLS-001 | Production or normal product | Normal maintenance responsibility, reviewed change and applicable release ownership/evidence. |
| CLS-002 | Dedicated experiment | Record experiment objective, accountable owner, review point, and promotion or retirement disposition. |
| CLS-003 | Proof of concept | Record validation purpose and continuation, promotion, or retirement disposition; release eligibility is assessed from actual activity, not excluded by class alone. |
| CLS-004 | Template | Preserve template ownership and applicable consumer-impact and compatibility evidence. |
| CLS-005 | Library | Preserve applicable consumer compatibility, maintenance and release evidence. |
| CLS-006 | Archived original | Preserve the original repository and its historical evidence; exceptional reactivation only under LC-TRANS-017. |
| CLS-007 | Separate archival copy | Preserve source identity, provenance and integrity; in-place reactivation is prohibited. |

These labels identify the existing HL-STD-004 classes and their approved Stage 4.3.2 lifecycle use; HL-STD-004 remains the taxonomy owner.

### 4.3 Repository intent and initialization

Repository intent records proposed purpose, owner candidate, and target class. They do not claim an existing repository, inventory completion, access, or lifecycle transition. Initial assignment of an existing repository records its observed identity and evidence. Direct initialization of an archived original as CLS-006/ARCHIVED or a separate archival copy as CLS-007/ARCHIVED is an initialization decision, not an LC-TRANS operation. Missing legacy evidence is recorded as missing; it is not fabricated.

### 4.4 Identity and lifecycle are separate

Repository class and lifecycle state are separate attributes. The approved combinations are CLS-001–CLS-005 with PROPOSED, DEVELOPMENT, ACTIVE, LIMITED-MAINTENANCE, SUSPENDED or RETIRING only as permitted by the lifecycle model; CLS-006 and CLS-007 apply only with ARCHIVED. PROPOSED is intent, not an existing repository, and ordinary existing-repository obligations do not attach before creation/onboarding. Direct initial assignment uses available evidence; missing legacy evidence is recorded as a limitation and cannot bypass classification or an applicable obligation. A platform archive flag alone is not an organizational lifecycle transition. The class/state pair and any transition must be valid under the Stage 4.3.2 model before class-dependent governance is assessed.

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

DEVELOPMENT, ACTIVE, LIMITED-MAINTENANCE, SUSPENDED and RETIRING apply only to primary classes CLS-001–CLS-005; ARCHIVED applies to CLS-006 original or CLS-007 separate copy. PROPOSED is repository intent and may target only CLS-001–CLS-005; it is not an existing repository. LIMITED-MAINTENANCE forbids unreviewed scope expansion, SUSPENDED forbids release, destructive cleanup and unreviewed change, RETIRING stops feature expansion and tracks obligations, and ARCHIVED permits no ordinary change. The exception for archived-original reactivation is only LC-TRANS-017.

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
| LC-TRANS-016 | RETIRING → ACTIVE | Conditional cancellation before archive; governance authority approval is required. The criterion is satisfied by **either** an evidenced prior ACTIVE state **or** current evidence satisfying ACTIVE target criteria; these are alternatives, not cumulative requirements. | Cancellation decision and approval; evidence for the applicable prior-state **or** current-target alternative; scope and obligation reassessment. |
| LC-TRANS-017 | ARCHIVED original → DEVELOPMENT | Conditional exceptional reactivation; governance authority approves an exception, active purpose, owner, prior class, provenance, and explicit CLS-001–CLS-005 target. | Exception approval, archive evidence, provenance, and target-class decision. |
| LC-TRANS-018 | ARCHIVED copy (CLS-007) → DEVELOPMENT | Prohibited; an archival copy cannot be reactivated in place. A separate governed repository is required for development. | Not applicable; ordinary approval cannot override the prohibition. |
| LC-TRANS-019 | ACTIVE → SUSPENDED | Conditional; owner records rationale, preservation actions, and review point; no release or destructive cleanup follows by implication. | Suspension decision, preservation record, and review point. |
| LC-TRANS-020 | RETIRING → DEVELOPMENT | Conditional cancellation before archive; governance authority approval is required. Either prior DEVELOPMENT intent or current evidence satisfying DEVELOPMENT target criteria is sufficient as the applicable alternative. | Cancellation decision and approval; applicable prior-state **or** current-target evidence; intent and obligation review. |
| LC-TRANS-021 | RETIRING → LIMITED-MAINTENANCE | Conditional cancellation before archive; governance authority approval is required. Either prior limited-maintenance scope or current evidence satisfying the target scope is sufficient as the applicable alternative. | Cancellation decision and approval; applicable prior-state **or** current-target evidence; boundary and obligation review. |
| LC-TRANS-022 | RETIRING → SUSPENDED | Conditional cancellation before archive; governance authority approval is required. Either prior SUSPENDED state or current evidence satisfying SUSPENDED target criteria is sufficient as the applicable alternative. | Cancellation decision and approval; applicable prior-state **or** current-target evidence; preservation and obligation review. |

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

Conditional resources MUST have the explicit owner-defined applicability condition below. Applicability, normative level, satisfaction, evidence status, placement/inheritance, and exception status are evaluated separately. A verified false predicate establishes NOT APPLICABLE only where the owning rule says so; UNKNOWN, missing or conflicting facts remain unresolved. Historical evidence preservation does not authorize a new operation.

| Resource ID | Approved outcome and source level | Applicability and authoritative predicate | Accountable interface | Minimum information/evidence and verification basis |
|---|---|---|---|---|
| RES-GOV-0007 | Visibility decision record — MUST | Existing repository; APPL-RES-003, DER-RES-001. | Repository owner and governance authority. | Purpose, risk rationale, authority, owner and decision evidence; inspect the recorded visibility decision. |
| RES-GOV-0008 | Contribution and collaboration interface — MAY | Primary class in operating/limited state and governed contribution model; APPL-RES-006, DER-RES-008. | Repository owner. | If selected: contribution route, review expectations, owner and conduct reference; verify against actual collaboration model. |
| RES-GOV-0009 | Legal and distribution interface — MAY | Primary class in operating/limited state; distribution/legal context predicate; APPL-RES-005, DER-RES-003. | Repository owner and applicable legal-policy interface. | Authorization source, distribution restriction and notice interface; legal applicability and unresolved questions remain explicit. |
| RES-GOV-0010 | Release and compatibility evidence — SHOULD | Actual current or maintenance release activity in an operating/limited state: APPL-RES-007, DER-RES-009; verified no-release disposition: APPL-RES-008, DER-RES-010; historical-only evidence in suspended, retiring or archived states: APPL-RES-014, DER-RES-013. | Repository owner and release-owner interface. | Applicable release owner/evidence, release record and compatibility interface or documented departure. Historical evidence is preserved without permission to publish a new release. |
| RES-GOV-0011 | Maintenance and retirement disposition — MUST | Ordinary maintenance APPL-RES-009/DER-RES-004; archive preservation APPL-RES-012/DER-RES-012; retirement disposition APPL-RES-016/DER-RES-007. | Repository owner and governance authority where approval applies. | State-specific maintenance owner/evidence; retirement rationale, approval, successor or maintenance disposition and retained evidence. Ordinary maintenance evidence is not substituted for retirement evidence. |
| RES-GOV-0012 | Dependency update ownership — MUST | Existing primary repository; dependency-use applicability APPL-RES-010, DER-RES-011. | Repository owner and maintenance owner. | Observable dependency use/reference, accountable update owner, trigger and verified non-applicability evidence when no dependency use applies. UNKNOWN is unresolved. |
| RES-GOV-0013 | Technical build and test evidence — MAY | Applicable technology and state scope; APPL-RES-004, DER-RES-002. | Repository owner. | If selected: technology predicate, responsible owner, validation outcome, evidence status and limitation; actual evidence is assessed separately. |
| RES-GOV-0014 | Central governance resource reference — SHOULD | Existing repository assignment/verified reference: APPL-RES-011 and APPL-RES-015, DER-RES-005 and DER-RES-006; archived reference remains recommended under APPL-RES-013. | Governance authority and repository owner. | Resource identity, version, provenance, owner, scope and discoverability; verify an explicit applicable reference or authorized equivalent local override. Archival preservation remains separate and mandatory where applicable. |

### 7.3 Resource representation and central references

The approved resource model governs README, LICENSE, SECURITY, CONTRIBUTING, CODEOWNERS, release, compatibility, and other resource interfaces. This standard creates no unconditional requirement for any identical local file. It selects no concrete license and assumes no platform inheritance behavior.

A central resource satisfies an outcome only when the explicit reference is discoverable and matches the resource identity, applicable version, provenance, accountable owner, scope, and verification. An authorized local override must evidence the same outcome and approval. Placement, assignment, or a link alone is not satisfaction. Unknown, missing, unavailable, and verified negative results remain distinct.

## 8. Branch and change governance

### 8.1 Branch model

Unless an authorized and documented exception applies, governed primary repositories MUST use the approved default `main`/`devel` model, subject to the class, lifecycle, and applicability conditions in the Stage 4.3.4 model. `main` is the stable integration baseline and candidate source for an approved release; `devel` is the development and work-integration baseline. The default reviewed path is temporary work branch → `devel` → `main`, where those branches apply and the change category requires that path; it is not universal. Direct work on `devel`, direct change to `main`, and reduced models are permitted only under their approved category, review, authorization, and evidence conditions. Temporary branches are bounded by purpose, scope/time and authorization. Archived repositories incur no retroactive branch-creation obligation. Branch names remain governed by HL-STD-004. Source: [Stage 4.3.4 branch model](../analysis/branch_change_and_release_governance/branch_governance_model.md) and [change/release model](../analysis/branch_change_and_release_governance/change_review_and_release_model.md).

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

The repository owner MUST ensure that responsibility for handling and safeguarding secrets appropriate to the repository access model is identified and evidenced. The record identifies the responsible role and custody interface without prescribing a storage product or platform feature. Governance records contain non-secret identifiers and responsibility evidence, never secret values. A credential custodian does not replace the accountable owner, authentication responsibility, or operation-specific approval.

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

For each applicable governance evidence outcome, the record MUST identify an observable evidence type and evidence owner. Evidence MUST be retained for the period defined by applicable approved policy. No universal period is created. An absent or unknown retention basis is not verified retention satisfaction; record it as an evidence limitation and assess the obligation without treating it as NOT APPLICABLE. Retirement records also MUST identify successor or maintenance disposition and retained evidence references.

## 13. Compliance assessment and evidence

### 13.1 Applicability and subject

The approved owner criterion determines whether a requirement applies. Matrix or caller labels do not override it. Assessment binds the requirement, repository/resource, class/state or operation context, criterion, and evidence scope. Missing owner evidence does not remove an applicable obligation. Unknown, missing, not applicable, false, invalid, and conflicting inputs remain distinct.

### 13.2 Evidence sufficiency

Applicable governance controls MUST identify an observable evidence type and evidence owner. Evidence is sufficient only when its identity, subject, scope, source/provenance, version or relevant time, status, and limitation satisfy the owner criterion. Missing assessment evidence is not automatically proof of failure; independently verified absence can be a failure when the criterion makes the absent fact mandatory. For REQ-GOV-0019, applicable evidence retention is assessed against the period defined by applicable policy; no duration is invented here.

### 13.3 Assessment outcomes

The assessor preserves applicability, raw criterion satisfaction, evidence quality and normative consequence separately. Outcomes distinguish verified mandatory satisfaction, verified mandatory failure, recommendation departure recorded, recommendation review required, optional outcome selected, optional outcome not selected, insufficient evidence, unresolved applicability, conflicting inputs, and invalid assessment context. A missing owner or owner record does not remove an applicable obligation. For MAY, a selected and satisfied criterion is recorded as selected/satisfied; a selected adverse outcome is recorded without mandatory non-compliance; non-selection is OPTIONAL_NOT_SELECTED. It is not recast as NOT APPLICABLE to a mandatory requirement.

For MUST NOT, satisfaction means the prohibited condition was not present; an evidenced prohibited condition is failure. The assessor does not invert the result a second time. No unresolved result grants permission for an operation.

### 13.4 Findings and remediation

A finding distinguishes CONFIRMED_NON_COMPLIANCE, INSUFFICIENT_EVIDENCE, RECOMMENDATION_DEPARTURE, and ASSESSMENT_CONFLICT. Remediation is tied to the exact finding and action. A confirmed mandatory failure closes only after the criterion is verified satisfied, including applicable retention conditions, and closure authority records the disposition. An evidence-gap finding may close after the evidence gap is verified resolved even if the evidence reveals confirmed failure, only when the corresponding linked confirmed finding remains open; this is not compliance. A recommendation finding may be resolved through the approved documented-departure treatment. A conflict requires verified reconciliation. An approved or activated exception alone cannot close a finding. These distinctions implement DER-CE-008 and the related approved closure rules; previous assessments remain traceable.

### 13.5 Evidence retention

Evidence retention follows the period established by applicable approved policy. The record identifies the evidence type, owner, location/reference, status, and applicable retention basis. A retention deficit or unknown retention basis remains separately visible; it is not silently treated as satisfied.

## 14. Exceptions and enforcement governance

### 14.1 Mechanism tiers

The standard distinguishes manual review, checklist review, automated pull-request verification, and technically enforced controls as platform-neutral tiers. Mechanism selection depends on risk, applicability, scope, evidence, and verified capability. Automated verification does not replace required human approval. A GitHub feature is not presumed available.

### 14.2 Enforcement maturity and activation lock

The canonical maturity states are DESIGN_ONLY_DISABLED, OBSERVATION, ADVISORY, PILOT, MANDATORY_AUTHORIZED and SUSPENDED. Forward progression is sequential through approved source-to-target edges; each change has scope-bound readiness assessment, explicit approval and authorization, and separate execution and post-verification. The MANDATORY_AUTHORIZED target is eligible only on the approved PILOT → MANDATORY_AUTHORIZED edge with recorded current maturity PILOT; verified, current pilot evidence matching the exact scope and control set; resolved applicable pilot-failure disposition; verified readiness and compatible baseline; and fresh explicit approval and authorization for that target. Direct SUSPENDED → MANDATORY_AUTHORIZED is prohibited. Recovery follows an allowed, authorized path and is not automatic enforcement activation. See the [approved enforcement model](../analysis/repository_compliance_and_enforcement/enforcement_and_exception_model.md).

**ENFORCING MODE IS DISABLED.** This standard does not authorize a maturity transition, platform setting, workflow, branch rule, required check, or enforcement activation. Formal standard approval alone would not prove implementation or activate enforcement.

### 14.3 Exception lifecycle

An exception identifies the owner criterion or control, reason, affected repository/resource and exact scope, accountable owner, evidence, decision authority, approval, validity/termination condition, and linked finding/remediation where applicable. Eligibility is assessed before exception approval; an approved exception is assessed separately for activation eligibility, then requires authorized activation before it is effective. Request, eligibility, review, approval, activation eligibility, authorization, activation, current validity, reassessment and termination remain distinct. No actual operational exception is approved or activated by this standard.

An approved but inactive, expired, revoked, rejected, or closed exception is not effective. An effective exception is bounded to its recorded scope; it does not turn insufficient evidence into compliance, close a finding, authorize another operation, override an approved prohibition, or create a new class or lifecycle transition.

### 14.4 Remediation and reassessment

Remediation records the authorized corrective action, owner, scope, evidence, and review path. Reassessment applies the owner criterion to the same subject and verifies corrective evidence. Confirmed mandatory failures remain open until verified satisfaction and authorized closure. Evidence-gap closure follows §13.4 and cannot conceal a linked confirmed finding. Recommendation departure follows its approved documented-reason treatment; conflicts require reconciliation. Exception review, exception activation and finding closure remain distinct, and exception status alone never closes a finding.

### 14.5 Recovery

Recovery from a suspended enforcement state uses an allowed canonical transition and valid authority. Recovery is not activation: subsequent readiness, assessment, approval, and authorization are evaluated separately. The global mode remains DISABLED unless a later authorized process changes it.

### 14.6 No operational exception or implementation by this standard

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

This document was prepared as Draft Revision 02 and formally accepted on 2026-12-23. Stage 4.3.10 formal acceptance and Stage 4.3 closure are recorded separately from remote integration and publication. The standard becomes effective upon its first authorized publication on main. Formal approval does not constitute operational implementation, repository compliance acceptance, or enforcement activation. No review interval, tooling, or publication mechanism is created here.

## References

- HL-STD-004 v1.0.0, *Naming Convention*.
- Approved Stage 4.3.1–4.3.8 models and integrated contracts, pinned by `docs/analysis/repository_governance_standard/standard_development_report.md`.
- Detailed lifecycle, resource, branch/change/release, security/access, maintenance/archive/retirement, and compliance semantics remain in their respective approved Stage 4.3 source models.
