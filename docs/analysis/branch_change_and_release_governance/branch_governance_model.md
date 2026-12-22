# HASIORNIK LABS — Stage 4.3.4

## Branch Governance Model — Analytical Design

| Field | Value |
|---|---|
| Status | CLOSED — APPROVED DESIGN BASELINE — REVISION 02 |
| Design scope | Branch roles, temporary branches, stable baselines and controlled exceptions |
| Normative source | HL-STD-004 v1.0.0 vocabulary; D-GOV-015, D-GOV-019 |
| Enforcement | DISABLED |

## 1. Design principles

Branch governance is an analytical control model. It does not create branches,
change settings or authorize a real repository exception. A branch role is a
governance interface, not a lifecycle state, repository class or release
version. The default model is proportionate: a repository that does not need
multiple contributors, release publication or parallel work may use a reduced
path when the owner records the applicable decision and evidence.

The stable branch baseline, accepted design baseline, released product version
and historical archived baseline are distinct records. A stable branch is not
automatically a production release, and a signed commit is not by itself proof
of review or release approval.

## 2. Default branch roles

| Branch role | Semantic purpose | Stability | Sources | Destinations | Accountable role | Minimum evidence | Applicability |
|---|---|---|---|---|---|---|---|
| `main` | Stable integration baseline and candidate source for an approved release | Stable, review-protected by governance outcome | Approved `devel` integration, authorized hotfix path, controlled exception | No ordinary feature destination; release evidence may reference it | Repository owner; governance authority for protected baselines | Reviewed change, approval, verification and integration record | Existing primary repositories where the default model applies |
| `devel` | Development and integration baseline | Mutable development baseline | Temporary branches, documented direct work where permitted, authorized corrective path | `main` after review and approval | Repository owner; integration role if assigned | Change purpose, review result, verification and integration record | Existing primary repositories using the default model |

The default model is `devel` for work and integration to `main` through a
documented PR or equivalent review interface. Direct changes to `main` are
PROHIBITED unless an approved urgent or controlled exception path applies.
Direct changes to `devel` are conditionally allowed only when the repository
owner records why a temporary branch or equivalent review path is unnecessary;
they do not bypass review, approval or verification obligations.

Branch-role groups used by the applicability model are explicit: `BR-DEFAULT`
means `main` and `devel`; `BR-TEMPORARY` means a temporary feature, fix,
maintenance, release, documentation, experimental or hotfix branch; `BR-STABLE`
means `main`; `BR-DEVELOPMENT` means `devel`; `BR-NONE` means no branch
exists for a proposed intent or archived evidence operation; and `BR-UNKNOWN`
means the role cannot be verified. `DEFAULT_MAIN_DEVEL` and
`APPROVED_ALTERNATIVE` are branch-model values; `NOT_APPLICABLE` is reserved
for intent or archived preservation, not for an unverified branch model.
For `APPROVED_ALTERNATIVE`, the exception record must map semantic `MAIN`,
`DEVEL` and temporary roles to the actual physical branch references before
any operation can be authorized. Literal names are never inferred from the
alternative model.

Branch existence is a separate input: `TRUE`, `FALSE` or `UNKNOWN`. A
branch-model assessment does not authorize creation, review or integration.
Each later operation must independently pass its operation, source, target,
review, approval, verification, freshness and exception gates.

## 3. Temporary branch categories

These are governance categories, not a new naming standard. Names use the
existing HL-STD-004 branch naming interface; the concrete prefix/syntax remains
an interface to that standard and is not invented here.

| Category | Purpose | Source | Destination | Lifecycle applicability | Review path | Closure/preservation |
|---|---|---|---|---|---|---|
| feature | New functionality or meaningful capability | `devel` | `devel` | DEVELOPMENT, ACTIVE where change is authorized | Owner approval; technical review when impact warrants | Close after integration; retain review/change evidence |
| fix | Ordinary defect correction | `devel` | `devel` | DEVELOPMENT, ACTIVE, LIMITED-MAINTENANCE within scope | Owner approval and verification | Close after verified integration; preserve issue/evidence link |
| hotfix | Urgent corrective or security-related change | `main` or affected stable baseline | `main`, then synchronize `devel` | ACTIVE or release-bearing stable baseline; not SUSPENDED/ARCHIVED without separate authority | Emergency authority, minimum review, post-change review | Preserve authorization, verification and synchronization evidence |
| release | Release preparation and candidate verification | `devel` or approved stable baseline | `main` after release approval | Actual release-producing repositories in eligible states | Owner/release-owner approval and release evidence | Close after decision; retain candidate-to-baseline relationship |
| maintenance | Compatibility, dependency or bounded support change | `devel` or approved maintenance baseline | `devel` or stable baseline as approved | LIMITED-MAINTENANCE and other states only within scope | Owner approval; detailed maintenance procedures deferred to Stage 4.3.6 | Preserve scope and disposition evidence |
| documentation | Documentation-only change | `devel` unless stable evidence is affected | `devel` or reviewed `main` path | Any non-archived applicable repository | Owner review; technical review if contract/consumer impact exists | Preserve affected baseline and review evidence |
| experimental | Isolated exploratory work | `devel` or authorized workspace | No stable destination without promotion decision | DEVELOPMENT, CLS-002/CLS-003 primarily | Owner review at promotion or retirement point | Retain objective, result and disposition; no silent promotion |

