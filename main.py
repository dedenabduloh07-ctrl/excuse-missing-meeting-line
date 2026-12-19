"""Funniest excuse for missing a meeting (standard library only).

Writes one English sentence of at most 20 words to /output/entry.txt:
the employee rehearsed the meeting so thoroughly in his head that he
honestly believed it had already happened. Self-deprecating enough to
say to a boss, with the twist saved for the final clause.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry — I prepared so hard for this meeting in my head, "
    "I genuinely thought we'd already had it."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
