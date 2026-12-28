"""Exercise the keep-all rule for versioned Respawn points offline."""

import unittest
from pathlib import Path
from tempfile import TemporaryDirectory


def freeze(destination, contents):
    with destination.open("xb") as snapshot:
        snapshot.write(contents)


def lost_versions(before):
    """Report prior snapshots that disappeared or changed, ignoring new ones."""
    return sorted(
        path.name for path, contents in before.items()
        if not path.is_file() or path.read_bytes() != contents
    )


class CheckpointRetention(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        root = Path(directory.name)
        self.oldest = root / "ENGINEERING_SPEC_6.05.16.md"
        self.latest = root / "ENGINEERING_SPEC_6.05.17.md"
        self.next_version = root / "ENGINEERING_SPEC_6.05.18.md"
        self.before = {self.oldest: b"first", self.latest: b"second"}
        for path, contents in self.before.items():
            path.write_bytes(contents)

    def test_new_version_keeps_history(self):
        freeze(self.next_version, b"third")
        self.assertEqual(self.next_version.read_bytes(), b"third")
        self.assertEqual(lost_versions(self.before), [])

    def test_reused_version_cannot_overwrite_history(self):
        with self.assertRaises(FileExistsError):
            freeze(self.oldest, b"replacement")
        self.assertEqual(lost_versions(self.before), [])

    def test_pruning_is_detected_even_when_file_count_is_unchanged(self):
        freeze(self.next_version, b"third")
        self.oldest.unlink()
        self.assertEqual(lost_versions(self.before), [self.oldest.name])

    def test_same_size_overwrite_is_detected(self):
        self.latest.write_bytes(b"edited")
        self.assertEqual(lost_versions(self.before), [self.latest.name])


if __name__ == "__main__":
    unittest.main()
