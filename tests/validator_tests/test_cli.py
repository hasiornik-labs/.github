import subprocess
import sys
import unittest


class CliTests(unittest.TestCase):
    def test_baseline_check(self):
        result = subprocess.run([sys.executable, "-m", "documentation_validator.cli", "baseline-check"], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('"requirements": 220', result.stdout)


if __name__ == "__main__":
    unittest.main()
