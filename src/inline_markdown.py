from textnode import TextNode, TextType
import re

def text_to_textnodes(text):
    nodes = [TextNode(text, TextType.TEXT)]
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    return nodes

def split_nodes_delimiter(old_nodes, delimiter, text_type):
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        if node.text_type == TextType.TEXT:
            text = node.text
            split_text = text.split(delimiter)
            if len(split_text) % 2 == 0:
                raise Exception("invalid markdown, formatted section not closed")
            for i in range(len(split_text)):
                if split_text[i] == "":
                    continue
                if i % 2 == 0:
                    new_nodes.append(TextNode(split_text[i], TextType.TEXT))
                if i % 2 != 0:
                    new_nodes.append(TextNode(split_text[i], text_type))
    return new_nodes
    
def split_nodes_image(old_nodes):
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        if node.text_type == TextType.TEXT:
            text = node.text
            images = extract_markdown_images(text)
            if len(images) == 0:
                new_nodes.append(node)
                continue
            split_text = re.split(r"!\[[^\[\]]*\]\([^\(\)]*\)", text)
            if len(split_text) != len(images) + 1:
                raise Exception("Error splitting text for images: " + text)
            for i in range(len(split_text)):
                if split_text[i] != "":
                    new_nodes.append(TextNode(split_text[i], TextType.TEXT))
                if i < len(images):
                    alt_text, url = images[i]
                    new_nodes.append(TextNode(alt_text, TextType.IMAGE, url))
    return new_nodes

def split_nodes_link(old_nodes):
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        if node.text_type == TextType.TEXT:
            text = node.text
            links = extract_markdown_links(text)
            if len(links) == 0:
                new_nodes.append(node)
                continue
            split_text = re.split(r"(?<!!)\[[^\[\]]*\]\([^\(\)]*\)", text)
            if len(split_text) != len(links) + 1:
                raise Exception("Error splitting text for links: " + text)
            for i in range(len(split_text)):
                if split_text[i] != "":
                    new_nodes.append(TextNode(split_text[i], TextType.TEXT))
                if i < len(links):
                    link_text, url = links[i]
                    new_nodes.append(TextNode(link_text, TextType.LINK, url))
    return new_nodes

def extract_markdown_images(text):
    pattern = r"!\[([^\[\]]*)\]\(([^\(\)]*)\)"
    return re.findall(pattern, text)

def extract_markdown_links(text):
    pattern = r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)"
    return re.findall(pattern, text)
