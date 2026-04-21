import unittest
from markdown_blocks import markdown_to_blocks, block_to_block_type, BlockType, markdown_to_html_node
from inline_markdown import text_to_textnodes, TextNode, TextType
from node_conversion import text_node_to_html_node

class TestMarkdownToBlocks(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )
    def test_markdown_to_blocks_newlines(self):
        md = """
This is **bolded** paragraph




This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )
    def test_block_to_block_type(self):
        self.assertEqual(block_to_block_type("This is a paragraph"), BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type("# This is a heading"), BlockType.HEADING)
        self.assertEqual(block_to_block_type("####### This is a heading"), BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type("```\nThis is code\n```"), BlockType.CODE)
        self.assertEqual(block_to_block_type("```This is code```"), BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type("> This is a quote"), BlockType.QUOTE)
        self.assertEqual(block_to_block_type("> This is a quote\n> With multiple lines"), BlockType.QUOTE)
        self.assertEqual(block_to_block_type("> This is a quote\nNot a quote"), BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type("- This is an unordered list item\n- Another item"), BlockType.UNORDERED_LIST)
        self.assertEqual(block_to_block_type("- This is an unordered list item\n- Another item\n Another item"), BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type("1. This is an ordered list item\n2. Another item"), BlockType.ORDERED_LIST)
        self.assertEqual(block_to_block_type("1. This is an ordered list item\n3. Another item"), BlockType.PARAGRAPH)

    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

    def test_quote(self):
        md = """
> This is a quote
> with multiple lines
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><blockquote>This is a quote with multiple lines</blockquote></div>",
        )
    def test_unordered_list(self):
        md = """
- This is an unordered list item
- Another item
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ul><li>This is an unordered list item</li><li>Another item</li></ul></div>",
        )
    def test_ordered_list(self):
        md = """
1. This is an ordered list item
2. Another item
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ol><li>This is an ordered list item</li><li>Another item</li></ol></div>",
        )


if __name__ == "__main__":
    unittest.main()