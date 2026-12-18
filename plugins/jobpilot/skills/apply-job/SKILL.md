---
name: apply-job
description: Find one job listing that fits your profile, evaluate the fit, tailor the resume, and fill its application in Chrome as a supervised run. Submits only when you say so.
argument-hint: "[job URL]"
---

# /jobpilot:apply-job

One **supervised run** = one application, end to end, in the user's own Chrome while they watch. Every correction the user makes is a **lesson** you save (step 9). For several applications at once use `/jobpilot:batch`; for the dashboard use `/jobpilot:status`.

If `jobpilot/config.yml` is missing, or the answer bank still has TBD in `full-name`, `email` or `phone`, stop and tell the user to run `/jobpilot:start`.

**Guardrails** (each needs the user's explicit word for this application, every time):
- Submit only after the user says "submit" in this conversation. When Claude started this run on its own (not typed by the user), the same rule holds: never infer consent from the request to "apply", and never submit on a standing or earlier approval.
- Account creation, passwords, verification codes and sign-ins are the user's: stop and let them do it in the tab.
- Consent and privacy checkboxes are the user's to tick, or to tell you "accept".
- Answers come from the answer bank, the resume, or the user. No source = stop and ask. Never claim a skill, credential, language level, visa or residency the user lacks, even on a poor-match listing.
- Respect each site's terms: one application per session here, human pace, no bulk actions.

**Paths:** in the tracker, `folder` and `pdf` are always stored from the working folder, as `jobpilot/applications/<name>/...` (never a bare `applications/...`), so every skill resolves them the same way.

**Files** (in `jobpilot/`): `config.yml`, `answer-bank.md`, `site-playbook.md`, `tracker.csv` (columns: `date, company, role, city, board, channel, language, score, link, folder, pdf, status, applied, followUp, updated`; statuses: Shortlisted, Evaluated, Tailored, Applied, Interview, Offer, Rejected, Withdrawn, Skipped), `resume/`, `applications/<YYYY-MM-DD>-<company>-<role>/`.

## Steps

**0. Prepare.** Load the `anthropic-skills:chrome-browser` skill and the Chrome tools (with `form_input`, `file_upload`). Read config and answer bank, and only the playbook sections of the boards and sites you will use (not the whole file). List the tracker so known listings are skipped.

**1. Search** (skip when given a job URL: open it and go to step 3). For each board in `config.boards`, in a new tab, following its playbook section: `search.titles`, `search.locations` (plus remote if `search.remote`), posted within `search.max_age_days`, **most recent first**, seniority per `search.seniority` and `search.exclude_levels`, languages per `search.languages`. Record each listing's posted age. Skip listings already on the tracker. Requirements the user may not meet (language, local presence, visa) are noted, not used to skip. Stop at 8 candidates or when results run out.

**2. Shortlist.** Rank by relevance (title match, must-have skills against the resume) and recency, both high priority; Easy Apply breaks ties. Show the top 5: rank, role, company, city, board, posted age, quick-apply?, language, language requirement, needs account, link.
⏸ The user picks one. Write all 5 to the tracker as Shortlisted.

**3. Set up.** Folder from `applications/_template/`. `job-description.md`: header plus the complete listing text from `get_page_text`, unedited (never an abridged summary). Tracker row gets `folder` (path form above). Fill the templates with real content: replace every placeholder, delete placeholder comments and empty sections as you go, so `notes.md` holds only what happened.

**4. Evaluate (always).** Dispatch the `jobpilot:evaluator` agent with the folder path, even for "use master", even if the form looks trivial. Show its score, tailoring verdict with reason, top gaps and suggested changes. Tracker → Evaluated with `score`. If `config.rules.skip_below_score` is above 0 and the score is lower, set Skipped with the reason in `notes.md`, refresh the tracker views (`tracker.md`), say so in one line, and stop (unless the user overrides).
If `config.rules.tailoring` is `never`, use the master. Otherwise ⏸ ask: **Use master**, **Tailor** (user approves, edits or rejects each change), or **Skip**.

**5. Resume PDF.** PDF mode: copy `resume/resume.pdf` into the folder, note "Master, untailored", set `pdf`. LaTeX mode: follow `latex.md` in this skill folder.

**6. Cover letter** when the form has a cover-letter field (mandatory or optional) and `config.cover_letter.enabled`: draft a one-page `cover-letter.md` from the resume only, positive and confident, with a bold "Application: <role>" line, a short intro, 3–4 achievement bullets from resume bullets (company, what, measured result), and a short close; add the `include` lines, leave out the `exclude` topics, never admit a gap (omit it, but every claim stays true). Show it for approval, produce `cover-letter.pdf`, upload it. If the site offers no file input, the user uploads it in the tab.

**7. Fill the form automatically.** Use the board's quick-apply flow when offered, else the company site; read its playbook section first. Always attach **this application's PDF from its folder** (`<folder>/resume.pdf`, or the PDF set in the tracker's `pdf`), never the board's saved or preselected resume: if the form preselects a saved resume, replace it. If the site only offers a plain upload button with no reachable file input, ask the user to upload that exact file. Go through every page and fill every field yourself, **without stopping for approval between pages**: match each question to the answer bank by meaning; draft free text from the resume and listing; write job-specific answers fresh. Truthful answers apply (language, work authorization, sponsorship, location, relocation); with no fitting option pick the closest truthful one and note it as flagged. Optional salary fields follow `config.rules.salary` (`blank`, `ask`, `bank`). Keep a running list of every answer with its source (bank / resume / drafted) and every flag. **Stop and ask only when there is no source**: no bank entry or TBD, a mandatory salary field with no bank figure, a consent box without a standing rule (ask once for all consent boxes together), or an account wall / sign-in / verification code (the user handles it in the tab, then you continue). Done when the final review page is open and every required field is filled.

**8. Final review.** First a **pre-submit summary**: role, company, score, resume version (master or tailored, with the changes), cover letter yes/no, every answer marked by source with each guessed or closest-option answer flagged. Then every answer, the PDF and any cover letter; write them to "Form answers" in `notes.md`.
⏸ Ask "Submit this application? yes or no". Click Submit only after the user says yes (or "submit"); on no, ask what to change, fix it, and ask again. If they hold, leave the tab open and stop. Afterwards confirm the site shows it as sent; tracker → Applied, `applied` = today, `followUp` = today + `config.follow_up_days`, `channel` set. Then refresh the tracker views as in `tracker.md` in this skill folder (local page and optional private artifact), automatically, without asking.

**9. Lessons** (always with the user's confirmation):
- **New questions and answers:** table of each question that had no bank entry, or that the user corrected: question, answer used, proposed entry name, kind (profile fact or reusable answer; job-specific answers are never stored). Save the confirmed ones with new wording under **Asked as**, **Confirmed** = today. Consent boxes are saved only if the user states a standing rule in their own words.
- **Site behaviour:** edit `site-playbook.md` under the **playbook rules** below.
- **Process change:** add to `config.yml` only when the user says "make that a rule".
Report each saved item in one line.

## Playbook rules (keep it small: it is read on every run)
- **One section per site.** Before adding, search for the site's section (match by name or domain, including ones like "Workday (Acme)"); add to it, never create a duplicate. Merge duplicates you find.
- **Lines, not logs:** one short factual line per learning, dated, in your own words. Never paste page text, HTML, URLs with tokens, or form dumps.
- **Dedupe:** skip a learning already recorded; replace a line that turned out wrong.
- **Cap:** at most 12 dated lines per site. When a section would exceed that, merge older lines into a short undated "Known behaviour" list first. Keep the whole file under about 12 KB; if it is larger, condense the oldest sections before adding, and tell the user in one line.
- Per-company one-off notes belong in that application's `notes.md`, not in the playbook; keep only behaviour that repeats across companies on the same platform.
