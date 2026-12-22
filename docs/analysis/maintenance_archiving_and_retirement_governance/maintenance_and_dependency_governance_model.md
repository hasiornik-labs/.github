# Maintenance and Dependency Governance Model — Stage 4.3.6

Status: APPROVED DESIGN BASELINE — REVISION 02. Formally accepted by the user on 2026-12-22; design only, NOT IMPLEMENTED.

## Responsibility

The accountable owner remains the applicable ROLE-SAO owner from Stage 4.3.5. A delegated maintainer may act only within evidenced scope and valid authorization. Accountability, actual activity, technical capability and operation authorization are distinct. Inactivity alone does not establish abandonment or change lifecycle.

Maintenance disposition records purpose, supported scope, limitations, obligations, escalation route and evidence owner. Reviews are proportionate to class, lifecycle, risk, consumers, dependencies, releases and outstanding obligations. Event-triggered reassessment is appropriate; no universal interval is set.

## Dependencies

Dependency usage is PRESENT, ABSENT or UNKNOWN. UNKNOWN is not absence. Record dependency identity, affected components, update reason, security/compatibility/consumer impact, accountable owner, review and approval path, verification and disposition (COMPLETED, DEFERRED or REJECTED). Triggers include security notice, defect, compatibility, upstream support change and functional need. No automatic update or universal tooling/frequency is prescribed. Existing Stage 4.3.4 review, approval, signature and release governance applies; Stage 4.3.5 security boundaries remain authoritative.

## Limited maintenance, suspension and resumption

Limited maintenance admits only bounded corrective, security or compatibility work allowed by the approved state. Ordinary feature expansion is not inferred as permitted. Suspension from DEVELOPMENT uses LC-TRANS-007; from ACTIVE, LC-TRANS-019; from LIMITED-MAINTENANCE, LC-TRANS-005. Each requires owner-recorded rationale, preservation and review point; obligations remain. Resumption from SUSPENDED uses LC-TRANS-008 to DEVELOPMENT, LC-TRANS-009 to ACTIVE, or LC-TRANS-006 to LIMITED-MAINTENANCE. Each target has distinct approved evidence; there is no automatic ACTIVE transition. Technical ability is not authorization.

## Shared registries

The retirement and archiving model is the sole owner of CTRL-MAR-001–008, OP-MAR-001–023, the typed input registry, MAR-ELEM-001–007, DER-MAR-001–037 and RULE-MAR-001–028. This document defines no duplicate identifiers. Maintenance accountability and reassessment use OP-MAR-001/002 and CTRL-MAR-001; bounded work uses OP-MAR-006 and CTRL-MAR-004. Dependency phases use OP-MAR-003–005, OP-MAR-021 (execution) and OP-MAR-013 (verification/disposition) with CTRL-MAR-002/003; limited-maintenance update execution also uses CTRL-MAR-004 within approved scope. Suspension and resumption use OP-MAR-007/014, CTRL-MAR-005 and only the exact source-target transitions LC-TRANS-005–009/019. Roles remain those defined by Stage 4.3.5. D-GOV-040/041 APPROVED — OPTION B (2026-12-22); the choices refine the design, not new universal mandatory policy.

The C.1 matrix identifies assessment, review, decision, execution and post-verification separately. Applicability remains independent of satisfaction, and approved D-GOV-040/041 option B refinements do not introduce blanket obligations.

## Revision 02 — dependency action boundaries and disposition

The OP-MAR-021 gate consumes DER-MAR-034: classify actual activity, evidence the exact current-state action scope, and assess applicable constraints. OP-MAR-006 is still separate bounded maintenance. DEVELOPMENT/ACTIVE use ordinary approved change governance. LIMITED-MAINTENANCE permits only approved bounded DEFECT/SECURITY/COMPATIBILITY work. SUSPENDED permits only explicitly evidenced preservation/obligation-compatible work under the approved state, with no ordinary feature expansion, release, destructive cleanup or unreviewed change. RETIRING is restricted to disposition/obligation-compatible activities; feature expansion stops. Unknown activity/scope/effect or an out-of-scope change cannot authorize. This is a representation of Stage 4.3.2–4.3.5, not a new lifecycle transition or permission.

OP-MAR-013 VERIFY uses the distinct linked update completion evidence. OP-MAR-013 DISPOSITION records PENDING/DEFERRED/REJECTED decisions with evidenced nonexecution, or PENDING for approved but failed, incomplete, unverified or unresolved outcomes. No execution or verification record is fabricated. COMPLETED requires evidenced linked successful execution, verified outcome and completion evidence; own assessment/disposition evidence and retention are distinct. These records do not authorize a retry.

All state/activity constraints and phase inputs are canonical in the retirement and archiving model; no duplicate identifiers. Revision 02 corrects REV-4.3.6-001 and 004 without implementing an update mechanism.
