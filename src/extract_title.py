def extract_title(markdown: str) -> str:
    if markdown.startswith("# "):
        return markdown.lstrip("# ")

    raise Exception("Must have at least one header tag")
