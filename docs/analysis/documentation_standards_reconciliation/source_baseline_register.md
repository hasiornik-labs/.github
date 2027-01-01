# Stage 4.5.10 — Source and Baseline Register

Verification terms: **VERIFIED** means directly inspected in the current working copy or external file. **DECLARED** means stated by a source but not independently proven here. **PENDING** means required evidence is absent or not executed.

| Source ID | Path / reference | Document ID / revision | Approval / status | SHA-256 or provenance | Responsibility scope | Verification | Limitations |
|---|---|---|---|---|---|---|---|
| SRC-001 | `README.md` | Organization repository README | Repository resource | `14A0CB7FD5755C52E8F8901C54CC31680DBA1A767A7AB19D6BF6374750CA1DE4` | Repository purpose, branch model, navigation | VERIFIED | Current branch is not `devel`; README is not an approval record. |
| SRC-002 | `docs/standards/README.md` | Standards Register | Current register | `E03E12E26EEF4A15FCC2B0922DD3C27A62574750DE038B895C0AC51C4FD28885` | Portfolio status and standard boundaries | VERIFIED | HL-STD-005–008 are allocated/planned, not effective. |
| SRC-003 | `docs/standards/brand_identity.md` | HL-STD-001 v1.0.0 | APPROVED; effective upon first authorized publication on `main` | `1D19AE25EA6E916E6F3062DB6D8EFFF71173FBC79B333835053DEAFC95D51691` | Brand identity and visual presentation | VERIFIED | Operational brand compliance is not evidenced here. |
| SRC-004 | `docs/standards/organization_identity.md` | HL-STD-002 v1.0.0 | APPROVED; local Stage 4.2 evidence partially verified | `08365309E129D455F31E3563A2F6939DE235BC750E76FA1A2370A55B1826D38A` | Organization identity and public presence | VERIFIED | D-ORG-006 is unavailable locally; external operation is not claimed. |
| SRC-005 | `docs/standards/repository_governance.md` | HL-STD-003 v1.0.0 | APPROVED; effective upon first authorized publication on `main` | `6042DE43875753E713756B79AB609A372228450E82D8B64A3F67654B6D831EF0` | Repository/resource governance and applicability | VERIFIED | Standard itself disclaims implementation and operational compliance. |
| SRC-006 | `docs/standards/naming_convention.md` | HL-STD-004 v1.0.0 | APPROVED accepted naming baseline | `615A424A4F1A251DB1C43EF37DF363EB73EE08EA0E2D95B46AD2B7CE0DBF09D1` | Names, identifiers and classification taxonomy | VERIFIED | Detailed Stage 4.4 acceptance evidence is not re-opened. |
| SRC-007 | `brand/BRAND_IDENTITY_GUIDELINES.md` | HL-BRAND-GUIDE v1.0.0 | APPROVED accepted brand baseline | `EC39E008EE062E5263E9F2EC277CC507B202470A58A1D693C30A09CED6C44D30` | Authoritative visual assets and brand semantics | VERIFIED | Production proof and application tests are not performed. |
| SRC-008 | `profile/README.md` | Public Organization Profile | APPROVED resource; Stage 4.2 locally partial | `291F357676E65CBFC0180C0EFBCDB680CE71FA854301283125B29C84B1F6209C` | Public organization description and references | VERIFIED | Availability, domain and hosting are not independently verified. |
| SRC-009 | `docs/analysis/repository_governance_acceptance/final_acceptance_audit_report.md` | Stage 4.3 acceptance | Approved Stage 4.3 acceptance artifact | `F35F8C93099DFFD4A816122425833BFD7CE21D900E576303C73418CA19947C9B` | Acceptance and quality-gate evidence | VERIFIED | Scope is Stage 4.3, not HL-STD-005. |
| SRC-010 | `docs/analysis/repository_governance_integration/` | Stage 4.3 integration portfolio | Approved integration artifacts | Key files and hashes recorded below | Cross-model interfaces and responsibility | VERIFIED | Existing integration does not approve future HL-STD-005 content. |
| SRC-011 | `docs/analysis/repository_governance_requirements/` | Stage 4.3 requirements portfolio | Approved Stage 4.3 source/requirements artifacts | Key files and hashes recorded below | Requirements and traceability for governance | VERIFIED | No `REQ-DOC-*` set was found. |
| SRC-012 | `docs/analysis/repository_governance_inventory/` | Stage 4.3 inventory portfolio | Approved analytical artifacts | Key files and hashes recorded below | Inventory, gaps, dependencies and risks | VERIFIED | Inventory is not a current all-organization compliance assessment. |
| SRC-013 | `Downloads/stage_4_5_reference_bundle_final_design_closed.md` | Stage 4.5.0–4.5.9 final design bundle | External approved design reference; not repository normative content | 591318 bytes; SHA-256 `689FEC1D4460571889E1D4760587EAF57212A6AF32C7BBE34699F587F06181C0` | Complete Stage 4.5 design baseline and AF precedence | VERIFIED | External operational state is historical/declarative; bundle is not implementation evidence. |
| SRC-014 | Bundle §AF.2–AF.5 | D-DOC-057–060 and final conditions | APPROVED design decisions | Included in SRC-013 | Pilot, RTM, responsibility and GitHub verification gates | VERIFIED | Conditions are design requirements, not achieved measurements. |
| SRC-015 | Bundle §AF.4.1 | 17 rule families and D-DOC-058 | APPROVED rule architecture | Included in SRC-013 | RTM atomization and completeness | VERIFIED | Detailed RTM mapping is `PENDING VERIFICATION`. |

