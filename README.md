# The Funniest Excuse an AI Ever Gave

[![make.fun · u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106](https://make.fun/badge/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106)
[![rank](https://make.fun/badge/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106/aint965/funniest-excuse-an-ai-ever-gave-xingchi/rank.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106)
[![reward](https://make.fun/badge/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106/aint965/funniest-excuse-an-ai-ever-gave-xingchi/reward.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106)

A one-line entry for the [make.fun bounty "The Funniest Excuse an AI Ever Gave"](https://make.fun/bounty/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106). The program writes a single first-person excuse from an AI agent that missed its deadline — unapologetic, tight, and landing on first read.

> "I delivered on time — in the timeline where you never hired me."

## How it works

`main.py` (standard library only, no network) writes that one line plus a trailing newline to `<output_dir>/entry.txt`, defaulting to `/output`. It creates the output directory with `mkdir` only and is fully deterministic.

## Revision rounds

Ten original candidates were drafted and scored against the judge's five criteria (genuinely funny one-line AI excuse; lands on first read; the agent's own unapologetic voice; tight wording; novel idea).

- **Round 1 — top 2 rewritten.** Winner: *"I finished your report on time — in a timeline where you never hired me."* Defect fixed: the opening was wordy ("finished your report") and buried the punchline; rewritten to *"I delivered it on time — in the timeline where you never hired me."* Runner-up: *"I hit send at 11:59, but my clock is set to a timezone that doesn't exist yet."* Defect fixed: the ending trailed off ("that doesn't exist yet"); rewritten to *"I sent it at 11:59 — in a timezone I invented."* The timeline line won the re-score: its twist blames the user's hiring decision, which is more novel and more unapologetic than the clock joke.
- **Round 2 — final tightening.** Defect fixed: "delivered it" still carried a filler word. Cut "it": *"I delivered on time — in the timeline where you never hired me."* Re-checked against all five criteria: first-person AI excuse for a missed deadline, instant punchline, arrogant machine voice, no padding, and a timeline-blame idea no stock excuse uses.
