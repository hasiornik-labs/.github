# Stage 4.3.6 — Decision Register

**Revision 02 — approved choices; integrated design formally accepted (2026-12-22)**

D-GOV-001–039 and their conditions remain protected. The six existing proposal identifiers are retained. The approved requirements, lifecycle paths, authority boundaries and prohibitions apply independently of the proposed refinements. Options that would violate an approved baseline are excluded as admissible choices; they are retained for historical traceability only. On 2026-12-22, the user explicitly approved option B for D-GOV-040–045 and REV-4.3.6-001–006, without implementation, commit or push. Each decision is APPROVED — OPTION B. The user subsequently accepted the integrated Revision 02 design baseline on 2026-12-22. Neither approval constitutes a real exception or operational change.

| Decision | Subject | Historical option A and admissibility | Recommended option B | Status |
|---|---|---|---|---|
| D-GOV-040 | Proportionate maintenance reassessment | A — uniform periodic schedule for every repository. A possible policy choice in principle, not selected; a universal cadence is neither required by the baseline nor justified by this design. | B — event-led and proportionate periodic reassessment where justified by purpose, lifecycle, consumers, obligations and risk; document the basis and disposition. | APPROVED — OPTION B |
| D-GOV-041 | Dependency-update governance | A — auto-apply available updates without evidence-led disposition or applicable approval. EXCLUDED where this bypasses approved stable-baseline review/approval; automation assistance itself is not prohibited. | B — evidence-led accountable handling: determine applicability and identity, assess the reason and impact, separate proposal, technical review, applicable approval, authorized execution and verification; allow recorded defer/reject disposition. | APPROVED — OPTION B |
| D-GOV-042 | Suspension and target-specific resumption | A — implicit resumption without transition-specific authority and evidence. EXCLUDED — conflicts with approved lifecycle transitions and REQ-GOV-0008/0027. | B — explicitly record suspension reason, preservation and obligations; reassess relevant facts before owner-authorized resumption to the approved target, not automatic ACTIVE. | APPROVED — OPTION B |
| D-GOV-043 | Retirement decision, disposition and cancellation | A — treat approval as completed retirement or archive, or cancel to ACTIVE by default. EXCLUDED — conflicts with approved lifecycle and evidence/disposition requirements. | B — record separate proposal, accountable approval, authorized transition, successor/maintenance disposition and verification; cancellation requires evidence of the approved prior/destination state and governance authority. | APPROVED — OPTION B |
| D-GOV-044 | Archive and archival-copy evidence | A — platform archive flag, snapshot or backup alone constitutes governance acceptance. EXCLUDED as sufficient evidence — does not meet approved class, authority and retention constraints. | B — distinguish coordinated existing-original archive, directly initialized archived original and separately identified archival copy; record applicable authority, provenance, source identity/integrity, retained evidence, resulting class/state and verification. | APPROVED — OPTION B |
| D-GOV-045 | Exceptional archived-original reactivation | A — broad return to arbitrary class/state, or reactivation of CLS-007 in place. EXCLUDED — conflicts with approved terminal-by-default archive and explicit prohibited copy path. | B — separate owner request/eligibility, governance exception decision, operation authorization, exact approved transition execution and verification; reassess prior class, target, ownership, obligations and evidence. | APPROVED — OPTION B |

## D-GOV-040 — Proportionate maintenance reassessment

- Accepted option: **B** — B — event-led and proportionate periodic reassessment where justified by purpose, lifecycle, consumers, obligations and risk; document the basis and disposition.
- Baseline constraints and scope: Owner accountability and evidence under REQ-GOV-0005, 0017 and 0019 apply independently of timing. No fixed interval, universal tooling or implicit permission to neglect maintenance. This decision refines the review mechanism, not the underlying obligation.
- Applicability rules: GOV-MAR-002.
- Requirement traceability (RTM): REQ-GOV-0017; REQ-GOV-0019.
- Canonical design rules: RULE-MAR-002; RULE-MAR-023.
- Risk interfaces: RISK-MAR-001.
- Work Package D validation intent: Assess no-trigger, triggered, periodic-proportionate and unresolved inputs; keep missing evidence visible.
- Validation: Revision 02 analytical scenario review and reported local acceptance audit verified; integrated design formally accepted on 2026-12-22; operational validation not performed.
- User decision: APPROVED — OPTION B; user instruction 2026-12-22.

