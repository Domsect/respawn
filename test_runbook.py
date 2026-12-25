import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent
PHASES = ["Prepare", "Data layer", "Third parties", "Application", "Verification"]


class RecoveryRunbookTests(unittest.TestCase):
    def test_recovery_order_and_verification(self):
        for filename in ("README.md", "RESPAWN_TEMPLATE.md"):
            with self.subTest(template=filename):
                document = (ROOT / filename).read_text(encoding="utf-8")
                # The README also contains an outline before the full template.
                _, heading, rest = document.rpartition("## 12. Disaster recovery runbook")
                self.assertTrue(heading, "Missing recovery runbook")
                runbook, _, following = rest.partition("\n## ")
                phases = re.findall(r"^\*\*Phase ([^*\n]+)\*\*", runbook, re.M)
                labels = [phase.partition(" (")[0] for phase in phases]
                self.assertEqual(labels, [f"{i} — {name}" for i, name in enumerate(PHASES)])

                verification = runbook.rsplit("**Phase ", 1)[-1]
                self.assertRegex(verification, r"§14\b")
                self.assertIn("\n## 14. E2E acceptance matrix", following)
