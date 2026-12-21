# HASIORNIK LABS - Stage 4.3.1

## Scope Definition for the Proposed HL-STD-003 Requirements Baseline - Revision 03

**Status: CLOSED — APPROVED REQUIREMENTS BASELINE**

## 1. Purpose and boundary

This document defines the boundary of the future HL-STD-003 requirements
baseline. It is not the final standard and does not authorize implementation,
enforcement or any later substage.

The policy boundary is a mandatory organizational governance core plus
conditional controls. Conditions may depend on the existing HL-STD-004 class,
technology, visibility or lifecycle. D-GOV-019 establishes the default
`main`/`devel` model with controlled exceptions; detailed branch rules remain
allocated to Stage 4.3.4.

## 2. In scope

- organization repository inventory and accountability;
- application of existing HL-STD-004 repository classes;
- ownership, responsibility and review authority;
- visibility decisions and evidence;
- lifecycle states, transitions and transition authority;
- mandatory core and conditional repository resources;
- default branch, controlled-exception, change, PR and release interfaces;
- security reporting, secret handling and authentication responsibility;
- maintenance, dependency-update, archiving, retirement and handover governance;
- compliance evidence, exceptions and platform-neutral control tiers;
- interfaces with HL-STD-004 and Stages 4.5-4.8.

## 3. Out of scope

- final HL-STD-003 text or formal publication;
- renaming repositories, packages, identifiers or namespaces;
- redefining repository classes or detailed naming rules in HL-STD-004;
- detailed documentation authoring rules owned by Stage 4.5;
- detailed terminology, metadata and versioning rules owned by Stage 4.6;
- detailed review, maintenance and publication procedures owned by Stage 4.7;
- detailed consistency and compliance criteria owned by Stage 4.8;
- GitHub configuration, permissions, Rulesets, Actions or branch protection;
- repository templates and automated enforcement;
- repository compliance testing;
- Stage 4.3.2 or any later substage.

## 4. Standards and responsibility boundary

| Area | HL-STD-003 role | Owning/dependent source | Boundary status |
|---|---|---|---|
| Naming and identifiers | Reference interface only | HL-STD-004 | NORMATIVE BASELINE |
| Existing repository classes | Apply governance consequences | HL-STD-004 | PROPOSED INTERFACE |
| GitHub Topics | Consume as classification metadata | HL-STD-004 | PROPOSED INTERFACE |
| Legacy migration | Define approval, compatibility and lifecycle interface | HL-STD-004; 4.3.4/4.3.6 | PROPOSED INTERFACE |
| Brand assets | Govern custody and traceability only | Stage 4.1 | PROTECTED BASELINE |
| Public organization profile | Treat as public resource and preserve status | Stage 4.2 | DECLARED CLOSED / LOCAL PARTIAL |
| Documentation structure and authoring | State governance ownership only | Stage 4.5 | PROPOSED INTERFACE |
| Terminology, metadata and detailed versioning | State accountability only | Stage 4.6 | PROPOSED INTERFACE |
| Review, publication and maintenance detail | State responsibility only | Stage 4.7 | PROPOSED INTERFACE |
| Consistency and compliance detail | State control ownership only | Stage 4.8 | PROPOSED INTERFACE |

HL-STD-003 must not restate detailed rules owned by these standards or stages.
For HL-STD-004, this means no competing class, naming, identifier, Topic or
migration taxonomy.

## 5. Applicability model

Permitted values are `organization-wide`, `all repositories`,
`class-dependent`, `technology-dependent`, `visibility-dependent`,
`lifecycle-dependent`, `conditional` and `not yet determined`.

Revision 03 uses one primary applicability value per requirement. A requirement
may mention additional conditions in its statement, but the register's primary
value is singular. `not yet determined` is used when D-GOV-019 or another
decision is required before final normative wording. This value is not used for
REQ-GOV-0012 after D-GOV-019 Option B acceptance.

## 6. Allocation model

| Future substage | Responsibility represented in this requirements baseline |
|---|---|
| 4.3.2 | Existing class consequences, lifecycle states, transitions and general criteria |
| 4.3.3 | Core and conditional repository resources |
| 4.3.4 | Default branch model, controlled exceptions, change, PR, review and release interfaces |
| 4.3.5 | Ownership, visibility, access, secrets, authentication and security responsibilities |
| 4.3.6 | Maintenance, dependency updates, archiving, retirement, successor and handover detail |
| 4.3.7 | Compliance evidence, control levels, exceptions and enforcement design |
| 4.3.8 | Interfaces with HL-STD-004 and Stages 4.5-4.8 |
| 4.3.9 | Final HL-STD-003 drafting after requirements acceptance |

Allocation is not authorization to start any listed substage.

## 7. Branch governance decision boundary

The current repository documents a `main`/`devel` model. D-GOV-019 accepts that
model as the organizational default while allowing controlled exceptions. The
decision does not require identical branch structures in every repository:

- REQ-GOV-0012 requires the default model unless an authorized documented
  exception applies;
- no concrete repository exception is approved here;
- detailed branch categories and exception procedures remain allocated to
  Stage 4.3.4;
- no branch protection or platform configuration may be inferred;
- the existing `.github` policy remains unchanged.

## 8. Scope decisions and interfaces

D-GOV-015 through D-GOV-018 are recorded with their review-approved options in
the decision register. D-GOV-019 is `APPROVED - OPTION B`. HL-STD-003
remains `PROPOSED`; D-GOV-004 remains conditional; Stage 4.2 remains declared
`CLOSED - APPROVED` with local evidence `PARTIALLY VERIFIED`.
