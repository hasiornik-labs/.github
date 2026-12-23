# Stage 4.5.11 — A-R02.1 Risk Register

| risk_id | description | cause | impact | likelihood | severity | mitigation | owner | evidence_reference | status |
|---|---|---|---|---|---|---|---|---|---|
| R-A-R02-001 | A–D source provision may still have an unresolved interpretation. | Profile predicates depend on repository evidence not present here. | Candidate population may change after owner review. | Medium | High | Preserve unresolved table and require owner decision. | Organization Owner | requirements_analysis_report.md | OPEN |
| R-A-R02-002 | Historical broad candidates may be mistaken for current requirements. | Previous IDs are retained for audit history. | Duplicate or obsolete obligations may re-enter Package B. | Medium | High | Mark 23 A–D records WITHDRAWN — REPLACED and use new detailed atoms. | RTM authority | requirements_register.csv | OPEN |
| R-A-R02-003 | O.3 source atoms outside A–D contain known inconsistencies. | Atoms 0078 0080–0084 and 0089 belong to out-of-scope O.3 work. | Applicability conclusions may be wrong in Package B. | High | High | Preserve explicit unresolved references; do not mark resolved. | Package B owner | requirements_analysis_report.md | OPEN — DEFERRED |
| R-A-R02-004 | Frozen downstream catalogs no longer match the revised A–D population. | Package A changes source/candidate population only. | False RTM or coverage claims. | High | Critical | Keep six catalogs byte-for-byte unchanged and rebuild only in authorized Package B. | RTM authority | frozen checksums; scope restrictions | OPEN — DEFERRED |
| R-A-R02-005 | Planned standards may be read as effective requirements. | A–D boundaries reference future interfaces. | Unauthorized normative expansion. | Medium | High | Mark planned dependencies as external interface and retain authority boundary. | Organization Owner | source_atom_register.csv | OPEN |

## A-R02.1 controlled import risks

| Risk / issue | Scope | Treatment / status |
|---|---|---|
| A-R02.1-U01 lifecycle vocabulary | HL-STD-003 vs A-D terms | Preserve both; UNCLASSIFIED is an assessment overlay; owner mapping OPEN |
| A-R02.1-U02 UTC vs Europe/Warsaw | D-DOC-009 vs U/X | Preserve distinction; later owner resolution OPEN |
| A-R02.1-U03 architecture level | C vs Q/R | Require evidence; do not infer level; OPEN |
| A-R02.1-U04 temporary O.3 anchor | CAND-DOC-0069 and seven atoms | Keep anchor; defer to A-R02.3; OPEN |
| A-R02.1-U05 cross-section overlap | A-D vs E-AF | Preserve lineage; later deduplication OPEN |
| F-REC-003 historical baseline | Replacement baseline | OPEN - pending verification and acceptance |
