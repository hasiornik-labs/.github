import subprocess
import sys
import json
import tempfile
import unittest
from pathlib import Path


class CliTests(unittest.TestCase):
    def test_baseline_check(self):
        result = subprocess.run([sys.executable, "-m", "documentation_validator.cli", "baseline-check"], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('"requirements": 220', result.stdout)

    def test_exit_code_one_for_unresolved_only(self):
        with tempfile.TemporaryDirectory() as directory:
            result = subprocess.run([sys.executable, "-m", "documentation_validator.cli", "validate", directory], capture_output=True, text=True)
        self.assertEqual(result.returncode, 1, result.stderr)

    def test_exit_code_two_for_known_missing_mandatory_file(self):
        with tempfile.TemporaryDirectory() as directory:
            result = subprocess.run([sys.executable, "-m", "documentation_validator.cli", "validate", directory, "--domain", "Organizational"], capture_output=True, text=True)
        self.assertEqual(result.returncode, 2, result.stderr)

    def test_exit_code_three_for_invalid_config(self):
        with tempfile.TemporaryDirectory() as directory:
            config = Path(directory) / "bad.json"
            config.write_text(json.dumps({"schema_version": "0", "enforcement_mode": "ENFORCING"}), encoding="utf-8")
            result = subprocess.run([sys.executable, "-m", "documentation_validator.cli", "config-check", str(config)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 3)


if __name__ == "__main__":
    unittest.main()
