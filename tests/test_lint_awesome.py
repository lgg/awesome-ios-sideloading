import unittest

from scripts.lint_awesome import AUXILIARY_SECTIONS, TITLE, prepare


def sample(body=""):
    return (
        f'<h1 align="center">{TITLE}</h1>\n\n'
        '<a href="https://awesome.re">\n'
        '  <img src="https://awesome.re/badge.svg" alt="Awesome"/>\n'
        '</a>\n\n' + body
    )


class AwesomeLintProfileTests(unittest.TestCase):
    def test_title_and_badge_are_adapted(self):
        result = prepare(sample("## Contents\n\n- [Projects](#projects)\n"))
        self.assertIn(f"# {TITLE} [![Awesome]", result)
        self.assertNotIn("<h1", result)
        self.assertIn("- [Projects](#projects)", result)
        self.assertEqual(result.count("https://awesome.re/badge.svg"), 1)

    def test_missing_title_or_badge_is_rejected(self):
        for text in (sample().replace(TITLE, "Other"), sample().replace("badge.svg", "other.svg")):
            with self.subTest(text=text), self.assertRaises(ValueError):
                prepare(text)

    def test_catalog_profile(self):
        body = "- **[Project](https://example.com/project)** — Description.\n"
        self.assertIn("- [Project](https://example.com/project) - Description.", prepare(sample(body)))
        self.assertNotIn("awesome-list-item", prepare(sample(body)).splitlines()[0])

    def test_auxiliary_scope_does_not_disable_main_catalog(self):
        result = prepare(sample(f"## {AUXILIARY_SECTIONS[0]}\n\n- Guide.\n\n## Projects\n\n- Project.\n"))
        self.assertIn("<!--lint disable awesome-list-item-->", result)
        self.assertIn("<!--lint enable awesome-list-item-->\n\n## Projects", result)

