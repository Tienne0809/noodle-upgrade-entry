#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Entrypoint for make.fun competition
u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993.

Writes a single plain-text sentence (<=180 chars) to /output/entry.txt.
Deterministic: no input, no network, no randomness, no time dependence.
"""

import os

ENTRY = (
    "The single best upgrade: crack a jammy six-minute egg over the "
    "noodles and let its golden yolk melt into the broth, turning a "
    "packet into a rich, silky restaurant-grade bowl."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry length {len(text)} out of range"
    assert text.count(".") == 1, "entry must be a single sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
