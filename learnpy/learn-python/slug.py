def slugify(text: str) -> str:
    if not text and not text.strip():
        raise ValueError("Project name cannot be blank.")
    return text.lower().strip().replace(" ", "-")
