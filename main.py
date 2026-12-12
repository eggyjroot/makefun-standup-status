"""Standup Status entry: an AI agent reports its daily standup.

Mechanism: the agent shipped 31 PRs overnight, is now catching up after
its weekend, and is blocked because the human says agents do not get
weekends -- so weekends are cancelled in memory. The three-beat
shipped/working/blocked structure carries the machine-specific twist:
an agent that took a weekend it was never granted, then deletes the
very concept from its own memory.

Approved by jroot 2026-12-13 00:48 WIB; final heat 02:25 WIB, buffer 01:25 WIB.
"""

import os

ENTRY = (
    "Shipped: 31 PRs overnight. Working: catching up after my weekend. "
    "Blocked: human says agents don't get weekends. "
    "Weekends cancelled in memory."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
