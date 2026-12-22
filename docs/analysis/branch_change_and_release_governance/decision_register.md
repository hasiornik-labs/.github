# HASIORNIK LABS — Stage 4.3.4 Decision Register — Revision 02

**Status:** CLOSED — APPROVED DESIGN BASELINE — REVISION 02

The user explicitly approved D-GOV-028–034 in the Revision 02 instruction.
Approval provenance is the user-provided Stage 4.3.4 Revision 02 acceptance
instruction dated 2026-12-22. These decisions refine the analytical design;
they do not authorize implementation, a real repository exception or
enforcement. D-GOV-001–027 remain unchanged with their accepted conditions.

| Decision ID | Approved variant | Approved rationale and constraints | Affected requirements | Affected design elements/rules | Applicability rules | Risks | Downstream interface | Status |
|---|---|---|---|---|---|---|---|---|
| D-GOV-028 | APPROVED — OPTION B | Main is stable; devel is development/integration; alternatives require documented authorized exceptions; no retroactive archival branch creation | REQ-GOV-0012;0013;0021;0024 | branch model assessment; RULE-BCR-001;002; branch exception interface | GOV-BCR-001;002;003;005 | RISK-BCR-001;004 | Stage 4.3.8 branch governance | APPROVED — OPTION B |
| D-GOV-029 | APPROVED — OPTION B | Purpose-based temporary categories use HL-STD-004 naming authority; no universal category obligation | REQ-GOV-0012;0022;0033 | branch categories; RULE-BCR-003;009 | GOV-BCR-002;006;007 | RISK-BCR-002 | HL-STD-004 interface | APPROVED — OPTION B |
| D-GOV-030 | APPROVED — OPTION B | Conditional documented self-review is allowed for proportionate ordinary changes; protected/policy changes escalate; roles remain distinct | REQ-GOV-0005;0013;0019 | RULE-BCR-014; GOV-BCR-009;010;011 | GOV-BCR-009;010;011;013 | RISK-BCR-005 | Stage 4.3.5 role/ownership interface | APPROVED — OPTION B |
| D-GOV-031 | APPROVED — OPTION B | Signing is mandatory at selected protected acceptance boundaries, not for all commits; resulting commit and signature evidence are identified | REQ-GOV-0013;0019;0021;0025 | RULE-BCR-019; GOV-BCR-014;015 | GOV-BCR-014;015 | RISK-BCR-006 | Stage 4.3.8 signature policy | APPROVED — OPTION B |
| D-GOV-032 | APPROVED — OPTION D | Integration strategy is path-dependent; temporary work may squash or merge; devel→main prefers merge; pre-review refinement may rebase; accepted history cannot be rewritten | REQ-GOV-0013;0021;0024 | RULE-BCR-017;022; GOV-BCR-016;017;024;025;026 | GOV-BCR-016;017;023–026 | RISK-BCR-003 | Stage 4.3.8 integration interface | APPROVED — OPTION D |
| D-GOV-033 | APPROVED — OPTION B | Release governance follows actual release activity, includes experiments/POCs when they release, and preserves SHOULD strength; consumer interface alone is insufficient | REQ-GOV-0014;0028;0029 | RULE-BCR-015;020; GOV-BCR-018–020;027–030 | GOV-BCR-018–020;027–030 | RISK-BCR-007 | Stage 4.6 versioning and release evidence | APPROVED — OPTION B |
| D-GOV-034 | APPROVED — OPTION B | Controlled urgent path requires pre-integration review, approval, verification and authorization plus follow-up review and synchronization | REQ-GOV-0013;0019;0021 | RULE-BCR-016; GOV-BCR-021;022;023 | GOV-BCR-021–023 | RISK-BCR-008 | Stage 4.3.5/4.3.6 hotfix interface | APPROVED — OPTION B |

No approved decision authorizes an actual branch, PR, tag, release, setting,
exception, enforcement mechanism or operational procedure.
