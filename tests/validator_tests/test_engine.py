import json
import tempfile
import unittest
from pathlib import Path

from documentation_validator.engine import _local_links, config_check, load_baseline, resolve_profile, result_document, validate_repository


class EngineTests(unittest.TestCase):
    def test_baseline_integrity(self):
        data = load_baseline()
        self.assertEqual(len(data["requirements"]), 220)
        self.assertEqual(len(data["atoms"]), 353)
        for key in ("applicability", "rtm", "rules", "scenarios", "evidence"):
            self.assertEqual(len(data[key]), 220)

    def test_config_disables_enforcement(self):
        config = config_check(Path("config/documentation_validator/config.json"))
        self.assertEqual(config["enforcement_mode"], "DISABLED")

    def test_read_only_validation_and_status_separation(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "README.md").write_text("# Example\n", encoding="utf-8")
            before = (root / "README.md").read_bytes()
            results = validate_repository(root)
            self.assertEqual((root / "README.md").read_bytes(), before)
            self.assertTrue(all(result.enforcement_status == "DISABLED" for result in results))
            document = result_document(results)
            json.dumps(document)

    def test_all_o3_cells_resolve_by_domain_without_cross_domain_application(self):
        data = load_baseline()
        o3 = [row for row in data["applicability"] if "/" in row["file"]]
        self.assertEqual(len(o3), 36)
        by_id = {row["requirement_id"]: row for row in data["requirements"]}
        rules = {row["requirement_id"]: row for row in data["rules"]}
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name in {row["file"].split("/", 1)[0] for row in o3}:
                (root / name).write_text("# fixture\n", encoding="utf-8")
            for domain in ("Organizational", "Software", "Firmware", "Hardware", "Infrastructure", "Documentation"):
                results = validate_repository(root, data, resolve_profile(root, domain=domain))
                selected = {item.requirement_id: item for item in results if item.requirement_id in {row["requirement_id"] for row in o3}}
                self.assertEqual(len(selected), 36)
                for row in o3:
                    item = selected[row["requirement_id"]]
                    required_domain = row["file"].split("/", 1)[1]
                    designation = row["normative_level"].split(";", 1)[0]
                    if required_domain != domain:
                        self.assertEqual(item.applicability_status, "NOT_APPLICABLE")
                    elif designation == "M":
                        self.assertEqual(item.applicability_status, "APPLICABLE")
                    elif designation == "C":
                        self.assertEqual(item.applicability_status, "UNKNOWN")

    def test_encoding_and_link_checks_are_behavioral(self):
        data = load_baseline()
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "README.md").write_bytes(b"# Example\n[good](target.md)\n[bad](missing.md)\n")
            (root / "target.md").write_text("target\n", encoding="utf-8")
            status, broken = _local_links(root / "README.md", root)
            self.assertEqual(status, "FAIL")
            self.assertEqual(broken, ["missing.md"])

    def test_manual_route_contains_specific_instructions(self):
        with tempfile.TemporaryDirectory() as directory:
            results = validate_repository(Path(directory), profile=resolve_profile(Path(directory), domain="Organizational"))
            manual = [item for item in results if item.manual_route]
            self.assertTrue(manual)
            self.assertTrue(all(item.manual_instructions for item in manual))


if __name__ == "__main__":
    unittest.main()
