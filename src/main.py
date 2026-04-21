from textnode import TextNode, TextType
import os
import shutil
from copystatic import copy_files_recursive
from gencontent import generate_pages_recursive
import sys

dir_path_static = "./static"
dir_path_docs = "./docs"

def main():
    if len(sys.argv) > 1:
        basepath = sys.argv[1]
    else:
        basepath = "/"
    
    print("Deleting docs directory...")
    if os.path.exists(dir_path_docs):
        shutil.rmtree(dir_path_docs)
    
    print("Copying static files to docs directory...")
    copy_files_recursive(dir_path_static, dir_path_docs)
    print("Finished copying static files.")
    
    print("Generating content pages...")
    generate_pages_recursive("./content", "./template.html", dir_path_docs, basepath)
    print("Finished generating content pages.")


main()