# Repository Classification Model — Revision 02

**Status:** STAGE 4.3.2 — CLOSED — APPROVED DESIGN BASELINE — REVISION 02
**Authority:** HL-STD-004 v1.0.0, §11. This model does not create a competing taxonomy.

## Classification rules

| Rule ID | Rule |
|---|---|
| RULE-CLS-001 | `repository_class` is exactly one HL-STD-004 class: CLS-001 through CLS-007. |
| RULE-CLS-002 | Ordinary lifecycle transitions preserve `repository_class`. |
| RULE-CLS-003 | A class change requires an explicit, documented, authorized and HL-STD-004-compatible classification decision; previous class and decision history are retained. |
| RULE-CLS-004 | Repository type and lifecycle state are separate attributes. A GitHub archive flag is not by itself an organizational lifecycle transition. |
| RULE-CLS-005 | A separate archival copy is CLS-007 from its initial assignment and is not reactivated in place. |

## Existing classes and exact applicability groups

| Class ID | Existing HL-STD-004 name | Governance consequence |
|---|---|---|
| CLS-001 | Production or normal product | Normal maintenance, reviewed change and release ownership where releases exist |
| CLS-002 | Dedicated experiment | Objective, owner, review point and explicit promotion/retirement disposition |
| CLS-003 | Proof of concept | Validation purpose and explicit continuation, promotion or retirement disposition |
| CLS-004 | Template | Consumer-impact and compatibility evidence where the template is published |
| CLS-005 | Library | Compatibility and release evidence are relevant where consumers/releases exist |
| CLS-006 | Archived original | Historical repository with preserved history; ordinary development restricted |
| CLS-007 | Separate archival copy | Evidence-preserving copy with provenance and integrity evidence; no ordinary development |

Exact groups used below:

- `G-PRIMARY = {CLS-001, CLS-002, CLS-003, CLS-004, CLS-005}`;
- `G-ARCHIVED-ORIGINAL = {CLS-006}`;
- `G-ARCHIVAL-COPY = {CLS-007}`;
- `G-NON-ARCHIVAL = G-PRIMARY`;
- `G-CONSUMER-RELEVANT = {CLS-001, CLS-004, CLS-005}` when the repository actually publishes a product, template or library release.

## Initial assignment

An intent to create a repository is not a governed repository and may be
recorded as `LC-STATE-001 PROPOSED`. An existing repository discovered or
created within scope must receive an inventory record, accountable owner and
one of the seven classes before ordinary governance activity is claimed.
Existing repositories do not have to replay historical states: their initial
state is assigned directly from evidence to `DEVELOPMENT`, `ACTIVE`,
`LIMITED-MAINTENANCE`, `SUSPENDED` or `RETIRING`. An existing repository with
missing mandatory identity, owner or class evidence is an onboarding finding,
not an excuse to bypass REQ-GOV-0003 or REQ-GOV-0005.

A separate archival copy is initialized directly as `CLS-007 / ARCHIVED` with
copy provenance, source reference and integrity evidence. It does not pass
through `PROPOSED` or ordinary development.

An existing archived original is initialized directly as `CLS-006 / ARCHIVED`
when its identity, inventory record, accountable owner, class, available
historical evidence, provenance and integrity evidence are recorded. It does
not replay fictional historical transitions. If legacy evidence is incomplete,
the limitation, responsible role and preserved evidence are recorded and the
approved exception interface is used where justified; no historical fact is
fabricated and no competing class is created.

Traceability: REQ-GOV-0003, 0004, 0005, 0011, 0023, 0033; D-GOV-007,
D-GOV-020, D-GOV-022, D-GOV-023.
