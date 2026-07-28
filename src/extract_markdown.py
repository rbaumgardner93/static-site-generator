import re
from textnode import TextNode, TextType


def split_nodes_delimiter(
    old_nodes: list[TextNode], delimiter: str, text_type: TextType
) -> list[TextNode]:
    new_nodes: list[TextNode] = []

    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue

        split_nodes = []
        values = old_node.text.split(delimiter)
        if len(values) % 2 == 0:
            raise Exception(
                "Invalid markdown start delimtiter must match closing delimiter"
            )

        for i in range(len(values)):
            if values[i] == "":
                continue
            if i % 2 == 0:
                split_nodes.append(TextNode(values[i], TextType.TEXT))
            else:
                split_nodes.append(TextNode(values[i], text_type))

        new_nodes.extend(split_nodes)

    return new_nodes


def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes: list[TextNode] = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue
        original_text = old_node.text
        matches = extract_markdown_images(old_node.text)
        if len(matches) == 0:
            new_nodes.append(old_node)
            continue

        split_nodes = []
        for match in matches:
            image_alt, image_src = match
            sections = original_text.split(f"![{image_alt}]({image_src})", 1)
            if sections[0]:
                split_nodes.append(TextNode(sections[0], TextType.TEXT))
            original_text = sections[1]
            split_nodes.append(TextNode(image_alt, TextType.IMAGE, image_src))
        if original_text:
            split_nodes.append(TextNode(original_text, TextType.TEXT))
        new_nodes.extend(split_nodes)

    return new_nodes


def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes: list[TextNode] = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue
        original_text = old_node.text
        matches = extract_markdown_links(old_node.text)
        if len(matches) == 0:
            new_nodes.append(old_node)
            continue

        split_nodes = []
        for match in matches:
            link_text, link_src = match
            sections = original_text.split(f"[{link_text}]({link_src})", 1)
            if sections[0]:
                split_nodes.append(TextNode(sections[0], TextType.TEXT))
            original_text = sections[1]
            split_nodes.append(TextNode(link_text, TextType.LINK, link_src))
        if original_text:
            split_nodes.append(TextNode(original_text, TextType.TEXT))
        new_nodes.extend(split_nodes)

    return new_nodes


def extract_markdown_images(text: str):
    pattern = r"!\[([^\[\]]*)\]\(([^\(\)]*)\)"
    matches = re.findall(pattern, text)

    return matches


def extract_markdown_links(text: str) -> list[tuple[str, str]]:
    pattern = r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)"
    matches = re.findall(pattern, text)
    return matches


def text_to_textnodes(text: str) -> list[TextNode]:
    nodes = split_nodes_delimiter([TextNode(text, TextType.TEXT)], "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)

    return nodes


def markdown_to_blocks(markdown: str) -> list[str]:
    blocks = markdown.split("\n\n")
    formatted_blocks: list[str] = []
    for block in blocks:
        stripped_block = block.strip()
        if stripped_block:
            print(repr(stripped_block))
            formatted_blocks.append(stripped_block)
    print(formatted_blocks)
    return formatted_blocks
