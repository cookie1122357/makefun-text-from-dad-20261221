"""Text From Dad entry (v2 final: Luna-polished plunger/Ford angle, 109 chars).

Writes a single dad-text line to entry.txt in the output directory,
after checking it fits the contest's 160-character gate.
"""

import os

LINE = (
    "Buy a plunger before brunch, kid. Your toilet's bubbling like my "
    "old Ford, and I don't jump-start either one."
)

MAX_CHARS = 160


def validate(line):
    if not line or line != line.strip():
        raise ValueError("line must be non-empty with no surrounding space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars; gate is {MAX_CHARS}")


def main():
    validate(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
