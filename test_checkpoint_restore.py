"""Offline recovery drill for a Markdown checkpoint archived with gzip."""

import gzip
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
import zlib


def restore(archive, working_copy):
    if archive.stat().st_size == 0:
        raise ValueError("Corrupt checkpoint; stop before Phase 1")
    with TemporaryDirectory(dir=working_copy.parent) as staging:
        candidate = Path(staging) / "checkpoint.md"
        try:
            with gzip.open(archive, "rb") as source:
                data = source.read()
            data.decode("utf-8")
        except (gzip.BadGzipFile, EOFError, zlib.error, UnicodeDecodeError) as error:
            raise ValueError("Corrupt checkpoint; stop before Phase 1") from error
        candidate.write_bytes(data)
        candidate.replace(working_copy)


class CheckpointRestoreDrill(unittest.TestCase):
    def setUp(self):
        workspace = TemporaryDirectory()
        self.addCleanup(workspace.cleanup)
        self.root = Path(workspace.name)
        self.archive = self.root / "snapshot.md.gz"
        self.working = self.root / "working.md"
        self.original = b"# Previous runbook\n"
        self.working.write_bytes(self.original)
        self.snapshot = b"# Demo runbook\n\n## Phase 1\nRestore sample rows.\n"

    def test_corruption_preserves_files_and_cleans_staging(self):
        packed = gzip.compress(self.snapshot)
        for fault, damaged in {
            "empty archive file": b"",
            "bad header": b"not gzip",
            "missing trailer": packed[:-8],
            "invalid UTF-8": gzip.compress(self.snapshot + b"\xff"),
        }.items():
            with self.subTest(fault=fault):
                self.archive.write_bytes(damaged)
                with self.assertRaisesRegex(ValueError, "stop before Phase 1"):
                    restore(self.archive, self.working)
                self.assertEqual(self.working.read_bytes(), self.original)
                self.assertEqual(self.archive.read_bytes(), damaged)
                self.assertCountEqual(self.root.iterdir(), [self.archive, self.working])

    def test_known_good_archive_replaces_working_copy(self):
        self.archive.write_bytes(gzip.compress(self.snapshot))
        restore(self.archive, self.working)
        self.assertEqual(self.working.read_bytes(), self.snapshot)
