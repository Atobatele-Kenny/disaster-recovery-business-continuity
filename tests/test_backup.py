import tempfile
import unittest
from pathlib import Path
from recovery.backup_lab import exercise, restore, digest

class BackupTests(unittest.TestCase):
    def test_restore(self):
        self.assertEqual(exercise()["restored_transactions"], 2)
    def test_tamper(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "backup"
            p.write_bytes(b"original")
            expected = digest(p)
            p.write_bytes(b"changed")
            with self.assertRaises(ValueError):
                restore(p, Path(d) / "target", expected)
    def test_no_overwrite(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "backup"
            p.write_bytes(b"original")
            with self.assertRaises(ValueError):
                restore(p, p, digest(p))
