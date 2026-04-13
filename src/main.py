from textnode import TextNode, TextType

def main():
    dummy_text = TextNode("Testing", TextType.LINK, "https://www.boot.dev")
    print(dummy_text)

main()