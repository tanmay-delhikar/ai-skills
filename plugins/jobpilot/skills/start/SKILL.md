---
name: start
description: First run and upkeep for jobpilot. Creates your workspace, reads your resume, pre-fills your answers so you only confirm, and checks that everything works. Also `start answers [entry]`, `start prefs`, `start check`.
disable-model-invocation: true
argument-hint: "[answers [entry] | prefs | check]"
---

# /jobpilot:start

The one command for setup. Everything personal lives in `./jobpilot/` in the current folder, never in the plugin. Never print answer-bank values anywhere but back to the user in this chat. Only the user's own words and resume are sources: never guess, never fill from the web, unknown stays **TBD**.

## Modes

- **No argument:** the full guided run below.
- **`answers [entry]`:** only step 4–5 (re-ask all answers, or just the named entry such as `salary-expectation`).
- **`prefs`:** only the search and rule questions of step 5, saved to `config.yml`.
- **`check`:** only step 7 (the doctor).

## Guided run

1. **Check and migrate.** If `jobpilot/config.yml` exists, compare it with `${CLAUDE_PLUGIN_ROOT}/templates/config.example.yml` (the current schema, `config_version: 2`). Keep every value the user set. Add missing keys with the template defaults. Rename or drop retired keys: `score.skip_below` → `rules.skip_below_score`; remove `profile`, `rules.prefer_quick_apply`, `rules.skip_on`, `rules.page_checks_until`, `search.min_candidates`, `batch.shortlist_size`, `cover_letter.tone`, `cover_letter.length`, `tracker`; set `config_version: 2`. If `resume.mode` is missing, infer it from the files in `jobpilot/resume/`. Show the user a short before/after list of what changes, apply it only after a yes, and never touch the answer bank or tracker during the migration. Also upgrade `tracker.csv` if columns are missing (append them, keep rows) and rewrite bare `applications/...` paths in `folder` and `pdf` to `jobpilot/applications/...`. Then ask: keep the rest, update answers, or stop. Never overwrite without a yes.
2. **Workspace.** Copy `${CLAUDE_PLUGIN_ROOT}/templates/` into `./jobpilot/`: `config.example.yml` → `config.yml`, `answer-bank.md`, `site-playbook.md`, `tracker.csv`, and `application/` → `applications/_template/`.
3. **Resume.** Ask for it. A PDF → `jobpilot/resume/resume.pdf` (mode `pdf`, the default). A LaTeX file → `jobpilot/resume/resume.tex` (mode `latex`, the tailoring add-on: see `${CLAUDE_PLUGIN_ROOT}/latex/`). Read it.
4. **Propose from the resume.** Show one table (item, proposed value, source line): name, email, phone, links, location, years of experience, languages. The user confirms or edits; save confirmed rows to the answer bank with **Confirmed** = today. Never infer work authorization, salary, notice period, relocation or consent.
5. **Ask only what the resume cannot answer**, a few questions at a time: target titles, locations, remote, seniority, boards; work authorization per country, notice period, earliest start, relocation, languages as they would state them on a form; salary expectation and what to do with optional salary fields; cover-letter lines to include or leave out; whether to tailor the resume (latex mode). Save to `config.yml` and the answer bank. Skipped = TBD.
6. **Safety settings.** Say in two sentences: job sites restrict automated and bulk applying, and jobpilot never submits without the user's word. Show `batch.max_per_session` and `batch.gap_seconds` and ask to keep or change them.
7. **Doctor.** Show a table (check, OK / Fix / Warn, what to do), changing nothing without a yes:
   - `config.yml` has `config_version: 2` (else run the migration in step 1); workspace files exist; config has titles, locations and boards; `batch.gap_seconds` is at least 60;
   - answer bank: names of TBD entries, must-haves first (`full-name`, `email`, `phone`, `current-location`, `work-authorization`);
   - resume file exists; latex mode: `pdflatex` on the PATH (else how to install TinyTeX or TeX Live);
   - Claude in Chrome tools respond; each board in `config.boards` is signed in (open it, read the page, never type credentials);
   - `site-playbook.md`: warn if it is over about 12 KB or has duplicate site sections, and offer to condense and merge it (show what will be merged first);
   - if the folder is a git repository, `jobpilot/` is ignored.
8. **Finish.** Counts only (entries confirmed, entries TBD), then the next step: `/jobpilot:apply-job`.
