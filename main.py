"""Shovels, Power, Earnings -- AI stocks or Bitcoin, one year out.

Writes one sharp line (149 characters, inside the 1-180
gate) to /output/entry.txt, committing to a side with no
hedging: AI stocks win the next 12 months because they sell
the shovels, the power contracts and the earnings, while
Bitcoin only sells the story of selling shovels. Revised
after a local run: one side, no hedge, 149 characters.
"""

import os

LINE = (
    "AI stocks win the next 12 months: they sell the shovels, "
    "the power contracts and the earnings, while Bitcoin "
    "only sells the story of selling shovels."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(LINE) <= 180
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
