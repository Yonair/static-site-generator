from enum import Enum
from htmlnode import ParentNode, LeafNode
from inline_markdown import text_to_textnodes
from node_conversion import text_node_to_html_node

class BlockType(Enum):
    PARAGRAPH = "PARAGRAPH"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"

def block_to_block_type(block):
    for i in range(6, 0, -1):
        if block.startswith("#" * i + " "):
            return BlockType.HEADING
    if block.startswith("```\n") and block.endswith("```"):
        return BlockType.CODE
    lines = block.split("\n")
    for line in lines:
        if not line.startswith(">"):
            break
    else:
        return BlockType.QUOTE
    for line in lines:
        if not line.startswith("- "):
            break
    else:
        return BlockType.UNORDERED_LIST
    for i, line in enumerate(lines):
        expected = i + 1
        if not line.startswith(f"{expected}. "):
            break
    else:
        return BlockType.ORDERED_LIST
    
    return BlockType.PARAGRAPH

def markdown_to_blocks(markdown):
    blocks = []
    lines = markdown.split('\n\n')

    for line in lines:
        filtered_line = line.strip()
        if len(filtered_line) == 0:
            continue
        blocks.append(filtered_line)
    return blocks

def text_to_children(text):
    text_nodes = text_to_textnodes(text)
    return [text_node_to_html_node(tn) for tn in text_nodes]

def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    block_nodes = []
    for block in blocks:
        block_type = block_to_block_type(block)
        match block_type:
            case BlockType.PARAGRAPH:
                text = block.replace("\n", " ")
                block_nodes.append(ParentNode("p", text_to_children(text)))
            case BlockType.HEADING:
                i = 0
                while block[i] == "#":
                    i += 1
                text = block[i + 1:]
                block_nodes.append(ParentNode(f"h{i}", text_to_children(text)))
            case BlockType.CODE:
                text = block[4:-3]
                code_node = LeafNode("code", text)
                block_nodes.append(ParentNode("pre", [code_node]))  
            case BlockType.QUOTE:
                lines = block.split("\n")
                new_lines = []
                for line in lines:
                    if not line.startswith(">"):
                        raise ValueError("Invalid quote block")
                    new_lines.append(line[1:].strip())
                quote_text = " ".join(new_lines)
                block_nodes.append(ParentNode("blockquote", text_to_children(quote_text)))
            case BlockType.UNORDERED_LIST:
                lines = block.split("\n")
                list_items = []
                for line in lines:
                    item_text = line[2:]
                    list_items.append(ParentNode("li", text_to_children(item_text)))
                block_nodes.append(ParentNode("ul", list_items))
            case BlockType.ORDERED_LIST:
                lines = block.split("\n")
                list_items = []
                for line in lines:
                    i = line.find(". ")
                    item_text = line[i + 2:]
                    list_items.append(ParentNode("li", text_to_children(item_text)))
                block_nodes.append(ParentNode("ol", list_items))
            case _:
                 raise ValueError(f"Unknown block type: {block_type}")
    return ParentNode("div", block_nodes)