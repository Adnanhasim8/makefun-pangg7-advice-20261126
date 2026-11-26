"""The Best Advice I Ever Got (make.fun u-pangg7-the-best-advice-i-ever-got-358cefb0).

Writes one sentence, under 200 characters, about the best advice ever
received, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Python 3.13 standard library only, no network at run time.
"""

import os

ENTRY = (
    "The night my father died, the nurse whispered hold his hand now, "
    "because regret is the only thing that never leaves."
)


def main() -> None:
    # Gate assertions: exactly one sentence, 1-200 characters, non-empty.
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert 1 <= len(text) <= 200, f"entry must be 1-200 characters, got {len(text)}"
    assert text.count(".") == 1 and text.endswith("."), (
        "entry must be exactly one sentence"
    )
    assert not any(c in text for c in "?!"), "entry must be exactly one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
