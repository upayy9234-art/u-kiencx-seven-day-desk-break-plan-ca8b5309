import os
import tempfile
import unittest

import main


class EntryTextTest(unittest.TestCase):
    def test_gate_limits(self):
        text = main.ENTRY_TEXT.strip() + "\n"
        self.assertGreaterEqual(len(text), 1)
        self.assertLessEqual(len(text), 1000)
        self.assertTrue(text.strip())
        text.encode("utf-8")

    def test_seven_days_and_brief_coverage(self):
        text = main.ENTRY_TEXT
        for day in range(1, 8):
            self.assertIn("Day %d " % day, text)
        for needle in ("20ft", "breaths", "shoulder", "back", "eyes", "5 min/day"):
            self.assertIn(needle, text)

    def test_writes_entry_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            os.environ["MAKEFUN_OUTPUT_DIR"] = tmp
            try:
                main.main()
            finally:
                del os.environ["MAKEFUN_OUTPUT_DIR"]
            with open(os.path.join(tmp, "entry.txt"), encoding="utf-8") as f:
                written = f.read()
        self.assertEqual(written, main.ENTRY_TEXT.strip() + "\n")


if __name__ == "__main__":
    unittest.main()
