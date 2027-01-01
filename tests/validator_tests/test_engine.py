import json
import tempfile
import unittest
from pathlib import Path

from documentation_validator.engine import config_check, load_baseline, result_document, validate_repository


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


if __name__ == "__main__":
    unittest.main()
