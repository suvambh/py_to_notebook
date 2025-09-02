from pathlib import Path

def split_script(py_path: str):
    """Split script into blocks at '# llm split here' markers."""
    text = Path(py_path).read_text(encoding="utf-8")
    blocks = []
    current = []
    for line in text.splitlines(keepends=True):
        if line.strip().startswith("# llm split here"):
            if current:
                blocks.append("".join(current).strip())
                current = []
        else:
            current.append(line)
    if current:
        blocks.append("".join(current).strip())
    return blocks, text
