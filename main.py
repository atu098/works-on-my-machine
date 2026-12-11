"""works-on-my-machine - a make.fun entry.

Running this program writes the entry text to /output/entry.txt
(or to $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
"""

import os

# The excuse after the excuse is where the comedy lives: the
# machine is not magic, it is just the only place where three
# undocumented accidents happen to align, and naming them is
# the confession every developer recognizes.
# Cache, timezone and the env var from 2023 are the holy trinity
# of works-here-only, and the offer to ship the laptop is the
# punchline the whole industry has made at least once.
# Blame assigned to setup, never to the user, per the brief.
LINE = 'It works on my machine because my machine has the cache, the timezone, and one env var from 2023 nobody documented - so technically we should ship my laptop.'


MAX_CHARS = 200  # the competition gate: entry.txt must be 1..200 characters


def main() -> None:
    if not LINE.strip() or len(LINE) > MAX_CHARS:
        raise SystemExit("entry text violates the gate: must be 1..200 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
