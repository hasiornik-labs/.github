# Stage 4.5.10 — Decision Register and Individual Traceability

This register is a traceability index, not a replacement normative decision baseline. The final bundle and its AF precedence rules remain authoritative. All 60 existing canonical decisions are indexed below; no new canonical decision identifier is allocated.

| ID | Concise approved meaning | Original source | Final source | Status | Owner / interface | Correction or limitation |
|---|---|---|---|---|---|---|
| D-DOC-001 | English is canonical source; Polish is supplementary translation. | Bundle §A | Bundle §X.2; §AF.2 | APPROVED | HL-STD-005 / HL-STD-001/002 interface | Preserve language and translation lifecycle. |
| D-DOC-002 | Metadata header is profile-dependent, not universal to every Markdown file. | Bundle §A | Bundle §I; §AF.2 | APPROVED | HL-STD-005 / planned HL-STD-006 interface | Profile exceptions remain binding. |
| D-DOC-003 | Core and conditional repository documentation files are distinguished by applicability. | Bundle §A | Bundle §O.3; §AF.4.1 | APPROVED | HL-STD-005 with HL-STD-003 applicability | O.3 M/C/O classifications remain intact; file mapping is deferred. |
| D-DOC-004 | Adopt modular documentation directories such as architecture, decisions, reports, standards, guides and templates. | Bundle §A | Bundle §L; §AF.2 | APPROVED | HL-STD-005 | Directory creation remains conditional. |
| D-DOC-005 | Use ADR for architecture decisions and a simpler register for other decisions. | Bundle §A | Bundle §R; §AF.2 | APPROVED | HL-STD-005 | Shared index and record-type distinction preserved. |
| D-DOC-006 | AGENTS.md is mandatory in active repositories, independently of whether AI agents are currently used; lifecycle qualifications remain applicable. | Bundle §A | Bundle §B, §O.3, §AF.2 | APPROVED | HL-STD-005 with HL-STD-003/004 | Platform inheritance remains unverified; this does not make AGENTS.md present in this repository. |
| D-DOC-007 | License selection remains an individual project decision; no global license is imposed. | Bundle §A | Bundle §O.3; §AF.4.1 | APPROVED | Repository owner / HL-STD-003 interface | O.3 applicability is not a license selection. |
| D-DOC-008 | SECURITY.md route and responsible contact require an approved, verified route. | Bundle §A | Bundle §O; §AF.4.1 | APPROVED | HL-STD-003 security interface | Actual route remains pending where unverified. |
| D-DOC-009 | Automated reports use UTC; local presentation may use Europe/Warsaw, with later naming and timestamp qualifications preserved. | Bundle §A | Bundle §U; §X.2; §AF.2 | APPROVED | HL-STD-005 / HL-STD-004 interface | Time convention is not operational evidence. |
| D-DOC-010 | Initial automated control is warning/advisory, not PR-blocking enforcement. | Bundle §A | Bundle §AB; §AF.4.4 | APPROVED | HL-STD-005 / HL-STD-003 enforcement interface | Enforcing Mode remains disabled. |
| D-DOC-011 | Templates are centrally maintained and locally consumed without automatic overwrite. | Bundle §A | Bundle §AB; §AF.4.4 | APPROVED | HL-STD-005 | Local instances remain identifiable. |
| D-DOC-012 | New repositories follow the applicable approved policy; existing repositories undergo controlled gradual migration. | Bundle §A | Bundle §B, §AF.4.4 | APPROVED | HL-STD-005 / HL-STD-003 | Migration is not authorized by this task. |
| D-DOC-013 | Experimental and archived repositories may receive a limited documentation profile. | Bundle §A | Bundle §B, §O.3 | APPROVED | HL-STD-005 with HL-STD-003 lifecycle | Lifecycle evidence remains required. |
| D-DOC-014 | Allocate HL-STD-005 as the documentation standard identifier. | Bundle §B | Bundle §D; §AF.2 | APPROVED | Organization Owner / portfolio | Allocation does not approve the document or make it effective. |
| D-DOC-015 | Exceptions have explicit status, scope and effectiveness conditions. | Bundle §B | Bundle §D; §AF.4.4 | APPROVED | HL-STD-003 exception interface | Exception does not convert failure to compliance. |
| D-DOC-016 | README.md retains its original M classification; minimum content is determined by the applicable documentation profile. | Bundle §B | Bundle §D; §O.3; §AF.4.1 | APPROVED | HL-STD-005 / HL-STD-003 | Apply O.3 conditions; do not infer universal identical files. |
| D-DOC-017 | Decision register and ADR have separate roles. | Bundle §B | Bundle §R; §AF.2 | APPROVED | HL-STD-005 | Common index remains required. |
| D-DOC-018 | Central templates are consumed through identifiable local instances. | Bundle §B | Bundle §AB; §AF.4.4 | APPROVED | HL-STD-005 | No automatic overwrite. |
| D-DOC-019 | Active repository is a defined applicability criterion. | Bundle §B | Bundle §D; §O.3 | APPROVED | HL-STD-005 with HL-STD-003 lifecycle | Definition consumes lifecycle evidence. |
| D-DOC-020 | Multi-type repositories receive a combined documentation profile. | Bundle §B | Bundle §D; §AF.4.1 | APPROVED | HL-STD-005 with HL-STD-004/003 | Monorepo topology is preserved. |
| D-DOC-021 | Missing lifecycle is handled explicitly rather than assumed. | Bundle §C | Bundle §D; §AF.4.1 | APPROVED | HL-STD-005 / HL-STD-003 | `UNCLASSIFIED` remains distinct from compliance. |
| D-DOC-022 | Hybrid metadata model uses YAML front matter with special-artifact exceptions. | Bundle §E | Bundle §I; §AF.2 | APPROVED | HL-STD-005 / planned HL-STD-006 | Planned metadata standard is not effective. |
| D-DOC-023 | Metadata profiles include F-FORMAL, F-TECHNICAL, F-USER, F-ROOT and F-TEMPLATE. | Bundle §E | Bundle §I | APPROVED | HL-STD-005 / planned HL-STD-006 | Profile meaning preserved. |
| D-DOC-024 | Document IDs are organizationally unique and persistent. | Bundle §E | Bundle §I | APPROVED | HL-STD-005 / planned HL-STD-006 | No new IDs allocated here. |
| D-DOC-025 | Formal document status is distinct from version lifecycle. | Bundle §E | Bundle §I | APPROVED | HL-STD-005 / planned HL-STD-006 | Status and version remain separate. |
| D-DOC-026 | Document versions use MAJOR.MINOR.PATCH semantics. | Bundle §E | Bundle §I | APPROVED | HL-STD-005 / planned HL-STD-006 | No implementation claim. |
| D-DOC-027 | The full commit SHA is recorded in an external baseline record without self-reference. | Bundle §E | Bundle §I; §AF.2 | APPROVED | HL-STD-005 | The commit containing this register is not embedded as its own baseline SHA. |
| D-DOC-028 | Single-person projects may explicitly combine roles. | Bundle §E | Bundle §I | APPROVED | HL-STD-005 / HL-STD-003 | No fictitious reviewer is created. |
| D-DOC-029 | `docs/` uses modular, need-based taxonomy. | Bundle §J | Bundle §L; §AF.2 | APPROVED | HL-STD-005 | Conditional directories remain conditional. |
| D-DOC-030 | Central and component documentation are separated. | Bundle §J | Bundle §L | APPROVED | HL-STD-005 / HL-STD-003 topology | Canonical-source boundaries preserved. |
| D-DOC-031 | Decisions and formal audit/acceptance reports have canonical locations. | Bundle §J | Bundle §L | APPROVED | HL-STD-005 | Location is design baseline, not implementation. |
| D-DOC-032 | Central templates live in `templates/documentation/`, outside `docs/`. | Bundle §J | Bundle §L; §AB | APPROVED | HL-STD-005 | Local instances remain distinct. |
| D-DOC-033 | Migration is gradual and requires separate authorization for approved artifacts. | Bundle §J | Bundle §L; §AF.4.4 | APPROVED | HL-STD-005 / HL-STD-003 | No automatic migration or overwrite. |
| D-DOC-034 | Prefer a verified private vulnerability-reporting mechanism. | Bundle §M | Bundle §O.2; §AF.2 | APPROVED | HL-STD-003 security owner | Actual availability remains pending verification. |
| D-DOC-035 | Licensing is decided per repository; no global license. | Bundle §M | Bundle §O.2 | APPROVED | Repository owner / HL-STD-003 | Concrete license is not selected by HL-STD-005. |
| D-DOC-036 | AGENTS.md is tool-neutral; tool-specific inheritance requires verification. | Bundle §M | Bundle §O.2 | APPROVED | HL-STD-005 / HL-STD-003 | No AGENTS.md exists in this repository. |
| D-DOC-037 | Central templates, identifiable local instances and controlled manual migration. | Bundle §M | Bundle §O.2; §AF.4.4 | APPROVED | HL-STD-005 | Implementation remains unauthorized. |
| D-DOC-038 | Architecture level 1–3 is chosen by actual complexity, integration and risk. | Bundle §P | Bundle §R.2 | APPROVED | HL-STD-005 | Not determined by technology alone. |
| D-DOC-039 | Decision namespace is stable; existing IDs are not renumbered. | Bundle §P | Bundle §R.2 | APPROVED | HL-STD-005 | No D-DOC identifier allocation here. |
| D-DOC-040 | ADR and other decisions have separate types and a common index. | Bundle §P | Bundle §R.2 | APPROVED | HL-STD-005 | Traceability preserved. |
| D-DOC-041 | Editable diagram source is canonical; no single tool is mandated. | Bundle §P | Bundle §R.2 | APPROVED | HL-STD-005 | Export remains derived artifact. |
| D-DOC-042 | Formal reports are distinguished from automated/helper artifacts. | Bundle §S | Bundle §U.2 | APPROVED | HL-STD-005 | Evidence identity retained. |
| D-DOC-043 | Verification result, auditor recommendation and owner decision are independent layers. | Bundle §S | Bundle §U.2; §AF.4.2 | APPROVED | HL-STD-005 / Organization Owner | Do not merge PASS with GO or APPROVED. |
| D-DOC-044 | Evidence statuses distinguish availability from sufficiency and verification. | Bundle §S | Bundle §U.2 | APPROVED | HL-STD-005 / HL-STD-003 | Current evidence gaps remain visible. |
| D-DOC-045 | Europe/Warsaw presentation and full offset timestamps provide chronology. | Bundle §S | Bundle §U.2 | APPROVED | HL-STD-005 / HL-STD-004 | Does not prove external events. |
| D-DOC-046 | Formal acceptance requires identifiable baseline, evidence, resolved criteria and owner decision. | Bundle §S | Bundle §U.2; §AF.3 | APPROVED | Organization Owner | Exceptions require formal approval. |
| D-DOC-047 | Own documentation uses UTF-8 without BOM and LF, subject to special artifacts. | Bundle §V | Bundle §X.2 | APPROVED | HL-STD-005 | File encoding is checked for this package only as applicable. |
| D-DOC-048 | Unicode is supported with context-dependent character controls. | Bundle §V | Bundle §X.2 | APPROVED | HL-STD-005 / HL-STD-004 | Identifier restrictions remain contextual. |
| D-DOC-049 | Markdown uses a portable core and controlled extensions. | Bundle §V | Bundle §X.2 | APPROVED | HL-STD-005 | Significant whitespace is preserved. |
| D-DOC-050 | Terminology, source semantics and translation lifecycle remain explicit. | Bundle §V | Bundle §X.2; §AF.2 | APPROVED | HL-STD-005 / planned HL-STD-006 | No planned standard is made effective. |
| D-DOC-051 | Nonconformance, warning and enforcement are separate; initial control is advisory. | Bundle §V | Bundle §X.2; §AF.4.4 | APPROVED | HL-STD-003/005 interface | Enforcing Mode requires separate approval. |
| D-DOC-052 | One independent validation engine can serve local control and future CI. | Bundle §Y | Bundle §AB.2 | APPROVED | HL-STD-005 / planned HL-STD-008 | Design only; no engine exists here. |
| D-DOC-053 | Future workflow should be a thin caller of the common engine after platform verification. | Bundle §Y | Bundle §AB.2; §AF.2 | APPROVED | HL-STD-003/005 interface | GitHub functions and permissions remain pending. |
| D-DOC-054 | Enforcing Mode follows warning pilot and separate formal acceptance. | Bundle §Y | Bundle §AB.2; §AF.4.4 | APPROVED | HL-STD-003 | Approval does not activate blocking mode. |
| D-DOC-055 | Repository profile and deterministic configuration cannot lower requirements. | Bundle §Y | Bundle §AB.2 | APPROVED | HL-STD-005 / HL-STD-003 | Configuration is design-only. |
| D-DOC-056 | Compliance result, reporting, exit code and enforcement remain independent. | Bundle §Y | Bundle §AB.2; §AF.4.2 | APPROVED | HL-STD-005 / HL-STD-008 interface | No implementation result is claimed. |
| D-DOC-057 | Pilot candidates require profile, representativeness, responsibility, security and rollback evidence. | Bundle §AC–AF | Bundle §AF.2; §AF.4.3 | APPROVED | Organization Owner / HL-STD-005 | Candidate selection and pilot remain pending. |
| D-DOC-058 | RTM requires 100% mapping, verification, test-design and evidence-definition coverage, no unresolved gaps/conflicts and formal acceptance before implementation. | Bundle §AD | Bundle §AF.2; §AF.4.1 | APPROVED | HL-STD-005; Organization Owner acceptance | Independently approved gate; not dependent on HL-STD-007. Metrics are not achieved. |
| D-DOC-059 | Standard, implementation, QA, pilot, independent assessment and owner decision responsibilities are separated. | Bundle §AD | Bundle §AF.2; §AF.4.3 | APPROVED | HL-STD-005 interface; Organization Owner decision authority | Future HL-STD-007 does not own the entire process. Execution is pending. |
| D-DOC-060 | GitHub functions and permissions require separate verification. | Bundle §AD | Bundle §AF.2; §AF.4.4 | APPROVED | HL-STD-003 / Organization Owner | Missing platform capability blocks dependent mechanisms only. |

## Owner-approved proposal dispositions

| Proposal | Disposition | Binding qualification |
|---|---|---|
| P-DOC-001 | APPROVED WITH CORRECTIONS | Preserve O.3 and original M/C/O classifications; individual applicability mapping is Stage 4.5.11 work. |
| P-DOC-002 | APPROVED | Establish a provenance-backed requirements input set during Stage 4.5.11. |
| P-DOC-003 | APPROVED | HL-STD-006–008 remain planned and ineffective as normative standards. |
| P-DOC-004 | APPROVED WITH CORRECTIONS | Separate decision authority, normative owner, consumer, dependency status and verification status. |
| P-DOC-005 | APPROVED WITH CORRECTIONS | Preserve `target_requirements`, `current_requirements`, `applied_exceptions` and `observed_documentation_state`. |

No proposal is converted into a new canonical D-DOC identifier.