The category is selected from change purpose, not from repository class,
lifecycle state, version increment or risk label. A change may be classified
as urgent without receiving permission to bypass mandatory evidence.

## 4. Branch lifecycle and integration paths

1. A proposed branch/workspace receives an owner, purpose, source baseline,
   category and applicable class/state decision.
2. The author records scope, affected requirements or decisions, expected
   release impact and verification plan.
3. Review and approval occur before integration into a stable baseline.
4. The integration role verifies that the approved source, target and evidence
   match the decision; integration is a separate event from approval.
5. Post-integration verification confirms the resulting baseline and records
   any release or corrective action relationship.
6. The temporary branch is closed or preserved according to its category and
   historical-evidence needs.

Failure, rejection, stale-source or failed-verification paths prohibit the
planned integration. The change may be revised, reopened or replaced by a
corrective change; historical review evidence is not silently rewritten.

## 5. Stable baseline relationship

An accepted baseline is identified by its repository, branch or equivalent
reference, commit or snapshot identifier, acceptance record, owner and scope.
An accepted design baseline is not automatically a branch baseline, and a
released artifact must identify the approved source baseline independently.
Historical baseline records remain immutable as records. A correction creates
a new authorized change and preserves the erroneous record with a correction
relationship; it does not replace the historical commit or erase acceptance
history.

## 6. Controlled branch-model exceptions

An exception interface requires: repository identity; affected branch
obligation; reason; scope; owner; approving authority; approval evidence;
alternative stable-baseline protection; review condition; related risks; and
expiry or re-evaluation condition where relevant. The outcomes are:

| Configuration | Analytical result |
|---|---|
| Default `main`/`devel` model with evidence | ALLOWED |
| Approved alternative model with complete exception record | CONDITIONALLY ALLOWED |
| Repository intent not yet created | NOT APPLICABLE to physical branch obligation; intent evidence required |
| Archived original or archival copy | Historical preservation applies; no retroactive branch creation |
| Missing required branch without approved exception | PROHIBITED / remediation decision required |
| Deviation without authority or evidence | PROHIBITED |
| Unknown branch model, owner or approval status | UNKNOWN, not a waiver |

No real repository exception is approved by this design. A single-branch
repository is therefore neither automatically compliant nor automatically
prohibited; it requires the applicable exception or intent/state analysis.

Lifecycle restrictions are explicit: DEVELOPMENT and ACTIVE permit ordinary
work within scope; LIMITED-MAINTENANCE permits only bounded maintenance,
compatibility, corrective and release activity supported by its scope;
SUSPENDED permits preservation and approved resumption/urgent handling but no
ordinary change or publication; RETIRING permits disposition, preservation and
authorized corrective work but no feature expansion; ARCHIVED permits
historical preservation and exceptional original reactivation only; a
PROPOSED_INTENT has no physical branch obligation. CLS-007 archival copies are
never reactivated in place.

## 7. Naming and downstream interfaces

New branch names follow HL-STD-004 and any repository-local accepted interface.
This design does not define a competing prefix taxonomy. If HL-STD-004 lacks a
needed branch naming pattern, the gap is a proposed downstream standard
interface, not an implicit naming permission. Detailed security, maintenance,
compliance, enforcement and standards integration remain Stage 4.3.5–4.3.8.

## 8. Design rules

| Rule ID | Definition |
|---|---|
| RULE-BCR-001 | Default work/integration path is `devel` to `main` through documented review and approval. |
| RULE-BCR-002 | Stable-baseline direct integration is prohibited unless a documented urgent or approved exception path applies; configuration assessment alone never authorizes integration. |
| RULE-BCR-003 | Branch category, repository class, lifecycle state and release version are separate attributes. |
| RULE-BCR-004 | Approval, integration and post-integration verification are separate events. |
| RULE-BCR-005 | Unknown branch, owner or approval input is not FALSE, NOT APPLICABLE or an implicit waiver. |
| RULE-BCR-006 | Equal-strength conflicting branch rules produce OPEN CONFLICT and cannot authorize integration silently. |
| RULE-BCR-007 | Archived repositories preserve historical evidence and do not receive retroactive branch creation obligations. |
| RULE-BCR-008 | An exception must identify its scope, authority, evidence, alternative protection and related risk. |
| RULE-BCR-009 | Branch names use HL-STD-004 as the naming authority; this design creates no competing convention. |
| RULE-BCR-010 | A hotfix path is an urgency interface, not an undocumented bypass of mandatory controls. |
| RULE-BCR-026 | Branch creation, review, approval, integration authorization and integration are separate operations with separate evidence. This Revision 02 identifier supersedes the duplicate draft use of RULE-BCR-011. |
| RULE-BCR-027 | Branch role and model matches do not authorize an operation when mandatory review, approval, verification or freshness inputs are FALSE or UNKNOWN. This Revision 02 identifier supersedes the duplicate draft use of RULE-BCR-012. |
