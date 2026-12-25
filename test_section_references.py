import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent
NUMBER = r"(\d+(?:\.\d+)*)"
REFERENCE = re.compile(rf"§[ \t]*{NUMBER}(?:[ \t]*[-–][ \t]*§?[ \t]*{NUMBER})?")


def readme_template(readme):
    match = re.search(
        r"^## The template[ \t]*$.*?^ {0,3}```markdown[ \t]*\n(.*?)^ {0,3}```[ \t]*$",
        readme, re.MULTILINE | re.DOTALL,
    )
    if not match:
        raise ValueError("README template block not found")
    return match[1]


def broken_references(spec):
    # Examples inside the standalone spec are not part of its outline.
    prose = re.sub(r"^ {0,3}```[^\n]*\n.*?^ {0,3}```[ \t]*$", "", spec, flags=re.M | re.S)
    headings = set(re.findall(r"^## (\d+)\. ", prose, re.M))
    headings.update(re.findall(r"^### (\d+\.\d+) ", prose, re.M))
    errors = []
    for match in REFERENCE.finditer(prose):
        start, end = match.groups()
        if end is None:
            if start not in headings:
                errors.append(match[0])
        elif "." in start or "." in end or int(start) > int(end):
            errors.append(f"invalid range {match[0]}")
        else:
            for number in range(int(start), int(end) + 1):
                if str(number) not in headings:
                    errors.append(f"{match[0]} missing §{number}")
                    break
    return errors


class SectionReferences(unittest.TestCase):
    def test_templates(self):
        for name in ("README.md", "RESPAWN_TEMPLATE.md"):
            with self.subTest(file=name):
                spec = (ROOT / name).read_text(encoding="utf-8")
                if name == "README.md":
                    spec = readme_template(spec)
                self.assertEqual(broken_references(spec), [])

    def test_forward_references_and_punctuation(self):
        spec = "§0, §1–2 (§2.1).\n## 0. Intro\n## 1. A\n## 2. B\n### 2.1 C"
        self.assertEqual(broken_references(spec), [])

    def test_spaced_references(self):
        spec = "## 1. A\n§ 1, § 15, § 1 – § 2"
        self.assertEqual(broken_references(spec), ["§ 15", "§ 1 – § 2 missing §2"])

    def test_exact_targets(self):
        spec = "## 10. A\n### 10.1 B\n§1, §10.2, §10."
        self.assertEqual(broken_references(spec), ["§1", "§10.2"])

    def test_ranges(self):
        spec = "## 1. A\n## 3. B\n§1–3, §3-4, §3–1"
        self.assertEqual(broken_references(spec), [
            "§1–3 missing §2", "§3-4 missing §4", "invalid range §3–1",
        ])

    def test_examples_cannot_supply_targets(self):
        spec = "```bash\n## 1. Example\n§99\n```\nSee §1."
        self.assertEqual(broken_references(spec), ["§1"])

    def test_readme_outline_cannot_supply_targets(self):
        readme = ("```markdown\n## 1. Outline\n```\n## The template\n"
                  "```markdown\nSee §1.\n```  \n")
        self.assertEqual(broken_references(readme_template(readme)), ["§1"])

    def test_heading_between_examples(self):
        spec = "§1\n```\nfoo\n```  \n## 1. A\n```\nbar\n```"
        self.assertEqual(broken_references(spec), [])
