import unittest
from blocknode import BlockType, block_to_block_type


class TestBlockNode(unittest.TestCase):
    def test_block_to_block_type_heading_one(self):
        markdown = "# heading"
        block = block_to_block_type(markdown)
        self.assertEqual(block, BlockType.HEADING)

    def test_block_to_block_type_heading_two(self):
        markdown = "## heading"
        block = block_to_block_type(markdown)
        self.assertEqual(block, BlockType.HEADING)

    def test_block_to_block_type_code(self):
        markdown = "```\n def add(a,b):\n return a + b\n```"

        block = block_to_block_type(markdown)
        self.assertEqual(block, BlockType.CODE)

    def test_block_to_block_type_quote(self):
        markdown = "> this is a quote"

        block = block_to_block_type(markdown)
        self.assertEqual(block, BlockType.QUOTE)

    def test_block_to_block_type_unordered_list(self):
        markdown = "- this is the first line\n- this is the second line"

        block = block_to_block_type(markdown)
        self.assertEqual(block, BlockType.UNORDERED_LIST)

    def test_block_to_block_type_ordered_list(self):
        markdown = "1. this is the first line\n2. this is the second line"

        block = block_to_block_type(markdown)
        self.assertEqual(block, BlockType.ORDERED_LIST)

    def test_block_to_block_type_paragraph(self):
        markdown = "this is a blank paragaph"

        block = block_to_block_type(markdown)
        self.assertEqual(block, BlockType.PARAGRAPH)


if __name__ == "__main__":
    unittest.main()
