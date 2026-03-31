from pathlib import Path


def is_thumb_candidate(path: Path, pattern: str) -> bool:
    lower_name = path.name.lower()
    return path.is_file() and (lower_name.startswith(pattern.lower()) or ".thumb" in lower_name)


def build_output_name(path: Path) -> str:
    cleaned_name = path.stem.replace(" ", "_").replace("(", "").replace(")", "")
    return f"{cleaned_name}.jpg"

