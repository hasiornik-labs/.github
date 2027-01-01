"""Baseline loading and read-only documentation validation.

The engine intentionally separates applicability, compliance, execution,
exception, link and enforcement statuses. It never writes to the inspected
repository and never enables enforcement.
"""

from __future__ import annotations

import csv
import json
import re
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[2]
CATALOG_DIR = ROOT / "docs" / "analysis" / "documentation_requirements"
KNOWN_FILES = {"README.md", "AGENTS.md", "CHANGELOG.md", "CONTRIBUTING.md", "SECURITY.md", "LICENSE"}
FAMILIES = (
    "BASE-*", "PROFILE-*", "META-*", "TEMPLATE-*", "ARCH-*", "DECISION-*",
    "EXCEPTION-*", "REPORT-*", "LANG-*", "ENC-*", "UNICODE-*", "MD-*",
    "LINK-*", "BRAND-*", "NAME-*", "CONFIG-*", "MANUAL-*",
)


@dataclass
class ValidationResult:
    requirement_id: str
    rule_family: str
    applicability_status: str
    compliance_status: str
    execution_status: str
    exception_status: str
    link_status: str
    enforcement_status: str
    finding: str
    evidence: list[str]
    manual_route: bool = False
    applicability_reason: str = ""
    manual_instructions: list[str] | None = None


def _read_csv(name: str, directory: Path = CATALOG_DIR) -> list[dict[str, str]]:
    with (directory / name).open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def load_baseline(directory: Path = CATALOG_DIR) -> dict[str, list[dict[str, str]]]:
    """Load the accepted canonical baseline and validate its basic shape."""

    names = {
        "requirements": "requirements_register.csv",
        "applicability": "requirements_applicability_matrix.csv",
        "rtm": "requirements_traceability_matrix.csv",
        "rules": "rule_mapping_catalog.csv",
        "scenarios": "verification_scenario_catalog.csv",
        "evidence": "evidence_definition_catalog.csv",
        "atoms": "source_atom_register.csv",
    }
    data = {key: _read_csv(name, directory) for key, name in names.items()}
    requirement_ids = {row["requirement_id"] for row in data["requirements"]}
    if len(requirement_ids) != len(data["requirements"]):
        raise ValueError("duplicate canonical requirement identifiers")
    if len(data["requirements"]) != 220:
        raise ValueError(f"expected 220 canonical requirements, got {len(data['requirements'])}")
    if len({row["atom_id"] for row in data["atoms"]}) != len(data["atoms"]):
        raise ValueError("duplicate source atom identifiers")
    for key in ("applicability", "rtm", "rules", "scenarios", "evidence"):
        ids = {row["requirement_id"] for row in data[key]}
        if ids != requirement_ids:
            raise ValueError(f"{key} requirement identifiers do not match canonical register")
    return data


def _family(row: dict[str, str], rules_by_id: dict[str, dict[str, str]]) -> str:
    return rules_by_id.get(row["requirement_id"], {}).get("rule_family", "MANUAL-*")


def _files_in_repo(repository: Path) -> set[str]:
    return {path.relative_to(repository).as_posix() for path in repository.rglob("*") if path.is_file()}


def _metadata_values(path: Path) -> dict[str, str]:
    values: dict[str, str] = {}
    if not path.exists():
        return values
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines()[:80]:
        match = re.match(r"^\s*(?:<!--\s*)?([A-Za-z][A-Za-z0-9 _-]{1,50})\s*:\s*(.*?)\s*(?:-->)?\s*$", line)
        if match:
            values[match.group(1).strip().lower().replace(" ", "_")] = match.group(2).strip()
    return values


def _local_links(path: Path, repository: Path) -> tuple[str, list[str]]:
    if not path.exists() or path.suffix.lower() not in {".md", ".markdown"}:
        return "NOT_APPLICABLE", []
    broken: list[str] = []
    for target in re.findall(r"\[[^]]+\]\(([^)]+)\)", path.read_text(encoding="utf-8", errors="replace")):
        target = target.split("#", 1)[0].strip()
        if not target or target.startswith(("http://", "https://", "mailto:")):
            continue
        candidate = (path.parent / target).resolve()
        if not candidate.exists():
            broken.append(target)
    return ("FAIL" if broken else "PASS"), broken


def resolve_profile(repository: Path, *, domain: str | None = None, topology: str = "single-component",
                    visibility: str = "unknown", lifecycle: str = "active",
                    optional_documents: set[str] | None = None) -> dict[str, Any]:
    """Resolve explicit profile facts without guessing unknown predicates."""

    resolved_domain = domain or ("Organizational" if repository.name == ".github" else "unknown")
    return {
        "domains": {resolved_domain} if resolved_domain != "unknown" else set(),
        "topology": topology,
        "visibility": visibility,
        "lifecycle": lifecycle,
        "optional_documents": optional_documents or set(),
        "profile_source": "explicit" if domain else "repository-name inference or unknown",
    }


def _applicability(app: dict[str, str], profile: dict[str, Any]) -> tuple[str, str, str]:
    """Return status, reason and normalized file name for an applicability row."""

    file_value = app.get("file", "")
    parts = file_value.split("/", 1)
    file_name = parts[0] if parts else ""
    required_domain = parts[1] if len(parts) == 2 else None
    designation = app.get("normative_level", "").split(";", 1)[0].strip()
    if required_domain and required_domain not in profile["domains"]:
        return "NOT_APPLICABLE", f"repository domain {profile['domains'] or 'unknown'} does not match {required_domain}", file_name
    if designation == "N/A":
        return "NOT_APPLICABLE", "source matrix designation is N/A", file_name
    if designation == "O" and file_name not in profile["optional_documents"]:
        return "NOT_APPLICABLE", "optional document is not selected by the repository profile", file_name
    if designation == "C":
        return "UNKNOWN", "conditional predicate requires repository facts or an explicit profile condition", file_name
    if designation == "M":
        return "APPLICABLE", "mandatory designation applies to the resolved profile", file_name
    return "UNKNOWN", "normative designation or predicate is not resolved", file_name


