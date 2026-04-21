from textnode import TextNode, TextType
import os
import shutil
from copystatic import copy_files_recursive
from gencontent import generate_pages_recursive

dir_path_static = "./static"
dir_path_public = "./public"

def main():
    print("Deleting public directory...")
    if os.path.exists(dir_path_public):
        shutil.rmtree(dir_path_public)
    
    print("Copying static files to public directory...")
    copy_files_recursive(dir_path_static, dir_path_public)
    print("Finished copying static files.")
    
    print("Generating content pages...")
    generate_pages_recursive("./content", "./template.html", "./public")
    print("Finished generating content pages.")


main()