import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "validate_catalog.py"
SPEC = importlib.util.spec_from_file_location("validate_catalog", SCRIPT)
assert SPEC and SPEC.loader
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)


class HeadingAnchorTests(unittest.TestCase):
    def test_punctuation_between_spaces_preserves_both_hyphens(self):
        heading = "October 2026 Apple ID / Anisette disruptions"
        self.assertEqual(validator.slugify(heading), "october-2026-apple-id--anisette-disruptions")
        self.assertNotIn("october-2026-apple-id-anisette-disruptions", validator.anchors("## " + heading))

    def test_simple_anchor(self):
        self.assertEqual(validator.slugify("Research notes and scope"), "research-notes-and-scope")


if __name__ == "__main__":
    unittest.main()
