# HL-STD-005 — Documentation Standards

**Status:** APPROVED DESIGN BASELINE / PLANNED, UNPUBLISHED  
**Canonical language:** English  
**Implementation status:** local validator implementation authorized; publication and enforcement remain unauthorized.

## Authority and scope

This implementation derives from the accepted 220-row requirements baseline and D-DOC-001–060. HL-STD-001–004 remain authoritative for their existing domains. This document does not replace them, allocate new requirements, or activate enforcement.

Applicability is evaluated per repository profile, topology, lifecycle, visibility and component scope. Conditional, optional and not-applicable results remain distinct from compliance and execution results. Unknown predicates remain unresolved.

## Required implementation boundaries

- English is the canonical source language; translations remain auxiliary where applicable.
- Metadata is profile- and document-type-dependent; no universal metadata header is imposed.
- O.3 applicability is preserved as M14/C21/O1 across the six approved files and six repository domains.
- Single-component and multi-component/monorepo topologies are distinct supported models.
- UTF-8, Markdown, naming, links, reports, decisions, templates and manual routes are evaluated by their approved rule families.
- Exceptions require explicit evidence and do not silently change applicability.
- The validator is read-only and does not modify inspected repositories.

## Status model

Applicability, compliance, execution, exception, link and enforcement statuses are separate. Enforcing Mode is DISABLED. Local validation may produce PASS, FAIL, UNRESOLVED, NOT_APPLICABLE or MANUAL_REVIEW findings; it must not convert unknown conditions into PASS.

## Reporting and time

User-facing report names and presentation use Europe/Warsaw. Report metadata uses full ISO 8601 with offset. Technical chronology may additionally use UTC. Reports contain source identity, profile, findings, statuses and evidence references.
