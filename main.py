#!/usr/bin/env python3
"""One Sentence That Makes a Stranger Smile.

Writes a single warm, witty sentence to /output/entry.txt.
Stdlib only — no third-party dependencies, so it runs in the grader
sandbox exactly as it runs here.
"""

import os

SENTENCE = (
    "I don't know you, but you look like the kind of person who returns "
    "the shopping cart, and the world is quietly better because of people "
    "like you."
)


def main() -> None:
    # The gate requires 1 to 280 characters of UTF-8 text, not only
    # whitespace; fail loudly here rather than submitting a bad file.
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 280, f"sentence is {len(text)} chars"
    assert text.count(".") == 1, "entry must be a single sentence"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