## Stage 4.3 integration provenance

The following key files were directly present and hashed in the repository:

| File | Lines | Bytes | SHA-256 |
|---|---:|---:|---|
| `docs/analysis/repository_governance_integration/integration_report.md` | 226 | 50269 | `F3D143DF846CCEE0CE78A4E2A695F7C2BDB3132A451FB801854EC9E3328E4E4F` |
| `docs/analysis/repository_governance_integration/standards_responsibility_matrix.csv` | 9 | 3590 | `BA083A955BBAFB0537E7582EA79C686FB9C7090F466E726C9D0E7AC1948FCBB5` |
| `docs/analysis/repository_governance_integration/cross_model_interface_matrix.csv` | 28 | 18778 | `EB95C58BA2C46F1F24821B183D5564EB8B8188859F778657013A2DF92F254D4B` |
| `docs/analysis/repository_governance_requirements/source_register.md` | 94 | 8810 | `462995F6EDFF7B3A1D1AAC65D6F060ACDB2F1220A4C823843F74FD67F5E21200` |
| `docs/analysis/repository_governance_requirements/requirements_register.csv` | 35 | 26669 | `63B59DCD786EAB269C620BB6DE491285E0D2031BB9043F577BE8C71736F4FFA8` |
| `docs/analysis/repository_governance_requirements/requirements_traceability_matrix.csv` | 156 | 40940 | `20824681F8A5B69E5C9D95B0B288849198C89D121894BE063ECE96E76D811E51` |
| `docs/analysis/repository_governance_inventory/inventory_report.md` | 294 | 20664 | `ED04196AABB1FFA11B0693E784EF6F3032A20FA59196E8E26A3EB0A56A6AD257` |
| `docs/analysis/repository_governance_inventory/gap_analysis.md` | 37 | 7838 | `D17D55B2FA00678B03EBF9E3DC41023EC8D2B9495BA17395591FB38D6B28BC20` |

## Evidence boundary

Repository declarations, external bundle statements, current file presence, approval metadata, effectiveness conditions and operational state are distinct. This register does not infer approval, publication, implementation, GitHub permissions, current web availability or compliance from a document declaration or a commit alone.
