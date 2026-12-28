"""Cheese and Consequences — a fridge's one-line complaint about you.

The complaint is the 2 a.m. ritual every fridge knows: the door opens,
the light comes on, and its owner just stands there staring, as if the
answer to something were shelved between the eggs and the leftovers.
Beat one is that stare, mistaken for a question. Beat two is the
fridge's whole inventory of a reply — cheese, and consequences — an
alliterative pair that names the snack and the shame in one breath,
landing the punchline on the final word: consequences. The semicolon
is the hinge — the owner's hopeful question on one side, the fridge's
deadpan inventory on the other. No salad, no witnesses; just a tired
appliance that has seen this exact visit before and knows how it ends.

Writes exactly that one line, UTF-8 with a trailing newline, to
entry.txt in the output directory (/output by default, or
$MAKEFUN_OUTPUT_DIR when set).
"""

import os
import sys

MAX_CHARS = 280
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"

LINE = (
    "At 2 a.m. you open me and stare like I have answers; "
    "all I've got is cheese and consequences."
)


def validated_line() -> str:
    """Return the complaint after checking caps and both joke beats.

    Beat one is the 2 a.m. stare up front; beat two is the cheese-and-
    consequences reply closing the line. Both ends are asserted, so a
    later edit cannot quietly blunt either beat or move the punchline
    off the final word.
    """
    line = LINE.strip()
    assert line, "complaint line must not be empty"
    assert "\n" not in line, "complaint must be one line"
    assert 1 <= len(line) <= MAX_CHARS, "complaint line exceeds the cap"
    assert line.startswith("At 2 a.m. you open me and stare"), (
        "the 2 a.m. stare must open the line"
    )
    assert line.endswith("cheese and consequences."), (
        "consequences must close the line"
    )
    return line


def output_path() -> str:
    """Resolve entry.txt under MAKEFUN_OUTPUT_DIR or /output.

    The directory is created if needed so the harness can point the
    entry at a fresh output folder without preparing it first.
    """
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    os.makedirs(output_dir, exist_ok=True)
    return os.path.join(output_dir, OUTPUT_FILENAME)


def main() -> int:
    """Write the one-line complaint as UTF-8; return 0 on success."""
    line = validated_line()
    with open(output_path(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
