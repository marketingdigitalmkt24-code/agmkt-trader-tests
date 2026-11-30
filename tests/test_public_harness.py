"""Tests for the public test harness only; no application logic is included."""

from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class PublicHarnessTests(unittest.TestCase):
    def test_scope_documentation_exists(self):
        readme = " ".join((ROOT / "README.md").read_text(encoding="utf-8").split())
        self.assertIn("public, non-production test workspace", readme)
        self.assertIn("The private repository remains the sole source of truth", readme)

    def test_security_policy_exists(self):
        policy = (ROOT / "SECURITY.md").read_text(encoding="utf-8")
        self.assertIn("All test fixtures must be synthetic", policy)
        self.assertIn("may deploy", policy)

    def test_environment_files_are_ignored(self):
        ignore = (ROOT / ".gitignore").read_text(encoding="utf-8").splitlines()
        self.assertIn(".env", ignore)
        self.assertIn(".env.*", ignore)


if __name__ == "__main__":
    unittest.main()
