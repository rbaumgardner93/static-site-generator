import unittest
from extract_title import extract_title


class TestExtractTitle(unittest.TestCase):
    def test_with_valid_heading(self):
        heading = "# heading"
        title = extract_title(heading)

        self.assertEqual(title, "heading")

    def test_raises_exception(self):
        heading = "heading"

        with self.assertRaises(Exception):
            extract_title(heading)


if __name__ == "__main__":
    unittest.main()
