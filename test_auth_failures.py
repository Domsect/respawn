import unittest
from pathlib import Path


def auth_section(filename):
    document = Path(__file__).with_name(filename).read_text(encoding="utf-8")
    # The README also lists section 7 in its introductory outline.
    _, heading, rest = document.rpartition("\n## 7. Auth & anti-abuse\n")
    if not heading:
        raise AssertionError(f"Missing auth section in {filename}")
    section = rest.partition("\n## ")[0]
    return " ".join(section.lower().split())


class AuthFailureTests(unittest.TestCase):
    def test_each_gate_requires_a_failure_outcome(self):
        for filename in ("README.md", "RESPAWN_TEMPLATE.md"):
            with self.subTest(template=filename):
                section = auth_section(filename)
                self.assertIn("every gate", section)
                self.assertIn("what triggers it", section)
                self.assertIn("what it checks", section)
                self.assertIn("what happens on failure", section)

    def test_full_template_requires_the_user_visible_error(self):
        section = auth_section("RESPAWN_TEMPLATE.md")
        self.assertIn("exact error the user sees", section)