## D-GOV-041 — Dependency-update governance

- Revision 02 records state-specific dependency activity, scope and effects; separate nonexecuted/unresolved disposition evidence from verified completion. No authorization to act or retry.

- Accepted option: **B** — B — evidence-led accountable handling: determine applicability and identity, assess the reason and impact, separate proposal, technical review, applicable approval, authorized execution and verification; allow recorded defer/reject disposition.
- Baseline constraints and scope: REQ-GOV-0034 responsibility/evidence for applicable dependencies and REQ-GOV-0013 review/approval for stable-baseline changes remain binding. UNKNOWN is not ABSENT. ROLE-SAO-005 reviews, ROLE-SAO-006 approves only within valid authority and ROLE-SAO-002 remains accountable. No universal update frequency, dependency tooling, auto-approval or forced adoption. Preserve bounded limited-maintenance scope.
- Applicability rules: GOV-MAR-003; GOV-MAR-004; GOV-MAR-005; GOV-MAR-013; GOV-MAR-026; GOV-MAR-027; GOV-MAR-029; GOV-MAR-031; GOV-MAR-032; GOV-MAR-033.
- Requirement traceability (RTM): REQ-GOV-0005; REQ-GOV-0013; REQ-GOV-0017; REQ-GOV-0019; REQ-GOV-0034.
- Canonical design rules: RULE-MAR-003; RULE-MAR-004; RULE-MAR-005; RULE-MAR-013; RULE-MAR-021; RULE-MAR-023; RULE-MAR-027; RULE-MAR-028.
- Risk interfaces: RISK-MAR-002; RISK-MAR-003.
- Work Package D validation intent: Assess confirmed absence, unknown usage, proposed/deferred/rejected/approved changes, failed execution, verification, limited-maintenance boundary and unauthorized integration.
- Validation: Revision 02 analytical scenario review and reported local acceptance audit verified; integrated design formally accepted on 2026-12-22; operational validation not performed.
- User decision: APPROVED — OPTION B; user instruction 2026-12-22.

## D-GOV-042 — Suspension and target-specific resumption

- Accepted option: **B** — B — explicitly record suspension reason, preservation and obligations; reassess relevant facts before owner-authorized resumption to the approved target, not automatic ACTIVE.
- Baseline constraints and scope: Suspension LC-TRANS-005/007/019 and resumption LC-TRANS-006/008/009 remain exactly as approved; transition authority/evidence and continuing core obligations are independent of this refinement. No new state, source/target pair or exception; scope is evidence representation and decision checkpoints.
- Applicability rules: GOV-MAR-007; GOV-MAR-014.
- Requirement traceability (RTM): REQ-GOV-0007; REQ-GOV-0008; REQ-GOV-0017; REQ-GOV-0019; REQ-GOV-0026; REQ-GOV-0027.
- Canonical design rules: RULE-MAR-007; RULE-MAR-014; RULE-MAR-023.
- Risk interfaces: RISK-MAR-004.
- Work Package D validation intent: Assess all approved suspension/resumption pairs, missing owner/authority/evidence, target mismatch and continuing obligations.
- Validation: Revision 02 analytical scenario review and reported local acceptance audit verified; integrated design formally accepted on 2026-12-22; operational validation not performed.
- User decision: APPROVED — OPTION B; user instruction 2026-12-22.

## D-GOV-043 — Retirement decision, disposition and cancellation

- Revision 02 preserves actual prior state and explicitly permits matching prior destination OR independently evidenced current target-specific criteria under the unchanged approved cancellation row.

- Accepted option: **B** — B — record separate proposal, accountable approval, authorized transition, successor/maintenance disposition and verification; cancellation requires evidence of the approved prior/destination state and governance authority.
- Baseline constraints and scope: Retirement LC-TRANS-011–014, cancellation LC-TRANS-016/020–022 and archival LC-TRANS-015 remain unchanged. Preserve REQ-GOV-0018/0031/0032/0019. A disposition plan supports the retirement decision; final documented disposition is required for archive readiness. Approval is not execution or completion. No cancellation after archive; no new authority or transition.
- Applicability rules: GOV-MAR-008; GOV-MAR-009; GOV-MAR-015; GOV-MAR-016.
- Requirement traceability (RTM): REQ-GOV-0008; REQ-GOV-0018; REQ-GOV-0019; REQ-GOV-0027; REQ-GOV-0031; REQ-GOV-0032.
- Canonical design rules: RULE-MAR-008; RULE-MAR-009; RULE-MAR-015; RULE-MAR-016; RULE-MAR-023.
- Risk interfaces: RISK-MAR-004; RISK-MAR-005.
- Work Package D validation intent: Assess four retirement and four cancellation paths, approval-only, unfinished disposition, mismatched prior state and cancellation outside RETIRING.
- Validation: Revision 02 analytical scenario review and reported local acceptance audit verified; integrated design formally accepted on 2026-12-22; operational validation not performed.
- User decision: APPROVED — OPTION B; user instruction 2026-12-22.

