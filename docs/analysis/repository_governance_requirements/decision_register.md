# HASIORNIK LABS - Stage 4.3.1 Decision Register

## Revision 03

**Status: CLOSED — APPROVED REQUIREMENTS BASELINE**

D-GOV-001 through D-GOV-014 remain unchanged in the protected Stage 4.3.0
baseline. This register records the review-approved dispositions of D-GOV-015
through D-GOV-018 and the now-approved D-GOV-019 decision. The acceptance date
for D-GOV-019 is the actual date of the user's targeted-revision instruction:
2026-12-21. The acceptance source is that user-provided instruction.

| ID | Status | Title | Approved option / proposal | Acceptance source | Conditions and consequences |
|---|---|---|---|---|---|
| D-GOV-015 | APPROVED - OPTION A | Normative vocabulary for HL-STD-003 | Use meanings available in HL-STD-004 as the drafting convention: MUST, MUST NOT, SHOULD, SHOULD NOT, MAY | User review instruction, Revision 02 | Undefined meanings remain a limitation; acceptance does not approve requirements |
| D-GOV-016 | APPROVED - OPTION C | Governance core and conditional controls | Mandatory organizational core plus controls conditional on class, technology, visibility or lifecycle | User review instruction, Revision 02 | No detailed resource matrix is created here |
| D-GOV-017 | APPROVED - OPTION B | Authority and evidence model | Named accountable owner, documented decision evidence and optional technical reviewers | User review instruction, Revision 02 | Does not mandate CODEOWNERS or define detailed roles/retention |
| D-GOV-018 | APPROVED - OPTION C | Platform-neutral compliance tiers | Manual review, checklist review, automated PR verification and technically enforced controls | User review instruction, Revision 02 | Mechanisms and GitHub services remain undecided; enforcing mode disabled |
| D-GOV-019 | APPROVED - OPTION B | Repository Branch Governance Applicability | Default `main`/`devel` model with controlled exceptions | User targeted-revision instruction, 2026-12-21 | Details are allocated to Stage 4.3.4; no specific exception is approved |

## D-GOV-015 - approved Option A

The accepted drafting convention uses the meanings available in
`docs/standards/naming_convention.md` / HL-STD-004: `MUST` and `MUST NOT`
describe mandatory rules; `SHOULD` describes a recommended default that may be
departed from with a documented reason; and `MAY` describes an optional choice.
The inspected source does not define `SHOULD NOT` as a separate term. The
convention applies to requirements engineering only. It does not make the
Stage 4.3.1 records active policy or create a second normative vocabulary
standard. The undefined `SHOULD NOT` meaning remains an explicit limitation,
not an invented definition.

## D-GOV-016 - approved Option C

The policy boundary consists of a mandatory organization-level core and
conditional controls. Conditions may be driven by existing HL-STD-004 class,
technology, visibility or lifecycle state. No new repository class is created
and no detailed resource matrix is approved in this revision.

## D-GOV-017 - approved Option B

The policy may require a named accountable owner and documented evidence for
decisions. Technical reviewers are optional where justified. This decision does
not require CODEOWNERS everywhere, select a platform mechanism, or define the
future role/permission/retention model.

## D-GOV-018 - approved Option C

Compliance is expressed as platform-neutral tiers: manual review,
checklist-based review, automated PR verification and technically enforced
controls. The decision does not choose GitHub Actions, Rulesets or any service.
`ENFORCING MODE` remains `DISABLED`.

## D-GOV-019 - Repository Branch Governance Applicability

**Status: APPROVED - OPTION B**

**Acceptance date:** 2026-12-21
**Acceptance authority:** User review decision supplied with Targeted Revision 03
**Formal acceptance source:** User-provided Stage 4.3.1 Targeted Revision 03 instruction
**Responsible future substage:** Stage 4.3.4

### Question

The organization uses a default `main`/`devel` model with controlled
exceptions. `main` is the stable baseline and `devel` is the work/integration
branch in the default model. An exception must have a documented reason,
defined scope and acceptance by an authorized party. Not every repository must
have an identical branch structure, and no specific exception is approved by
this decision.

### Source basis

- `SRC-GOV-002` documents the model in the current repository context.
- `SRC-GOV-007` supplies existing repository classes but does not state that
  the local branch policy is organization-wide.
- `GAP-GOV-008` identifies the policy/enforcement boundary.
- `D-GOV-005` and `D-GOV-011` require policy before enforcement.
- `RISK-GOV-002` and `RISK-GOV-010` caution against treating local evidence as
  server-wide policy.

### Historical options and approved selection

| Option | Description | Benefits | Limitations | Small projects | Product projects | Documentation/resources | Experimental/archival | Future enforcement | HL-STD-004 dependency | Effect on requirements |
|---|---|---|---|---|---|---|---|---|---|---|
| A | Mandatory `main`/`devel` for all repositories | Historical alternative; not selected | Would require identical branch structures | Rejected for overreach | Rejected for overreach | Simple but inflexible | Poor fit for experiments/archives | Simple but excessive | Could overextend local policy | Not selected |
| B | `main`/`devel` default with controlled exceptions | **Approved** | Requires authorized exception evidence | Low burden where exception is justified | Good default for product work | Requires exception records and owner evidence | Supports explicit exceptions | Enables future tiered controls | Must not redefine existing classes | Integrated into REQ-GOV-0012 |
| C | Repository-class-dependent branch governance | Historical alternative; not selected | Requires class consequences first | Potentially lightweight | Can be stricter where justified | Requires class-to-branch interface | Natural fit for experimental/archive classes | Requires class-aware controls | Consumes HL-STD-004 classes | Not selected |

### Recommendation for review

Option B is approved because it preserves the documented default while avoiding
an automatic identical branch structure in every repository. The detailed
rules belong to Stage 4.3.4.

### Affected requirements and conditions

- REQ-GOV-0012 states the approved default and controlled-exception model; it
  does not approve any concrete exception.
- REQ-GOV-0013 remains a general review-path requirement independent of branch
  naming.
- REQ-GOV-0020 and REQ-GOV-0024 remain platform-neutral.
- No GitHub branch protection, ruleset or workflow is configured.
