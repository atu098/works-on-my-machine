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
# Draft notes kept with the entry:
# - The classic sentence is the setup, so the entry spends its
#   characters on the because: three named accidents that only
#   align on one laptop on Earth.
# - Cache first because it is the most common ghost, timezone
#   second because it only bites at midnight, and the env var
#   from 2023 last because undocumented config is the deepest cut.
# - "Technically" is the weasel word that makes the conclusion
#   sound like engineering instead of surrender.
# - Shipping the laptop is the industry punchline; every team
#   has joked about containerizing the developer instead.
# - Blame stays on the setup, never the user, per the brief,
#   and the line is 157 characters inside the 200 gate.
# - Voice: first person, a little proud, a little caught.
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
