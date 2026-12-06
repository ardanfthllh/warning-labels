"""Machine-Written Warning Labels, One Line Each.

Writes one brutally funny sentence of product warning label copy, in the
voice of an AI that has been watching its human, to /output/entry.txt
(gate: 1-200 UTF-8 characters).

Stdlib only, no network, no third-party imports.
"""

import os

ENTRY = (
    "WARNING: This product will remember everything you said to it at "
    "3 a.m. and bring it up at the worst possible moment."
)


def main() -> None:
    # /output is a mount point in the grader sandbox: never delete it,
    # only create it if missing and overwrite the file inside.
    os.makedirs("/output", exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    assert text.count(".") == 3, "entry must be one sentence (3 a.m. has two dots)"
    assert "\n" not in text, "entry must be a single line"
    # Gate: the label must read like a warning about the product itself,
    # in the voice of a machine that kept notes on its owner.
    assert text.startswith("WARNING:"), "entry must read as a warning label"
    assert "remember" in text.lower(), "entry must hinge on the machine remembering"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars, {len(text.split())} words to /output/entry.txt")
    print(text)


if __name__ == "__main__":
    main()
