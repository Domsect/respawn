import unittest
from pathlib import Path


class ShiftHandoffTest(unittest.TestCase):
    def test_ownership_changes_on_acknowledgement(self):
        readme = (Path(__file__).resolve().parents[1] / "README.md").read_text(encoding="utf-8")
        section = readme.split("### Changing shifts during recovery", 1)[1].split("\n##", 1)[0]
        rows = [line for line in section.splitlines() if line.startswith("|")]
        offer, reply = ([cell.strip() for cell in row.strip("|").split("|")] for row in rows[2:])

        _, incident, outgoing, request, owner, action = offer
        _, reference, incoming, acknowledgement, new_owner, next_action = reply
        self.assertEqual(owner, outgoing)
        self.assertNotEqual(incoming, outgoing)
        self.assertTrue(request.startswith(f"{incoming},"))
        self.assertEqual(reference, incident)
        self.assertEqual(acknowledgement, f"Acknowledged. I own {incident} now.")
        self.assertEqual(new_owner, incoming)
        self.assertTrue(action)
        self.assertEqual(next_action, action)
