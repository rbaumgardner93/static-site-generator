from enum import Enum
import re


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


header_pattern = r"^#{1,6} "
code_block_pattern = r"^```(\w*)\n([\s\S]*?)^```"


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
