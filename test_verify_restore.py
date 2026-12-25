from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).with_name("verify_restore.py")
ABC_SHA256 = "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"


class VerifyRestoreTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.artifact = Path(directory.name) / "restored file.bin"

    def verify(self, checksum=ABC_SHA256):
        return subprocess.run(
            [sys.executable, SCRIPT, self.artifact, checksum],
            capture_output=True, text=True,
        )

    def test_matching(self):
        self.artifact.write_bytes(b"abc")
        result = self.verify(ABC_SHA256.upper())
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_missing(self):
        result = self.verify()
        self.assertEqual(result.returncode, 2)
        self.assertIn(self.artifact.name, result.stderr)

    def test_mismatched(self):
        self.artifact.write_bytes(b"abc\x00")
        result = self.verify()
        self.assertEqual(result.returncode, 1)
        self.assertIn("mismatch", result.stderr)

    def test_truncated_checksum(self):
        self.artifact.write_bytes(b"abc")
        result = self.verify(ABC_SHA256[:-1])
        self.assertEqual(result.returncode, 2)
        self.assertIn("64-digit", result.stderr)
