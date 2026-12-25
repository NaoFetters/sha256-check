import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import sha256_check


class Sha256CheckTests(unittest.TestCase):
    def test_known_digest(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "hello.txt"
            path.write_bytes(b"hello world")
            self.assertEqual(
                sha256_check.sha256_file(path),
                "b94d27b9934d3e08a52e52d7da7dabfac484efe37a5380ee9088f7ace2efcde9",
            )

    def test_write_and_verify_round_trip(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            data = tmp_path / "data.bin"
            data.write_bytes(b"some bytes")
            checksums = tmp_path / "checksums.txt"

            sha256_check.hash_files([str(data)], output=str(checksums))
            self.assertEqual(sha256_check.verify_checksums(checksums), 0)

            data.write_bytes(b"tampered")
            self.assertEqual(sha256_check.verify_checksums(checksums), 1)

    def test_verify_reports_missing_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            checksums = tmp_path / "checksums.txt"
            checksums.write_text(
                f"{'0' * 64}  does-not-exist.bin\n", encoding="utf-8"
            )
            self.assertEqual(sha256_check.verify_checksums(checksums), 1)


if __name__ == "__main__":
    unittest.main()
