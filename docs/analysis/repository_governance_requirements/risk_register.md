# HASIORNIK LABS - Stage 4.3.1 Risk Register

## Revision 03

**Status: CLOSED — APPROVED REQUIREMENTS BASELINE**

All inherited RISK-GOV-001 through RISK-GOV-012 remain active and retain their
identifiers. RISK-REQ-001 through RISK-REQ-008 are the requirements-engineering
risks from Revision 01; they are reviewed below and remain active. No risk is
closed merely because a proposed requirement was drafted.

| Risk ID | Description / current cause | Related requirements | Priority | Treatment in Revision 02 | Future stage | Status |
|---|---|---|---|---|---|---|
| RISK-GOV-001 | Governance ambiguity; umbrella policy absent | 0001, 0002, 0013, 0019 | P1 | Scope and interface requirements retained | 4.3.1/4.3.9 | ACTIVE |
| RISK-GOV-002 | Branch/enforcement controls not locally evidenced | 0012, 0020, 0024 | P1 | D-GOV-019 resolves default applicability; implementation and server evidence remain future work | 4.3.4/4.3.7 | ACTIVE |
| RISK-GOV-003 | Ownership register absent | 0003, 0005, 0017 | P1 | Owner and maintenance obligations separated | 4.3.1/4.3.5 | ACTIVE |
| RISK-GOV-004 | Visibility/security criteria absent | 0006, 0015, 0016, 0024 | P1 | Evidence and authority made explicit; no server claim | 4.3.5 | ACTIVE |
| RISK-GOV-005 | Lifecycle/dependency maintenance policy absent | 0007, 0017, 0018, 0034 | P1 | Lifecycle and dependency-update obligations reviewed | 4.3.2/4.3.6 | ACTIVE |
| RISK-GOV-006 | Resource needs vary by class/technology | 0009, 0010 | P1 | Core/conditional split preserved under D-GOV-016 | 4.3.3 | ACTIVE |
| RISK-GOV-007 | Automation may precede policy | 0019, 0020, 0024 | P2 | Four tiers remain platform-neutral and unimplemented | 4.3.7 | ACTIVE |
| RISK-GOV-008 | HL-STD-003 may duplicate other standards | 0002, 0021, 0022, 0023 | P2 | Responsibility matrix and proposed interfaces strengthened | 4.3.8/4.3.9 | ACTIVE |
| RISK-GOV-009 | Stage 4.2 closure evidence not locally reproducible | 0021, 0032 | P2 | Declared CLOSED and PARTIALLY VERIFIED preserved | 4.3.8 | ACTIVE - EVIDENCE LIMITATION |
| RISK-GOV-010 | Local refs may be mistaken for server state | 0012, 0024 | P2 | Local-only evidence labels and D-GOV-019 | 4.3.4/4.3.7 | ACTIVE |
| RISK-GOV-011 | Legacy migration may break consumers | 0029, 0032 | P1 | Compatibility and successor disposition separated | 4.3.4/4.3.6 | ACTIVE |
| RISK-GOV-012 | Fixed artifact schema vs timestamp convention | 0022 | P3 | Existing Stage 4.3.0 schema protected | 4.3.8 | ACTIVE - SCHEMA CONDITION |
| RISK-REQ-001 | Material source or inventory item may be omitted | All active requirements | P1 | One source/inventory RTM row and source units | 4.3.1 | ACTIVE |
| RISK-REQ-002 | Independent obligations may be combined | 0007, 0008, 0014, 0016, 0018, 0023 | P1 | Systematic atomization and change history | 4.3.1 | ACTIVE |
| RISK-REQ-003 | Proposed normative levels may be mistaken for policy | All active requirements | P1 | Separate normative level, status and acceptance; restore inherited SHOULD levels | 4.3.1/4.3.9 | ACTIVE |
| RISK-REQ-004 | Conditional controls may become universal | 0004, 0010, 0012 | P1 | Applicability and D-GOV-016/019 dependencies explicit | 4.3.2/4.3.3/4.3.4 | ACTIVE |
| RISK-REQ-005 | Requirements may duplicate HL-STD-004 or later stages | 0002, 0021-0025, 0033 | P1 | Interface and responsibility boundaries updated | 4.3.8/4.3.9 | ACTIVE |
| RISK-REQ-006 | Requirements may rely on unavailable GitHub features | 0006, 0016, 0020, 0024 | P2 | Platform-neutral statements and limitations | 4.3.5/4.3.7 | ACTIVE |
| RISK-REQ-007 | Verification may add hidden obligations | All active requirements | P1 | Method/criterion alignment and MAY correction | 4.3.1 | ACTIVE |
| RISK-REQ-008 | Requirements may be allocated to the wrong stage | 0007, 0008, 0017, 0018, 0031, 0032 | P2 | Model vs operations and evidence boundaries explicit | 4.3.2/4.3.6 | ACTIVE |

## Risk evaluation notes

Revision 03 resolves the decision uncertainty about the default branch model,
but it does not prove future policy operation or approve a concrete exception.
External organization settings, role authority, retention periods and detailed
class consequences remain future design inputs. RISK-GOV-002, RISK-GOV-009 and
RISK-GOV-010 therefore remain explicitly active.

## Revision 03 impact review

| Change | Risk treatment |
|---|---|
| D-GOV-019 Option B accepted | Decision uncertainty reduced; branch implementation risk remains active. |
| Direct RTM links synchronized | Traceability risk reduced locally; future semantic changes still require review. |
| REQ-GOV-0014/0028/0029 returned to SHOULD | Normative-escalation risk reduced; all records remain proposed. |
| Acceptance criteria corrected | Hidden-obligation risk reduced; future evidence owners and retention remain TBD. |
| Stage 4.5/4.6 boundary corrected | Duplication risk reduced; both standards remain proposed interfaces. |

Risk references in the requirements register and RTM use the exact identifiers
above. A risk is not converted into a requirement automatically; it is either
linked to a justified obligation, a decision, a future stage or a limitation.
