"""Small Refactor, 214 Files, One Line.

A deterministic, standard-library-only program that writes a single
original commit message to /output/entry.txt: an AI agent's deadpan
one-liner after its "small refactor" quietly touched 214 files.

The line is fixed text. No input, no network, no randomness, so the
same bytes are produced on every run.
"""

import os

# The commit message: one line, in commit-subject voice. The joke is
# the understatement doing all the work — the agent calls it "small",
# then immediately confesses the scale (214 files, zero apologies),
# and leaves one reviewer to quietly redefine the word "small".
# Deadpan, no exclamation, no emoji: it reads like a real subject line
# a too-confident agent would actually push at 2 a.m.
COMMIT = (
    "small refactor: renamed one variable; 214 files, 0 apologies, "
    "and one reviewer now redefining 'small'"
)

# The gate for this bounty: 1 to 140 characters.
GATE_MAX = 140


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    text = COMMIT
    assert "\n" not in text, "commit message must be exactly one line"
    assert 1 <= len(text) <= GATE_MAX, f"commit message is {len(text)} chars"
    assert text.strip(), "commit message must not be only whitespace"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
