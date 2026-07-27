import unittest

from splitnode import split_nodes_delimiter
from textnode import TextNode, TextType


class TestSplitNode(unittest.TestCase):
    def test_code_block(self):
        node = TextNode("This is text with a `code block` word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)

        self.assertEqual(
            new_nodes,
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" word", TextType.TEXT),
            ],
        )

    def test_bold_multiple(self):
        node = TextNode("**important:** this has two **bold** sections", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)

        self.assertEqual(
            new_nodes,
            [
                TextNode("important:", TextType.BOLD),
                TextNode(" this has two ", TextType.TEXT),
                TextNode("bold", TextType.BOLD),
                TextNode(" sections", TextType.TEXT),
            ],
        )

    def test_no_delimiter(self):
        node = TextNode("**important:** this has two **bold** sections", TextType.TEXT)

        with self.assertRaises(ValueError):
            split_nodes_delimiter([node], "", TextType.BOLD)

    def test_no_valid_delimiter(self):
        node = TextNode("**important:** this has two **bold** sections", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "_", TextType.ITALIC)

        self.assertEqual(
            new_nodes,
            [TextNode("**important:** this has two **bold** sections", TextType.TEXT)],
        )

    def test_unmatch_delimiter(self):
        node = TextNode("This is text with a **code block word", TextType.TEXT)

        with self.assertRaises(Exception):
            split_nodes_delimiter([node], "**", TextType.BOLD)

    def test_invalid_type(self):
        node = TextNode("This is text with a code block word", TextType.ITALIC)
        new_nodes = split_nodes_delimiter([node], "_", TextType.ITALIC)

        self.assertEqual(
            new_nodes,
            [TextNode("This is text with a code block word", TextType.ITALIC)],
        )


if __name__ == "__main__":
    unittest.main()
