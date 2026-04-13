import unittest

from node_conversion import text_node_to_html_node
from textnode import TextNode, TextType
from htmlnode import HTMLNode, LeafNode, ParentNode

class TestNodeConversion(unittest.TestCase):
    def test_text_node_to_html_node(self):
        text_node = TextNode("Hello, World!", TextType.TEXT)
        html_node = text_node_to_html_node(text_node)
        self.assertEqual(html_node.to_html(), "Hello, World!")

    def test_text_node_to_html_node_bold(self):
        text_node = TextNode("Bold Text", TextType.BOLD)
        html_node = text_node_to_html_node(text_node)
        self.assertEqual(html_node.to_html(), "<b>Bold Text</b>")

    def test_text_node_to_html_node_italic(self):
        text_node = TextNode("Italic Text", TextType.ITALIC)
        html_node = text_node_to_html_node(text_node)
        self.assertEqual(html_node.to_html(), "<i>Italic Text</i>")

    def test_text_node_to_html_node_code(self):
        text_node = TextNode("Code Snippet", TextType.CODE)
        html_node = text_node_to_html_node(text_node)
        self.assertEqual(html_node.to_html(), "<code>Code Snippet</code>")

    def test_text_node_to_html_node_link(self):
        text_node = TextNode("Google", TextType.LINK, url="https://www.google.com")
        html_node = text_node_to_html_node(text_node)
        self.assertEqual(html_node.to_html(), '<a href="https://www.google.com">Google</a>')

    def test_text_node_to_html_node_image(self):
        text_node = TextNode("Alt Text", TextType.IMAGE, url="https://www.example.com/image.jpg")
        html_node = text_node_to_html_node(text_node)
        self.assertEqual(html_node.to_html(), '<img src="https://www.example.com/image.jpg" alt="Alt Text">')