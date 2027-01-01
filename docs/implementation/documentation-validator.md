# Documentation Validator — Local Implementation

## Scope

This local implementation provides a read-only Python 3.10 validator for the accepted HL-STD-005 design baseline. It loads the canonical requirements, applicability, rule, scenario, evidence and source-atom catalogs from `docs/analysis/documentation_requirements/`.

It supports configuration validation, repository scanning, profile/applicability status separation, rule-family routing, manual-review routes, exception status, local-link checks, UTF-8/BOM checks, metadata inspection, structured JSON reports and the approved exit-code precedence:

`3 > 2 > 1 > 0`

- `3`: configuration or execution error;
- `2`: one or more failed checks;
- `1`: unresolved/manual findings without a failure;
- `0`: no failure or unresolved finding.

`--warning-mode` allows unresolved/manual findings to be reported without changing the result data; failures still return 2.

## Usage

```powershell
$env:PYTHONPATH = "src"
python -m documentation_validator.cli baseline-check
python -m documentation_validator.cli config-check config/documentation_validator/config.json
python -m documentation_validator.cli validate . --warning-mode --output output/validation.json
```

The validator never edits the inspected repository and always reports `enforcement_status=DISABLED`.

## Verification state

The implementation test suite contains positive, negative/read-only and baseline-integrity tests. The current repository scan is evidence of this repository’s present state only; it is not a pilot result or operational compliance acceptance. GitHub Actions integration, migration and enforcement remain deferred.

