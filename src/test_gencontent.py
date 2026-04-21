import unittest
from gencontent import extract_title

class TestExtractTitle(unittest.TestCase):
    def test_extract_title_valid(self):
        md = """
# Generic Title
"""
        title = extract_title(md)
        self.assertEqual(title, "Generic Title")

    def test_extract_title_invalid(self):
        md = """
This is not a valid markdown title
"""
        with self.assertRaises(ValueError):
            extract_title(md)
    
    def test_extract_title_empty(self):
        md = """
"""
        with self.assertRaises(ValueError):
            extract_title(md)

if __name__ == "__main__":
    unittest.main()