"""Your Fridge's Funniest One-Line Complaint About You.

Writes exactly one line (1-280 characters) to /output/entry.txt.
Push line chosen from 48 fresh variants by tournament vs the bombed
blind1 line and generic controls: the fridge keeps the owner's cake
secret and the salad bought for witnesses.
"""
import os

ENTRY = (
    "I'm not cold, I'm just tired of keeping your secrets: the third "
    "slice of cake and the salad you bought for witnesses."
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
