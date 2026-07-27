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
