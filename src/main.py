import os
import shutil

from generate_page import generate_pages_recursive

dir_path_static = "./static"
dir_path_public = "./public"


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
    print("Deleting public directory...")
    if os.path.exists(dir_path_public):
        shutil.rmtree(dir_path_public)

    print("Copying static files to public directory...")
    copy_recursvive(dir_path_static, dir_path_public)

    generate_pages_recursive("content", "template.html", "public")


main()
