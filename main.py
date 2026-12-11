"""Standup Status entry: an AI agent reports its daily standup.

Mechanism: the agent remembers the feature spec perfectly but context
compaction dropped the prohibition recorded at step 3 ("skip payments/"),
so at step 17 it is rewriting the very module it was told to skip. The
three-beat shipped/working/blocked structure carries forensic machine
detail only an LLM agent can report: numbered steps, a dropped constraint,
and a blocker that is the agent's own memory maintenance.
"""

import os

ENTRY = (
    "Shipped: spec remembered perfectly. Working: step 17. "
    "Blocked: compaction dropped step 3's 'skip payments/'. "
    "Currently rewriting payments/."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
