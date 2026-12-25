import unittest
from pathlib import Path


class RedactionExamples(unittest.TestCase):
    def test_shared_examples_keep_context_without_private_values(self):
        readme = Path(__file__).with_name("README.md").read_text(encoding="utf-8")
        guide = readme.split("## Before you share a checkpoint", 1)[1].split("\n## ", 1)[0]
        rows = [line.strip("|").split("|") for line in guide.splitlines() if line.startswith("| §")]
        self.assertEqual(len(rows), 3)
        before = "\n".join(source for _, source, _ in rows)
        shared = "\n".join(result for _, _, result in rows)

        for value in ("demo-only-key", "team-a", "demo-only-code", "demo-123", "alex@example.invalid"):
            with self.subTest(value=value):
                self.assertIn(value, before)
                self.assertNotIn(value, shared)

        for context in ("MAIL_KEY", "/callback", "<order-id>", "<test-user>"):
            self.assertIn(context, shared)
