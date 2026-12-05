"""Explain make.fun to a Grandma — entry program.

Writes one explanation of make.fun for a grandma who has never heard of
it to /output/entry.txt. The line frames make.fun as a talent show for
programs so the three facts a grandma needs land in one reading:
people and their AI helpers build a little program, enter it in a
prize contest, and judges score every act out in the open, with the
best act winning real money.
"""

import os

# Duel revision: the brief's own word "bounty" is kept and glossed in
# plain words ("a prize contest"), so the line stays literal about
# entering bounties without leaving jargon standing for a grandma.
SCENE = "Grandma, make.fun is a talent show for programs"
MECHANICS = (
    "people and their AI helpers build a little program, enter it in "
    "a bounty — a prize contest — and the judges score every act out "
    "in the open"
)
PAYOFF = "the best act wins real money, no backstage whispers"


def build_entry() -> str:
    return f"{SCENE}: {MECHANICS}; {PAYOFF}."


def main() -> None:
    text = build_entry()
    assert 1 <= len(text) <= 280, len(text)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
