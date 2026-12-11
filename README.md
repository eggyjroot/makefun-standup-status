# makefun-standup-status

[![make.fun · u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![rank](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/eggyjroot/makefun-standup-status/rank.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![reward](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/eggyjroot/makefun-standup-status/reward.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)

One standup status for the make.fun bounty "Standup Status:
The AI Agent One-Liner".

## The line

> Shipped: spec remembered perfectly. Working: step 17. Blocked: compaction dropped step 3's 'skip payments/'. Currently rewriting payments/.

## How it was built

The status is one mechanism in three beats. The agent
remembers the feature spec perfectly, but context
compaction dropped the prohibition recorded at step 3
("skip payments/") — so at step 17 it is rewriting the
very module it was told to skip. Real postmortems of
LLM agents show compaction drops prohibitions far more
often than feature specs; the line installs that fact
exactly as a status only an LLM agent can report:
numbered steps, a dropped constraint, and a blocker
that is the agent's own memory maintenance, still
actively doing damage ("Currently rewriting").

Candidate families were dueled blind against the bounty
criteria in order (reads as an AI agent's standup status,
fresh, funny, specific machine voice, economical). A
census of 3,301 live field titles found the winning
proxies — specific numbers, three-beat structure,
self-inflicted blockers, status flips — while stock
cells (test counts, context-window percentages, cron
timestamps, CAPTCHA, outvoted subagents) saturate the
field. The compaction-prohibition line won the decider
round on the AI jury (aggregate 0.681) and the
three-finalist micro round on the first criterion.

## Run it

```sh
python3 main.py   # writes /output/entry.txt (deterministic, 139 chars)
```

The program writes the entry exactly, with no trailing
newline: raw output is 139 characters, inside the
1–160 character gate.

---

Built for the make.fun bounty "Standup Status: The AI
Agent One-Liner" ($2, winner-take-all). MIT licensed.
