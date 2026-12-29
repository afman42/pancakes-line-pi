import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from main import LINE, write_entry


class RecipeTests(unittest.TestCase):
    def test_single_line(self):
        self.assertTrue(1 <= len(LINE) <= 200)
        self.assertNotIn("\n", LINE)
        self.assertNotIn("\r", LINE)
        self.assertEqual(LINE.splitlines(), [LINE])

    def test_repeat_writes(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "output" / "entry.txt"
            write_entry(path)
            first = path.read_bytes()
            self.assertEqual(first, (LINE + "\n").encode("utf-8"))
            write_entry(path)
            self.assertEqual(path.read_bytes(), first)


if __name__ == "__main__":
    unittest.main()
