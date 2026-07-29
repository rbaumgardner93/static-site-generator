import os
import shutil
import sys

from generate_page import generate_pages_recursive

dir_path_static = "./static"
dir_path_docs = "./docs"


def copy_recursvive(src_dir_path, dest_dir_path):
    if not os.path.exists(dest_dir_path):
        os.mkdir(dest_dir_path)

    for item in os.listdir(src_dir_path):
        src_path = os.path.join(src_dir_path, item)
        dest_path = os.path.join(dest_dir_path, item)

        print(f" * {src_path} -> {dest_path}")
        if os.path.isfile(src_path):
            shutil.copy(src_path, dest_path)
        else:
            copy_recursvive(src_path, dest_path)


def main():
    basepath = sys.argv[0] if len(sys.argv) > 0 else "/"
    print("Deleting docs directory...")
    if os.path.exists(dir_path_docs):
        shutil.rmtree(dir_path_docs)

    print("Copying static files to docs directory...")
    copy_recursvive(dir_path_static, dir_path_docs)

    generate_pages_recursive(basepath, "content", "template.html", dir_path_docs)


main()
