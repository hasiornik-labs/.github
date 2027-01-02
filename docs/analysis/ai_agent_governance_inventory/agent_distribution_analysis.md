# Agent Distribution Analysis

## Recommended analytical model

Use a central, versioned role definition as the canonical source and generate or manually synchronize platform adapters only after owner approval. A repository profile should select a subset of roles and preserve the consuming repository's local instructions. Copilot and Codex should receive separate adapters because their discovery rules, tools, model controls and account boundaries differ.

The proposed flow is:

`canonical role definition -> approved repository profile -> platform adapter -> local verification -> recorded version`

The flow is a design recommendation, not an implemented framework. No automatic organization-wide distribution should be assumed.

## Required controls

- Pin every distributed artifact to a canonical version and record source hash/version.
- Preserve local `AGENTS.md` and platform-specific instructions; do not overwrite local policy silently.
- Make profile selection explicit, with `minimal`, `documentation`, `software`, and future domain profiles as owner-approved examples only.
- Support dry-run diff, review, rollback to the previous adapter version, and a stale-consumer report.
- Keep one active specialist by default, consistent with D-AI-007; delegation must be explicit and bounded.
- Treat platform settings, permissions and organization policies as external evidence, not generated documentation.
- Record distribution success separately from capability support and functional verification.

## Compatibility implications

Copilot's documented repository, organization and user customization locations cannot be treated as interchangeable across all clients. Codex's AGENTS.md discovery is hierarchical from global to repository subdirectories, so an adapter must avoid duplicating or contradicting more-specific instructions. Skills are suitable for progressive context loading; always-on instructions should remain short.

## Rollback

Rollback must restore the prior adapter/profile version and preserve the failed artifact and validation report. It must not delete or rewrite local instructions. Any normative change, publication, repository setting, permission change or pilot authorization remains an Organization Owner decision.
