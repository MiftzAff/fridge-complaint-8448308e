"""Your Fridge's Funniest One-Line Complaint About You.

Writes exactly one line (1-280 characters) to /output/entry.txt.
Chosen from 35 variants by pairwise judging against the published
criteria, in order: funny, human, original.
"""
import os

ENTRY = (
    "You open me at 2 a.m. like I'll have new options, stare at the "
    "same cheese for a full minute, then close me as if I've failed "
    "an audition. I am a fridge, not a streaming service refreshing "
    "its catalogue."
)


MAX_CHARS = 280


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY.strip()
    out = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
    except OSError:
        out = "output"
        os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
