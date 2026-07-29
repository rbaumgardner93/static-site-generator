import os
from blocknode import markdown_to_html_node
from extract_title import extract_title


def generate_page(from_path, template_path, dest_path):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    markdown_content = ""
    with open(from_path, "r", encoding="utf-8") as file:
        markdown_content += file.read()

    template_content = ""
    with open(template_path, "r", encoding="utf-8") as file:
        template_content += file.read()

    html_string = markdown_to_html_node(markdown_content).to_html()
    title = extract_title(markdown_content)

    template_with_content = template_content.replace("{{ Title }}", title).replace("{{ Content }}", html_string)

    dest_dir = os.path.dirname(dest_path)
    if dest_dir:
        if not os.path.exists(dest_dir):
            os.makedirs(dest_path, exist_ok=True)

    with open(dest_path, "w") as file:
        file.write(template_with_content)
