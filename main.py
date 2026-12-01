"""Defend Your Weirdest Food Combo in One Line entry for make.fun.

Writes one line defending a strange food pairing to /output/entry.txt.
The line is stored in entry.txt next to this file and copied verbatim,
so two runs produce byte-identical output.
"""

from pathlib import Path

ENTRY = Path(__file__).resolve().parent / "entry.txt"
OUTPUT = Path("/output/entry.txt")


def validate(text: str) -> str:
    """Return the line if it fits the bounty gate, else raise.

    The gate is: UTF-8 text, 1 to 199 characters, not only whitespace,
    and a single line — the defense is one line, so a newline would
    break the format. The check runs on every invocation, so a bad
    entry.txt fails loudly instead of submitting a bad line. The
    defense must argue the pairing on flavor logic, not just name it,
    so the entry works through brine, crunch and salt in that order —
    each clause answers a different objection a skeptic would raise.
    """
    line = text.strip()
    if not line:
        raise ValueError("entry must not be blank")
    if len(line) > 199:
        raise ValueError(f"entry is {len(line)} chars, over the 199 limit")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    return line


def main() -> None:
    text = validate(ENTRY.read_text(encoding="utf-8"))
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
