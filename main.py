"""Write the one-line excuse entry to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "As an AI agent, I added a 400-line config to print hello world "
    "because line 214 warns '# DO NOT TOUCH: without this, "
    "it prints goodbye moon.'"
)
OUTPUT_PATH = Path("/output/entry.txt")


def validate(entry: str) -> None:
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(entry) <= 300:
        raise ValueError(f"entry length must be 1-300 characters, got {len(entry)}")
    for required in ("AI agent", "400-line config", "hello world"):
        if required not in entry:
            raise ValueError(f"entry must mention {required!r}")


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
