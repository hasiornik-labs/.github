# Compliance Assessment Model — Stage 4.3.7 Revision 01

Status: DRAFT — ANALYSIS & DESIGN ONLY.

## Assessment lifecycle

An assessment identifies a repository/resource and applicable approved requirements, selects a control criterion and evidence sources, evaluates evidence quality and records a result with provenance, assessor, time, scope and reassessment trigger. Applicability, satisfaction, evidence availability, evidence verification, exception, enforcement and implementation status remain separate dimensions.

Proposed result vocabulary: COMPLIANT (verified applicable criteria satisfied); NON_COMPLIANT (verified evidence demonstrates failure); INSUFFICIENT_EVIDENCE; UNKNOWN_APPLICABILITY; NOT_APPLICABLE (only with documented approved basis); EXCEPTION_APPLIES (does not equal compliance); CONFLICT (blocking). Missing or stale evidence yields insufficient evidence, not compliance or automatic non-applicability.

Evidence may be local, centrally provided or external/equivalent. Record identity, owner, provenance, scope, validity/freshness basis, integrity and verification method. Central inheritance is satisfied only when applicability and current evidence are verified for the target. Manual, automated and hybrid assessment are equivalent evidence approaches only when the criterion and authority permit.

Reassessment is event-driven and proportionate; no universal interval is proposed. Applicable events include lifecycle/class change, control or evidence change, incident, exception expiry and relevant release or ownership change.

## Shared namespace

Canonical CE registries are owned here: CTRL-CE, OP-CE, ATTR-CE, DER-CE, RULE-CE and EVID-CE. Applicability records are GOV-CE. No Stage 4.3.7 registry redefines REQ-GOV, D-GOV or prior MAR/SAO/Lifecycle semantics.
