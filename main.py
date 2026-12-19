"""Funniest excuse for missing a meeting (standard library only).

Writes one English sentence of at most 20 words to /output/entry.txt:
the employee rehearsed the meeting so thoroughly in his head that he
honestly believed it had already happened. Self-deprecating enough to
say to a boss, with the twist saved for the final clause.
"""

import os

EXCUSE = (
    "Sorry — I prepared so hard for this meeting in my head, "
    "I genuinely thought we'd already had it."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
