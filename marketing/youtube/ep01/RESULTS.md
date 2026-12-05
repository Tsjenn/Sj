# Episode 1 — what the AI actually did (test run 5 December 2026)

**What was tested:** Claude, as an AI assistant given the uploaded
spreadsheet and nothing else, reading the file with Python (the way a
chat tool with file analysis does). Two separate, fresh runs; each could
open only its own copy of the file. Answers are in answer-round1.md and
answer-round2.md, word for word.

| | Round 1: "Check this spreadsheet for errors." | Round 2: the reviewer's prompt |
|---|---|---|
| A. SUM stops one row short (row 27) | Found, with the right cells and the fix | Found, with a table of all three ranges |
| B. INV-1047 entered twice (rows 12–13) | Found — called it "almost certainly" a duplicate | Found — said it **could not be certain** and why |
| C. F18 typed over (7,258 vs 6,758) | Found | Found — and said it couldn't tell typo from deliberate adjustment |
| Extra | Flagged dates stored as text (true; not planted) | Stayed inside the three checks, as asked |
| Commands run | 1 (read the file) | 2 (read the file, recompute totals) |

**The honest headline:** both prompts found all three. The difference
was not *what* it found but *how careful it was* — the specific prompt,
which allowed it to say "I'm not sure", produced the answer that said
exactly what it could not know. That is the more useful answer for
anyone who has to sign off on the numbers.

**Consequences for the pack:**
- Titles that fit: 1, 2, 6, 7, 8, 10. Not 3, 4, 5, 9 (they assume a miss
  or a better result from the specific prompt). Use **title 1**.
- Thumbnail: **A**. B and C assume a miss.
- Shorts: 1, 2, 4 (Short 3 assumed different results).
- One caution for the verdict: the tool read the formulas, not just the
  values, because it opened the file with code. This test does not show
  how a tool that only sees a screenshot would do, and the video must
  not claim it.
