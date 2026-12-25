import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent


class CheckpointTests(unittest.TestCase):
    def test_checkpoint_fields(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        # Ignore the abbreviated outline before the copyable template.
        example = readme.partition("\n## The template\n")[2]
        templates = {
            "README.md": example.partition("```markdown\n")[2].partition("\n```")[0],
            "RESPAWN_TEMPLATE.md": (ROOT / "RESPAWN_TEMPLATE.md").read_text(encoding="utf-8"),
        }
        fields = {
            "Snapshot": r".*<sha>.*<date>",
            "Build": r".*<command>.*<status>",
            "Runtime": r".*<exact versions(?:, [^>\n]+)?>",
        }
        for name, template in templates.items():
            header = template.partition("\n---")[0]
            for field, value in fields.items():
                with self.subTest(template=name, field=field):
                    self.assertRegex(header, rf"(?m)^> - {field}: {value}")
