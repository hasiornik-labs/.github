# Stage 4.3.0 — Dependency and Responsibility Register

## 1. Stage and evidence dependencies

| Dependency ID | Upstream | Downstream | Relationship | Status | Action / limitation |
|---|---|---|---|---|---|
| DEP-GOV-001 | Stage 4.1 | Stage 4.3 | Approved brand assets are protected inputs | VERIFIED LOCAL PRESENCE | Preserve custody and traceability; no redesign |
| DEP-GOV-002 | Stage 4.2 | Stage 4.3 | Public profile is a central resource; declared closure is under D-ORG-006 | DECLARED CLOSED / LOCAL PARTIAL | Keep closure and evidence limitation separate |
| DEP-GOV-003 | HL-STD-004 | Stage 4.3 | Naming, existing classification, identifiers, Topics and name migration are inputs | VERIFIED LOCAL PRESENCE | Reference; do not duplicate or modify |
| DEP-GOV-004 | Stage 4.3.0 | Stage 4.3.1 | Accepted baseline may provide inputs when the next stage is authorized | CLOSED INPUT | Stage 4.3.1 remains NOT STARTED |
| DEP-GOV-005 | Stage 4.3.1 | 4.3.2–4.3.8 | Requirements decompose into design areas | PROPOSED | Do not start before the 4.3.1 gate |
| DEP-GOV-006 | Repository classes in HL-STD-004 | Stage 4.3.2 | Governance applies consequences to existing classes | VERIFIED INPUT / PROPOSED INTERFACE | Do not create a competing classification |
| DEP-GOV-007 | GitHub organization settings | 4.3.1 and 4.3.7 | Roles, visibility, protection, rulesets and Actions need platform evidence | NOT AVAILABLE | Obtain authorized read-only evidence later |
| DEP-GOV-008 | Repository classes | Resources and lifecycle | Controls depend on class | PROPOSED INTERFACE | Define consequences, not a new class model |
| DEP-GOV-009 | Ownership model | Review, security, maintenance and retirement | Accountability precedes operations | NOT DEFINED | Resolve in requirements stage |
| DEP-GOV-010 | Visibility policy | Security and publication | Visibility affects disclosure review | NOT DEFINED | Define criteria without plan assumptions |
| DEP-GOV-011 | Enforcement design | Future implementation | Policy must precede technical enforcement | VERIFIED CONSTRAINT | Keep ENFORCING MODE disabled |
| DEP-GOV-012 | Standards register | HL-STD-003 | Identifier and scope must be accepted before registration | PROPOSED | Register only after conditions are met |
| DEP-GOV-013 | Stage roadmap | Sequencing and closure | Current sources list 4.5–4.8, no local 4.9 | PARTIALLY VERIFIED | Maintain roadmap in a controlled later action |

## 2. Standards responsibility matrix

`PROPOSED INTERFACE` means the boundary is recommended by this analysis but is
not yet a formally approved requirement of the referenced future standard.

| Responsibility area | Owning standard/stage | Dependent standards | Role of HL-STD-003 | Source basis | Interface status |
|---|---|---|---|---|---|
| Brand identity and protected assets | Stage 4.1 | Stage 4.3 governance | Govern custody, traceability and resource classification only | SRC-GOV-004, SRC-GOV-005 | VERIFIED BASELINE / PROPOSED INTERFACE |
| Public organization profile | Stage 4.2 | Stage 4.3 governance | Treat as a public organizational resource; preserve declared status | SRC-GOV-003, SRC-GOV-012 | DECLARED CLOSED / LOCAL PARTIAL |
| Repository naming | HL-STD-004 | Project standards | Consume naming rules; do not redefine them | SRC-GOV-007 §5 | VERIFIED INTERFACE |
| Existing repository classification | HL-STD-004 | HL-STD-003 | Apply organizational consequences to existing classes; do not replace them | SRC-GOV-007 §11 | VERIFIED INPUT / PROPOSED INTERFACE |
| Application identifiers and namespaces | HL-STD-004 | Project standards | Govern only repository-level consequences and ownership | SRC-GOV-007 §§6, 8 | VERIFIED INPUT / PROPOSED INTERFACE |
| GitHub Topics | HL-STD-004 | HL-STD-003 | Consume topic policy as classification metadata | SRC-GOV-007 §11 | VERIFIED INPUT / PROPOSED INTERFACE |
| Legacy name migration | HL-STD-004 | Stage 4.3.4, 4.3.6 | Define approval, ownership and lifecycle interface; not naming details | SRC-GOV-007 §13 | VERIFIED INPUT / PROPOSED INTERFACE |
| Repository governance | HL-STD-003 | HL-STD-004, 4.5–4.8 | Own classification consequences, responsibility, visibility, lifecycle, resources, compliance levels and exceptions | SRC-GOV-001 | PROPOSED INTERFACE |
| Documentation structure and authoring | Stage 4.5 | HL-STD-003 | State governance obligation and ownership only | SRC-GOV-006; user-approved scope | PROPOSED INTERFACE |
| Terminology, metadata and detailed versioning | Stage 4.6 | HL-STD-003 | Require metadata/version accountability only | SRC-GOV-006; user-approved scope | PROPOSED INTERFACE |
| Review, maintenance and publication detail | Stage 4.7 | HL-STD-003 | Define governance responsibility and lifecycle linkage only | SRC-GOV-006; user-approved scope | PROPOSED INTERFACE |
| Consistency and compliance criteria detail | Stage 4.8 | HL-STD-003 | Define control ownership and evidence interface only | SRC-GOV-006; user-approved scope | PROPOSED INTERFACE |

The detailed scopes of Stages 4.5–4.8 are not formally present as standalone
documents in the local repository. Their boundaries above therefore remain
proposed interfaces, not current mandatory requirements.

## 3. Lifecycle boundary

### Stage 4.3.2 — Repository Classification and Lifecycle

Future scope: apply the existing HL-STD-004 classification, define the
repository lifecycle model, name repository states, define allowed transitions
and establish general transition criteria. This stage should define the model,
not the operating procedure.

### Stage 4.3.6 — Maintenance, Archiving and Retirement

Future scope: define operational maintenance rules, responsibility for carrying
out transitions, archive procedures, retirement procedures, responsibility
handover and operational execution of the model from 4.3.2. It must not create
a competing lifecycle model.

## 4. Critical path

`4.3.0 → 4.3.1 → 4.3.2 → 4.3.3 → 4.3.4 → 4.3.5 → 4.3.6 → 4.3.7 → 4.3.8 → 4.3.9 → 4.3.10`

Stages 4.5–4.8 should be coordinated with, not silently absorbed into, Stage
4.3. Their detailed authoring, metadata, publication and consistency rules
remain separate standards.