## D-GOV-044 — Archive and archival-copy evidence

- Accepted option: **B** — B — distinguish coordinated existing-original archive, directly initialized archived original and separately identified archival copy; record applicable authority, provenance, source identity/integrity, retained evidence, resulting class/state and verification.
- Baseline constraints and scope: Only LC-TRANS-015 archives an existing retiring primary repository into CLS-006/ARCHIVED. Direct CLS-006 and CLS-007 initialization is not a transition. Preserve original identity/state for separate copy, its independent inventory and accountability, and applicable retention requirements. No concrete retention duration, storage service, deletion/backup operation or platform flag assumption is approved.
- Applicability rules: GOV-MAR-010; GOV-MAR-011; GOV-MAR-018; GOV-MAR-019; GOV-MAR-020; GOV-MAR-021.
- Requirement traceability (RTM): REQ-GOV-0003; REQ-GOV-0004; REQ-GOV-0018; REQ-GOV-0019; REQ-GOV-0023; REQ-GOV-0027; REQ-GOV-0031; REQ-GOV-0032.
- Canonical design rules: RULE-MAR-010; RULE-MAR-011; RULE-MAR-018; RULE-MAR-019; RULE-MAR-020; RULE-MAR-023.
- Risk interfaces: RISK-MAR-006.
- Work Package D validation intent: Assess archive readiness vs actual outcome, source identity, provenance/integrity, direct original/copy initialization, missing evidence, and flag-only claims.
- Validation: Revision 02 analytical scenario review and reported local acceptance audit verified; integrated design formally accepted on 2026-12-22; operational validation not performed.
- User decision: APPROVED — OPTION B; user instruction 2026-12-22.

## D-GOV-045 — Exceptional archived-original reactivation

- Revision 02 checks canonical input/phase closure, known original intent, owner and prospective executor scope; independent copy prohibition even for misclassified operation.

- Accepted option: **B** — B — separate owner request/eligibility, governance exception decision, operation authorization, exact approved transition execution and verification; reassess prior class, target, ownership, obligations and evidence.
- Baseline constraints and scope: LC-TRANS-017 alone governs exceptional archived-original reactivation to DEVELOPMENT with approved target class. LC-TRANS-018 is prohibited independently of original eligibility and cannot be waived here. Exception record and accountable authority under REQ-GOV-0011/0008/0027 are binding regardless of this proposal; approval and authorization are distinct. No real exception, class migration or repository action approved.
- Applicability rules: GOV-MAR-012; GOV-MAR-022; GOV-MAR-023; GOV-MAR-024; GOV-MAR-025; GOV-MAR-030.
- Requirement traceability (RTM): REQ-GOV-0004; REQ-GOV-0008; REQ-GOV-0011; REQ-GOV-0019; REQ-GOV-0023; REQ-GOV-0026; REQ-GOV-0027.
- Canonical design rules: RULE-MAR-012; RULE-MAR-022; RULE-MAR-023; RULE-MAR-024; RULE-MAR-025; RULE-MAR-026.
- Risk interfaces: RISK-MAR-007.
- Work Package D validation intent: Assess CLS-006 eligibility before approval, unresolved/denied/approved exception, absent authorization, valid execution and verification evidence; independently reject CLS-007 in-place reactivation.
- Validation: Revision 02 analytical scenario review and reported local acceptance audit verified; integrated design formally accepted on 2026-12-22; operational validation not performed.
- User decision: APPROVED — OPTION B; user instruction 2026-12-22.

## Decision boundary

No proposed choice can waive a protected baseline constraint. D-GOV-004 remains conditional; HL-STD-003 remains PROPOSED. No new decision ID, exception or enforcement authorization is introduced. The approved choices are reflected in Revision 02; integrated stage acceptance recorded on 2026-12-22.
