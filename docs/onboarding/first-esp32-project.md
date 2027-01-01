# First HASIORNIK LABS ESP32 Project — Onboarding Checklist

This checklist is for the first new HASIORNIK LABS firmware repository. It prepares controlled adoption of the approved documentation design; it does not publish HL-STD-005, enable enforcement, or replace the required operational pilot.

## Before repository creation

- [ ] Organization Owner approves the repository name and owner.
- [ ] Use the approved repository naming convention and record the project identity, lifecycle, visibility and Firmware profile.
- [ ] Record whether the repository is single-component or a monorepo and identify its firmware/application components.
- [ ] Confirm the repository is a new HASIORNIK LABS project, not a migration of a personal repository.

## Initial repository content

- [ ] Add the applicable central templates: `README.md`, `AGENTS.md`, `CHANGELOG.md`, `CONTRIBUTING.md`, `SECURITY.md` and `LICENSE` according to the resolved profile and applicability matrix.
- [ ] Complete document identity, owner, status, purpose, scope, dates and links using the central templates.
- [ ] Record firmware-specific build, board, toolchain, hardware, flashing and test information where applicable.
- [ ] Use English as the canonical source language, UTF-8 without BOM, approved naming conventions and resolvable local links.
- [ ] Keep optional and conditional documents separate from mandatory documents; record unresolved predicates instead of inventing applicability.

## Initial validation

- [ ] Run the local validator in WARNING MODE against the new repository with the resolved Firmware profile and topology.
- [ ] Preserve the JSON report, execution command, stdout, stderr and exit code.
- [ ] Classify documentation findings separately from technical execution errors.
- [ ] Resolve applicable local defects and record manual-review or platform-dependent checks explicitly.
- [ ] Do not enable Enforcing Mode or block repository changes based on this initial run.

## Adoption and future pilot evidence

- [ ] Obtain the applicable owner authorization for the initial controlled adoption.
- [ ] Record the repository commit, profile facts, validator version/configuration and rollback reference.
- [ ] When the approved three-repository operational pilot is authorized, include this project only if it satisfies D-DOC-057 and obtain an independent reference assessment.
- [ ] Preserve pilot reports, expected-findings references, metrics and corrections as separate operational evidence.

The Software and Firmware pilot remains deferred until suitable HASIORNIK LABS projects exist and the D-DOC-057–060 prerequisites are met.
