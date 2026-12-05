"""What Your Rice Cooker Has Been Waiting to Say.

Writes the single line the rice cooker would finally deliver after years
on the counter, to /output/entry.txt (UTF-8, 1-140 chars, per RULES.txt).
"""

import os

ENTRY = (
    "Every night you lift my lid, sigh at the rice, and eat it anyway. "
    "I've stopped taking it personally."
)

OUTPUT_PATH = "/output/entry.txt"


def verify_written() -> None:
    """Read the output back and assert it is byte-exact and within the gate."""
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    assert text == ENTRY, "output differs from the entry text"
    assert 1 <= len(text) <= 140, f"gate: {len(text)} chars, must be 1-140"
    assert text.strip(), "gate: entry must not be only whitespace"
    print(f"Verified: {len(text)} chars, byte-exact, within 1-140 gate")


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {OUTPUT_PATH}")
    verify_written()


if __name__ == "__main__":
    main()
