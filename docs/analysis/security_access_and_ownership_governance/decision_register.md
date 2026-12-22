# HASIORNIK LABS — Stage 4.3.5 Decision Register — Design Revision 02

**Status:** CLOSED — APPROVED DESIGN BASELINE — REVISION 02

D-GOV-001–034 and their accepted conditions remain unchanged. The user
approved D-GOV-035–039 in the Stage 4.3.5 Design Revision 02 instruction on
2026-12-22. Individual decision approval is not formal acceptance of this
stage, an operational authorization or implementation.

| Decision ID | Status / variant | Approved conditions preserved | Affected requirements | Affected controls/rules | Risks | Provenance |
|---|---|---|---|---|---|---|
| D-GOV-035 | APPROVED — OPTION B | Accountable owner remains distinct from maintainer, permission and administration; delegation has scope, authority, validity and revocation; role multiplicity is allowed; owner-only repositories need no artificial separation; missing/disputed/unknown ownership is unsatisfied; transfer continuity is explicit. | REQ-GOV-0005;0008;0011;0019 | ROLE-SAO-002;003; CTRL-SAO-001; RULE-SAO-101–107; GOV-SAO-001;009 | RISK-SAO-001;002;008 | User authorization, Stage 4.3.5 Revision 02, 2026-12-22 |
| D-GOV-036 | APPROVED — OPTION B | Delegated access administration executes authorized scope; capability does not imply approval; authorization and provisioning are distinct; one person may hold both where proportionate; visibility is separate; unavailable owner escalation exists; external and automation scope is bounded. | REQ-GOV-0006;0011;0019;0024 | ROLE-SAO-011; CTRL-SAO-002–004; RULE-SAO-104;110;111; GOV-SAO-003–008;019 | RISK-SAO-002;003;004;008 | User authorization, Stage 4.3.5 Revision 02, 2026-12-22 |
| D-GOV-037 | APPROVED — OPTION B | Authentication mechanism selection is proportionate and risk-based; responsibility is mandatory but no universal mechanism is selected; identity, risk, scope and evidence inform selection; D-GOV-031 is preserved; signature does not replace authentication, authorization, review or approval; implementation remains Stage 4.3.7. | REQ-GOV-0030;0020;0024 | CTRL-SAO-005;006; RULE-SAO-208;209;214; GOV-SAO-010;011 | RISK-SAO-005;006 | User authorization, Stage 4.3.5 Revision 02, 2026-12-22 |
| D-GOV-038 | APPROVED — OPTION B | Named credential/secret custodian operates under accountable owner oversight; custodian may be owner; applicability is actual; absence of current secrets does not remove responsibility; suspected/confirmed exposure are distinct; no values in evidence; rotation/revocation/escalation interfaces remain. | REQ-GOV-0016;0019;0021 | ROLE-SAO-010; CTRL-SAO-006;007; RULE-SAO-210; GOV-SAO-011;012 | RISK-SAO-006 | User authorization, Stage 4.3.5 Revision 02, 2026-12-22 |
| D-GOV-039 | APPROVED — OPTION C | Either a verified local or verified central reporting route is acceptable; D-GOV-025, D-GOV-027, RES-GOV-0006 and REQ-GOV-0015 remain; no universal SECURITY.md; central route needs discoverability, scope, role, provenance and validity; absent/unverified route is unsatisfied. | REQ-GOV-0015;0019;0024 | CTRL-SAO-008;009; RULE-SAO-211;212; GOV-SAO-013;014 | RISK-SAO-007 | User authorization, Stage 4.3.5 Revision 02, 2026-12-22 |

No decision authorizes actual access, visibility, credentials, incident action,
security configuration, enforcement or formal Stage 4.3.5 acceptance.
