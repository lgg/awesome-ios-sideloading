import importlib.util
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "validate_catalog.py"
SPEC = importlib.util.spec_from_file_location("validate_catalog", SCRIPT)
assert SPEC and SPEC.loader
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)


class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for name in validator.FILES:
            (self.root / name).write_text("", encoding="utf-8")

    def write_catalog(self, urls):
        entries = "\n".join(f"- **[Project]({url})** — Description." for url in urls)
        (self.root / "README.md").write_text(
            "# Catalog\n\n## Projects\n" + entries
            + "\n\n## Region-specific marketplaces\n", encoding="utf-8"
        )

    def test_valid_catalog(self):
        self.write_catalog([f"https://github.com/example/project-{i}" for i in range(20)])
        self.assertEqual(validator.check_catalog(self.root), ([], 20))

    def test_duplicate_primary_project(self):
        self.write_catalog(["https://github.com/example/project"] * 20)
        failures, count = validator.check_catalog(self.root)
        self.assertEqual(count, 20)
        self.assertTrue(any("Duplicate primary project entry" in f for f in failures))

    def test_missing_required_document(self):
        self.write_catalog([f"https://github.com/example/project-{i}" for i in range(20)])
        (self.root / "COMPATIBILITY.md").unlink()
        self.assertIn("Required file missing: COMPATIBILITY.md", validator.check_catalog(self.root)[0])

    def test_reversed_markers(self):
        (self.root / "README.md").write_text(
            "# Catalog\n\n## Region-specific marketplaces\n\n## Projects\n", encoding="utf-8"
        )
        self.assertIn("README.md catalog section markers missing or out of order", validator.check_catalog(self.root)[0])

    def test_too_few_projects(self):
        self.write_catalog(["https://github.com/example/project"])
        self.assertIn("README.md should have at least 20 primary project entries", validator.check_catalog(self.root)[0])


if __name__ == "__main__":
    unittest.main()
