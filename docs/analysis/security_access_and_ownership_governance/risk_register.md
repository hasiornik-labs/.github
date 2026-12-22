# HASIORNIK LABS — Stage 4.3.5 Risk Register — Design Revision 02

**Status:** CLOSED — APPROVED DESIGN BASELINE — REVISION 02

Inherited context remains active: RISK-GOV-001–012, RISK-REQ-001–008,
RISK-LC-001–005, RISK-RES-001–006 and RISK-BCR-001–008. D-GOV-035–039 are
approved decisions, but new and existing residual risks remain open and are
accepted as non-blocking for this analytical closure; they remain OPEN for
downstream operational work.

| Risk ID | Cause / event | Consequence | Affected elements | Accountable role | Requirements / decisions | Proposed mitigation | Residual risk | Status / blocking |
|---|---|---|---|---|---|---|---|---|
| RISK-SAO-001 | Missing, disputed, unavailable or orphaned ownership | material decisions lack authority; security escalation may stall | ROLE-SAO-002; RULE-SAO-101;107; GOV-SAO-001;009 | ROLE-SAO-001;002 | REQ-GOV-0005;0008;0011 / D-GOV-035 | owner evidence, recovery escalation, transfer continuity and evidence preservation | actual owner assignments unavailable locally | OPEN — affected operations blocked; non-blocking for design |
| RISK-SAO-002 | Delegated, external or automation access exceeds scope | unauthorized repository/resource access | CTRL-SAO-003;004; ROLE-SAO-003;011;012; GOV-SAO-005;019 | ROLE-SAO-002;011 | REQ-GOV-0005;0019;0024 / D-GOV-035;036 | declared scope, identity verification, explicit authorization and revocation path | actual permissions not verified | OPEN — non-blocking |
| RISK-SAO-003 | Visibility decision lacks risk/distribution evidence | unintended disclosure or inappropriate restriction | CTRL-SAO-002; RULE-SAO-109; GOV-SAO-003;004 | ROLE-SAO-002;006 | REQ-GOV-0006;0011;0021 / D-GOV-036 | explicit decision, sensitivity assessment and approval | platform plan/legal evidence unavailable | OPEN — affected decisions conditional |
| RISK-SAO-004 | Access states or validity become stale after role change/departure | excessive privilege or failed revocation | CTRL-SAO-004; RULE-SAO-110;111; GOV-SAO-007;008 | ROLE-SAO-011;002 | REQ-GOV-0005;0019 / D-GOV-036 | separate authorization/provisioning/revocation states and event-triggered reassessment | no fixed review interval selected | OPEN — non-blocking |
| RISK-SAO-005 | Authentication responsibility or mechanism remains unclear | identity assurance gap or false compliance | CTRL-SAO-005; RULE-SAO-208; GOV-SAO-010 | ROLE-SAO-009 | REQ-GOV-0030;0020;0024 / D-GOV-037 | risk-based mechanism selection and non-secret responsibility evidence | actual authentication state unavailable | OPEN — non-blocking |
| RISK-SAO-006 | Credential custody or secret applicability is ambiguous | misuse, persistence or delayed containment | CTRL-SAO-006;007; RULE-SAO-210; GOV-SAO-011;012 | ROLE-SAO-010;009 | REQ-GOV-0016;0019;0021 / D-GOV-038 | named custodian under owner oversight, exposure states, revocation/rotation interface | actual inventory intentionally not inspected | OPEN — non-blocking |
| RISK-SAO-007 | Reporting route is absent or unverified | vulnerability reports may be missed or mishandled | CTRL-SAO-008;009; RULE-SAO-211; GOV-SAO-013;014 | ROLE-SAO-009 | REQ-GOV-0015;0019;0024 / D-GOV-039 | keep obligation applicable, route deficiency unsatisfied, provide local/central resolution path | route validity not locally verified | OPEN — affected closure blocked |
| RISK-SAO-008 | Proportionate model or exception is misused | owner-only projects become overburdened or controls are bypassed | CTRL-SAO-011;012; RULE-SAO-204;205;215; GOV-SAO-018;020 | ROLE-SAO-001;002 | REQ-GOV-0011;0013;0019 / D-GOV-034;035–039 | explicit scope, authority, conflict blocking, downstream reconciliation | Stage 4.3.4 observations and operations remain downstream | OPEN — non-blocking |

No risk authorizes implementation, access/visibility change, credential action,
incident remediation, enforcement or a real repository exception. No residual
risk is accepted on the user's behalf.
