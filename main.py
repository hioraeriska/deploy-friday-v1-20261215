import os

lead_sentence = "The Friday deploy was 'docs only.'"
pivot_sentence = "The docs now run production."
punchline_pair = "Nobody knows how. The README has root access."


def assemble_entry() -> str:
    ordered_parts = (lead_sentence, pivot_sentence, punchline_pair)
    return " ".join(ordered_parts)


def emit_entry() -> None:
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    target_path = os.path.join(destination, "entry.txt")
    with open(target_path, "w", encoding="utf-8") as handle:
        handle.write(assemble_entry())


if __name__ == "__main__":
    emit_entry()
