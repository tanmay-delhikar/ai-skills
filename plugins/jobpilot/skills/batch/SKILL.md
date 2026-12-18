---
name: batch
description: Apply to several listings in one sitting: shortlist, tick the ones you want, fill them one after another, then one review and "submit all" with enforced gaps between submissions.
disable-model-invocation: true
argument-hint: ""
---

# /jobpilot:batch

Several applications in one sitting with one review at the end. It does **not** remove the human: nothing is submitted until the user reads the review and says "submit all", and submissions are spaced out. Follow the guardrails, step wording and file layout of `/jobpilot:apply-job` (steps 3–9 apply to each listing); this file only adds what is different. If `jobpilot/config.yml` is missing, or `full-name`, `email` or `phone` is TBD, stop and send the user to `/jobpilot:start`.

**Warn first, every time**, in plain words, and wait for the user to acknowledge: job sites restrict automated and bulk applying (LinkedIn can limit or suspend accounts); mass-applying with generic answers also tends to get rejected; this session is capped at `batch.max_per_session` submissions with at least `batch.gap_seconds` between them; the user is responsible for following each site's terms. The cap and gap are changed only by the user editing `config.yml`, never on request inside a run.

1. **Shortlist** 15 listings (apply-job steps 0–2, same ranking). The user ticks the ones they want. If they tick more than the cap, keep the top-ranked up to it and say which are left for another session.
2. **Prepare** each ticked listing (apply-job steps 3–5): folders, all evaluators in parallel, the score threshold, then tailor or use master (ask once, in one table, per `config.rules.tailoring`). Cover letters are drafted for all and approved together.
3. **Fill sequentially**, one listing at a time in its own tab, stopping at each form's final review page. Fill automatically without mid-form approval stops (apply-job step 7); stop and ask only when there is no source. Leave each form unsubmitted.
4. **One review:** a table of all filled applications (role, company, score, resume version, flags for guessed answers); the pre-submit summary of any one on request.
5. **"Submit all":** only after the user says "submit all" (or names the ones to submit). Submit one at a time, waiting `batch.gap_seconds` plus a random 0–60 s between submissions, confirm each site's success page before the next, update the tracker after each, and refresh the tracker views once at the end (`tracker.md` in the apply-job skill folder). On a CAPTCHA, a verification prompt or any warning from a site, stop the whole batch and tell the user.
6. **Lessons** (apply-job step 9), once for all applications together.