def _evaluate(row: dict[str, str], app: dict[str, str], rule: dict[str, str], repository: Path, files: set[str], profile: dict[str, Any]) -> ValidationResult:
    family = rule.get("rule_family", "MANUAL-*")
    applicability, applicability_reason, file_name = _applicability(app, profile)
    evidence = [app.get("evidence_requirement", ""), row.get("source_atom_ids", "")]
    exception_status = "NOT_EVALUATED"
    enforcement_status = "DISABLED"
    file_path = repository / file_name if file_name in KNOWN_FILES else repository / "README.md"

    if applicability == "NOT_APPLICABLE":
        return ValidationResult(row["requirement_id"], family, applicability, "NOT_APPLICABLE", "LOCAL_SCAN_COMPLETED",
                                exception_status, "NOT_APPLICABLE", enforcement_status, applicability_reason, evidence,
                                False, applicability_reason, [])
    if applicability == "UNKNOWN":
        return ValidationResult(row["requirement_id"], family, applicability, "UNRESOLVED", "LOCAL_SCAN_COMPLETED",
                                exception_status, "NOT_EVALUATED", enforcement_status, applicability_reason, evidence,
                                True, applicability_reason,
                                ["Resolve the repository domain/profile predicate.", app.get("conditional_trigger", ""),
                                 "Record the supporting repository fact or approved exception."])

    if family in {"BASE-*", "TEMPLATE-*", "ARCH-*", "NAME-*"} and file_name in KNOWN_FILES:
        compliance = "PASS" if file_name in files else "FAIL"
        finding = f"{file_name} {'exists' if compliance == 'PASS' else 'is missing'}"
        manual = False
    elif family in {"ENC-*", "UNICODE-*", "MD-*"} and file_name in KNOWN_FILES:
        if file_name not in files:
            compliance, finding = "FAIL", f"{file_name} is missing"
        else:
            raw = file_path.read_bytes()
            bom = raw.startswith(b"\xef\xbb\xbf")
            compliance = "PASS" if not bom else "FAIL"
            finding = "UTF-8 without BOM" if compliance == "PASS" else "UTF-8 BOM detected"
        manual = False
    elif family == "LINK-*" and file_name in KNOWN_FILES:
        link_status, broken = _local_links(file_path, repository)
        compliance = "PASS" if link_status != "FAIL" else "FAIL"
        finding = "local links resolve" if not broken else "broken local links: " + ", ".join(broken)
        manual = False
    elif family == "META-*" and file_name in KNOWN_FILES:
        metadata = _metadata_values(file_path)
        compliance = "PASS" if metadata else "UNRESOLVED"
        finding = "metadata-like fields found" if metadata else "metadata requires manual profile evaluation"
        manual = not bool(metadata)
    else:
        compliance = "UNRESOLVED"
        finding = f"{family} requires the documented manual or semi-automatic verification route"
        manual = True

    instructions = [] if not manual else [
        f"Review {row['requirement_id']} against source atom(s) {row.get('source_atom_ids', '')}.",
        f"Apply the predicate: {app.get('conditional_trigger', 'profile and source applicability')}.",
        f"Collect evidence {app.get('evidence_requirement', 'identified in the evidence catalog')} and record PASS, FAIL or INSUFFICIENT_EVIDENCE.",
    ]

    return ValidationResult(
        requirement_id=row["requirement_id"],
        rule_family=family,
        applicability_status=applicability,
        compliance_status=compliance,
        execution_status="LOCAL_SCAN_COMPLETED",
        exception_status=exception_status,
        link_status="NOT_EVALUATED" if family != "LINK-*" else ("PASS" if compliance == "PASS" else "FAIL"),
        enforcement_status=enforcement_status,
        finding=finding,
        evidence=[item for item in evidence if item],
        manual_route=manual,
        applicability_reason=applicability_reason,
        manual_instructions=instructions,
    )


def validate_repository(repository: Path, baseline: dict[str, list[dict[str, str]]] | None = None,
                        profile: dict[str, Any] | None = None) -> list[ValidationResult]:
    baseline = baseline or load_baseline()
    profile = profile or resolve_profile(repository)
    app_by_id = {row["requirement_id"]: row for row in baseline["applicability"]}
    rules_by_id = {row["requirement_id"]: row for row in baseline["rules"]}
    files = _files_in_repo(repository)
    return [_evaluate(row, app_by_id[row["requirement_id"]], rules_by_id[row["requirement_id"]], repository, files, profile) for row in baseline["requirements"]]


def result_document(results: Iterable[ValidationResult], profile: str = "auto") -> dict[str, Any]:
    results = list(results)
    counts: dict[str, int] = {}
    for result in results:
        counts[result.compliance_status] = counts.get(result.compliance_status, 0) + 1
    now = datetime.now().astimezone()
    return {
        "report_type": "documentation_validation",
        "profile": profile,
        "generated_at": now.isoformat(timespec="seconds"),
        "generated_at_utc": now.astimezone(timezone.utc).isoformat(timespec="seconds"),
        "enforcement_status": "DISABLED",
        "counts": counts,
        "results": [asdict(result) for result in results],
    }


def config_check(config: Path) -> dict[str, Any]:
    with config.open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    if data.get("enforcement_mode") != "DISABLED":
        raise ValueError("enforcement_mode must remain DISABLED")
    if data.get("schema_version") != "1.0":
        raise ValueError("unsupported configuration schema_version")
    return data
