---
name: status
description: Dashboard of your applications from the jobpilot tracker: applied, pending, skipped and why, follow-ups due, interviews.
disable-model-invocation: true
argument-hint: "[page | company or status filter]"
---

# /jobpilot:status

Read `jobpilot/tracker.csv` (or the tracker in `config.tracker`) and the `notes.md` in each application folder. Change nothing.

Show:
1. **Counts** by status: Shortlisted, Evaluated, Tailored, Applied, Interview, Offer, Rejected, Withdrawn, Skipped.
2. **Due now:** Applied rows with `followUp` on or before today (company, role, days since applied), and Interview rows.
3. **Pending:** Shortlisted, Evaluated and Tailored rows, with score and what each is waiting for (a pick, a cover letter, a PDF).
4. **Skipped and why:** each Skipped row with the reason from its `notes.md` (below the score threshold, user skip, duplicate).
5. **This week:** applications submitted in the last 7 days, against `batch.max_per_session` and the user's own pace.

**`/jobpilot:status page`** also builds a visual tracker: run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/tracker_page.py jobpilot/tracker.csv ${CLAUDE_PLUGIN_ROOT}/templates/tracker.html jobpilot/tracker.html`, then tell the user to open `jobpilot/tracker.html` in a browser (sortable table, status filters, search, follow-ups due highlighted). If Python is missing, replace `__ROWS__` in the template with the CSV rows as a JSON array of objects and `__GENERATED__` with today's date, and write the result to `jobpilot/tracker.html`. The page holds personal data and stays in `jobpilot/`. For the private artifact, follow step 3 of `${CLAUDE_PLUGIN_ROOT}/skills/apply-job/tracker.md`.

With any other argument, filter to that company or status. Offer one next action ("follow up with X", "run `/jobpilot:apply-job`"). Never send messages or emails for the user.
