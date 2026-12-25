"""Offline checks for the rollback instructions copied into each spec."""

import unittest
from pathlib import Path


class RollbackDrillTest(unittest.TestCase):
    def test_drill_safeguards(self):
        for name in ("README.md", "RESPAWN_TEMPLATE.md"):
            with self.subTest(template=name):
                text = Path(__file__).with_name(name).read_text(encoding="utf-8")
                section = text.partition("## 12. Disaster recovery runbook\n")[2]
                runbook = section.partition("\n## 13.")[0]
                drill = runbook.partition("### Isolated rollback drill")[2]
                self.assertTrue(drill, "Missing rollback drill in §12")
                steps = " ".join(drill.split())
                self.assertIn("offline sandbox", steps)
                self.assertIn("synthetic data", steps)
                self.assertRegex(steps, r"Abort before .*?production")
                self.assertRegex(steps, r"Stop writes.*?restore .*?build.*?fixture")
                self.assertRegex(steps, r"Verify .*?build ID.*?checksum.*?§14")
                self.assertIn("Abort on any mismatch", steps)
