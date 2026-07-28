from enum import Enum
import re

from extract_markdown import markdown_to_blocks, text_to_textnodes
from htmlnode import HTMLNode
from leafnode import LeafNode
from parentnode import ParentNode
from textnode import TextNode, TextType, text_node_to_html_node


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


def text_to_children(text: str) -> list[LeafNode]:
    textnodes = text_to_textnodes(text)
    children: list[LeafNode] = []
    for text_node in textnodes:
        children.append(text_node_to_html_node(text_node))

    return children


def paragraph_to_html_node(text: str) -> HTMLNode:
    children = text_to_children(text.replace("\n", " "))
    return ParentNode("p", children)


def heading_to_html_node(text: str) -> HTMLNode:
    stripped_text = text.lstrip("#")
    count = len(text) - len(stripped_text)
    tag = f"h{count}"
    children = text_to_children(stripped_text.strip())

    return ParentNode(tag, children)


def code_to_html_node(text: str) -> HTMLNode:
    stripped_text = text[4:-3]
    lines = stripped_text.split("\n")
    new_lines = []
    for line in lines:
        new_lines.append(line.strip())
    cleaned_line = "\n".join(new_lines)
    code_node = text_node_to_html_node(TextNode(cleaned_line, TextType.CODE))
    return ParentNode("pre", [code_node])


def quote_to_html_node(text: str) -> HTMLNode:
    lines = text.split("\n")
    new_lines = []
    for line in lines:
        if line.startswith(">"):
            new_lines.append(line[2:])
    cleaned_line = " ".join(new_lines)
    children = text_to_children(cleaned_line)

    return ParentNode("blockquote", children)


def unordered_list_to_html_node(text: str) -> HTMLNode:
    lines = text.split("\n")
    new_lines = []
    for line in lines:
        if line.startswith("- "):
            new_lines.append(line[2:])
    item_list = []
    for line in new_lines:
        item_list.append(ParentNode("li", text_to_children(line)))

    return ParentNode("ul", item_list)


def ordered_list_to_html_node(text: str) -> HTMLNode:
    lines = text.split("\n")
    new_lines = []
    for line in lines:
        if re.match(r"^\d+\.", line):
            dot_index = line.index(".")
            new_lines.append(line[dot_index + 2 :])

    item_list = []
    for line in new_lines:
        item_list.append(ParentNode("li", text_to_children(line)))

    return ParentNode("ol", item_list)


BLOCK_TYPE_TO_FUNCTION = {
    BlockType.PARAGRAPH: paragraph_to_html_node,
    BlockType.HEADING: heading_to_html_node,
    BlockType.CODE: code_to_html_node,
    BlockType.QUOTE: quote_to_html_node,
    BlockType.UNORDERED_LIST: unordered_list_to_html_node,
    BlockType.ORDERED_LIST: ordered_list_to_html_node,
}


header_pattern = r"^#{1,6} "


def block_to_block_type(markdown: str) -> BlockType:
    if re.match(header_pattern, markdown):
        return BlockType.HEADING
    elif markdown.startswith("```\n") and markdown.endswith("```"):
        return BlockType.CODE
    elif markdown.startswith(">"):
        return BlockType.QUOTE
    elif markdown.startswith("- "):
        return BlockType.UNORDERED_LIST
    elif re.match(r"^\d\.", markdown):
        return BlockType.ORDERED_LIST
    else:
        return BlockType.PARAGRAPH


def markdown_to_html_node(markdown: str) -> HTMLNode:
    blocks = markdown_to_blocks(markdown)

    children: list[HTMLNode] = []
    for block in blocks:
        block_type = block_to_block_type(block)
        html_blocks = BLOCK_TYPE_TO_FUNCTION[block_type](block)
        children.append(html_blocks)

    return ParentNode("div", children)
