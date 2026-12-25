import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent
SECTION = re.compile(r"^## [0-9]+\. .+$", re.MULTILINE)


class TemplateTests(unittest.TestCase):
    def test_numbered_sections_match(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        template = (ROOT / "RESPAWN_TEMPLATE.md").read_text(encoding="utf-8")

        # Skip the abbreviated outline earlier in the README.
        _, heading, example = readme.partition("\n## The template\n")
        self.assertTrue(heading, "Missing README template")
        sections = SECTION.findall(template)
        self.assertTrue(sections, "Missing numbered sections in RESPAWN_TEMPLATE.md")
        self.assertEqual(SECTION.findall(example), sections)
