# Stage 4.3 — Scope Proposal

## Status

**APPROVED — DIRECTION BASELINE**

The direction and decomposition are approved in the supplied review context.
This does not approve detailed requirements, an execution schedule, technical
implementation criteria, HL-STD-003 itself or the start of any later substage.

## 1. Objective

Define an organization-level repository governance policy for classification,
ownership, visibility, maintenance, review, archiving and retirement, while
delegating detailed naming, documentation and technical rules to appropriate
standards.

## 2. In scope

- repository inventory and application of the existing classification;
- purpose, ownership and accountability;
- public/private visibility criteria;
- lifecycle model and operational maintenance boundary;
- mandatory and conditional repository resources;
- branch, Pull Request, review and release interfaces;
- security responsibilities and vulnerability reporting at policy level;
- compliance evidence, control levels and exception handling;
- interfaces with HL-STD-004 and Stages 4.5–4.8;
- HL-STD-003 development only after requirements acceptance.

## 3. Out of scope

- brand or naming baseline changes;
- repository renames or identifier migrations;
- GitHub rulesets, branch protection, Actions or permissions;
- repository templates and enforcement workflows;
- secrets, tokens and private credentials;
- detailed documentation, metadata and publication rules owned by 4.5–4.8;
- detailed lifecycle procedures before 4.3.6;
- claims that unavailable GitHub settings are absent.

## 4. Approved direction decomposition

| Substage | Direction scope | Boundary |
|---|---|---|
| 4.3.0 | Repository Governance Inventory and Gap Analysis | CLOSED — APPROVED ANALYSIS BASELINE |
| 4.3.1 | Governance Requirements and Scope Definition | Requirements and scope gate; not started |
| 4.3.2 | Repository Classification and Lifecycle | Apply existing classes; define states, transitions and general criteria |
| 4.3.3 | Repository Structure and Required Resources | Define core and conditional resource categories |
| 4.3.4 | Branch and Change Management | Define branch/PR/review/release interfaces |
| 4.3.5 | Access, Security and Ownership | Define responsibility, visibility and security policy boundaries |
| 4.3.6 | Maintenance, Archiving and Retirement | Define operational maintenance, handover, archive and retirement procedures |
| 4.3.7 | Governance Compliance and Enforcement Design | Design manual, checklist, PR and technical control levels; no implementation |
| 4.3.8 | Integration with Organizational Standards | Integrate approved/proposed interfaces without duplication |
| 4.3.9 | Repository Governance Standard Development | Develop HL-STD-003 only after prior approvals |
| 4.3.10 | Final Audit and Formal Acceptance | Verify and obtain formal acceptance; required before closure |

The direction baseline is approved, but no substage is `IN PROGRESS` and no
later substage is authorized by this document.

## 5. Standards responsibility matrix

| Area | Owning standard/stage | Dependent standards | HL-STD-003 role | Source basis | Interface status |
|---|---|---|---|---|---|
| Brand identity and protected assets | Stage 4.1 | Stage 4.3 | Govern custody and traceability only; do not redesign | Brand Guidelines v1.0.0 | VERIFIED BASELINE / PROPOSED INTERFACE |
| Public organization profile | Stage 4.2 | Stage 4.3 | Treat as public resource; preserve declared closure | Profile and D-ORG-006 context | DECLARED CLOSED / LOCAL PARTIAL |
| Repository naming | HL-STD-004 | Project standards | Consume naming rules; do not redefine them | HL-STD-004 §§5–10 | VERIFIED INTERFACE |
| Existing repository classification | HL-STD-004 | HL-STD-003 | Define organizational consequences; do not create a competing classification | HL-STD-004 §11 | VERIFIED INPUT / PROPOSED INTERFACE |
| Identifiers and GitHub Topics | HL-STD-004 | HL-STD-003 | Consume identifiers/topics as governance metadata | HL-STD-004 §§6, 8, 11 | VERIFIED INPUT / PROPOSED INTERFACE |
| Legacy name migration | HL-STD-004 | 4.3.4, 4.3.6 | Define approval, ownership and lifecycle interfaces | HL-STD-004 §13 | VERIFIED INPUT / PROPOSED INTERFACE |
| Repository governance | HL-STD-003 | HL-STD-004, 4.5–4.8 | Own classification consequences, responsibility, visibility, lifecycle, resources, compliance levels and exceptions | User-approved Stage 4.3 direction | PROPOSED INTERFACE |
| Documentation structure and authoring | Stage 4.5 | HL-STD-003 | State governance obligation and ownership only | Standards index / user-approved direction | PROPOSED INTERFACE |
| Terminology, metadata and detailed versioning | Stage 4.6 | HL-STD-003 | Require metadata/version accountability only | Standards index / user-approved direction | PROPOSED INTERFACE |
| Review, maintenance and publication detail | Stage 4.7 | HL-STD-003 | Define responsibility and lifecycle linkage only | Standards index / user-approved direction | PROPOSED INTERFACE |
| Consistency and compliance detail | Stage 4.8 | HL-STD-003 | Define control ownership and evidence interface only | Standards index / user-approved direction | PROPOSED INTERFACE |

`PROPOSED INTERFACE` means the boundary is recommended and accepted as a
direction, but the referenced future standard has not yet formally defined its
detailed scope. Planned standards are not presented as current requirements.

## 6. Lifecycle separation

### Stage 4.3.2 — Repository Classification and Lifecycle

This substage will apply the existing HL-STD-004 classification, define the
repository lifecycle model, identify states, define allowed transitions and
set general transition criteria. It defines the model only; it does not yet
design operating procedures or mechanisms.

### Stage 4.3.6 — Maintenance, Archiving and Retirement

This substage will define operational maintenance, responsibility for carrying
out transitions, archive procedures, retirement procedures, responsibility
handover and operational execution of the 4.3.2 model. It must not create a
competing lifecycle model.

## 7. Acceptance boundary

The approved direction does not authorize Stage 4.3.1. Before that stage,
future work must respect D-GOV-006–013, especially the policy boundary,
type-sensitive governance, ownership, conditional resources, multi-level
controls, Stage 4.2 evidence treatment and the fixed Stage 4.3.0 artifact
schema. Enforcement remains DISABLED.

## 8. Target outcome

An accepted HL-STD-003 that is principle-based, class-sensitive, traceable to
repository evidence, compatible with HL-STD-004 and Stages 4.5–4.8, and explicit
about manual, review-based and technically enforceable controls.

## 9. Stage 4.5 recommendation

**PROPOSED — FOR FUTURE CONSIDERATION**

Stage 4.5 should consider the principle of separating semantic documentation
directory structure from project-stage numbering. This local Stage 4.3.0
adjustment does not start Stage 4.5, modify its artifacts or establish a new
organization-wide standard.
