---
name: log-missed-question
description: Record a missed or guessed practice question in docs/error-log.md with the learner's rationale and a Microsoft Learn source. Use after the user reviews a practice question they got wrong or were unsure about.
---

# Log a missed question

1. Collect: set and question number (e.g. "Q51-100 / 57"), exam domain, the user's answer, their confidence (1-5).
2. Find the concept on Microsoft Learn (WebFetch or search) and capture the URL. Do not rely on the PDF answer key; if the key disagrees with Learn, say so.
3. Write a one- or two-sentence rationale in the learner's voice for why the correct choice fits the scenario, and what to review. Do not paste the full question or options.
4. Append one row to the table in `docs/error-log.md` using its existing columns. Do not rewrite earlier rows.
5. If the same concept already appears in the log, note it in "Review needed" instead of adding a duplicate.
