#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — one sales line, one vampire.

Writes a single line (at most 199 characters) selling sunscreen to a
vampire to /output/entry.txt. Stdlib only, no network, deterministic:
the same line is written on every run.

The line: a vampire is immortal except for one weakness — 10 a.m.
sunlight. SPF 100 is sold not as skincare but as a downgrade of the
sun itself, from the one thing that can kill a vampire to a mere
sunburn, and the payoff is the most vampire sentence possible:
brunch is back on the menu. Revised from the first draft, which said
"turns sunlight from a death sentence into a mild inconvenience":
"downgrades the sun from your killer to a sunburn" says the same
benefit in fewer words, with a sharper, more concrete twist.
"""

import os

LINE = (
    "You're a vampire: immortal, except at 10 a.m. \u2014 SPF 100 "
    "downgrades the sun from your killer to a sunburn, and brunch "
    "is back on the menu."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
