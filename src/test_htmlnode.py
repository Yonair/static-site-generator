import unittest

from htmlnode import HTMLNode, LeafNode, ParentNode


class TestHTMLNode(unittest.TestCase):
    def test_props_to_html_empty(self):
        node = HTMLNode()
        self.assertEqual(node.props_to_html(), "")

    def test_props_to_html_single(self):
        node = HTMLNode(props={"class": "my-class"})
        self.assertEqual(node.props_to_html(), ' class="my-class"')

    def test_props_to_html_multiple(self):
        node = HTMLNode(props={"class": "my-class", "id": "my-id"})
        self.assertEqual(node.props_to_html(), ' class="my-class" id="my-id"')

    def test_repr(self):
        node = HTMLNode("div", None, None, {"class": "my-class"})
        self.assertEqual(repr(node), "HTMLNode(div, None, children: None, {'class': 'my-class'})")    

class TestLeafNode(unittest.TestCase):
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")
    
    def test_leaf_to_html_no_tag(self):
        node = LeafNode(None, "Just text")
        self.assertEqual(node.to_html(), "Just text")

    def test_leaf_to_html_no_value(self):
        node = LeafNode("p", None)
        with self.assertRaises(ValueError):
            node.to_html()
    
    def test_leaf__repr__(self):
        node = LeafNode("p", "Hello", {"class": "my-class"})
        self.assertEqual(repr(node), "LeafNode(p, Hello, {'class': 'my-class'})")

class TestParentNode(unittest.TestCase):
    def test_parent_to_html_div(self):
        child1 = LeafNode("p", "Hello")
        child2 = LeafNode("p", "World")
        parent = ParentNode("div", [child1, child2])
        self.assertEqual(parent.to_html(), "<div><p>Hello</p><p>World</p></div>")
    
    def test_parent_to_html_no_tag(self):
        child = LeafNode("p", "Hello")
        parent = ParentNode(None, [child])
        with self.assertRaises(ValueError):
            parent.to_html()
    
    def test_parent_to_html_with_props(self):
        child = LeafNode("p", "Hello")
        parent = ParentNode("div", [child], {"class": "my-class"})
        self.assertEqual(parent.to_html(), '<div class="my-class"><p>Hello</p></div>')
    
    def test_parent_to_html_mixed_children(self):
        child1 = LeafNode("p", "Hello")
        child2 = ParentNode("span", [LeafNode(None, "world")])
        parent = ParentNode("div", [child1, child2])
        self.assertEqual(parent.to_html(), "<div><p>Hello</p><span>world</span></div>")
    
    def test_parent_to_html_no_children(self):
        parent = ParentNode("div", None)
        with self.assertRaises(ValueError):
            parent.to_html()
    
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

if __name__ == "__main__":
    unittest.main()