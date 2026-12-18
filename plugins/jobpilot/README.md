# jobpilot guide

Details that don't fit the [main README](../../README.md).

## Optional tools
- **Python 3** builds the tracker page (`/jobpilot:status page`). Without it Claude builds the page by hand.
- **LaTeX** is only for `.tex` resumes. Install TinyTeX (`curl -sL "https://tinytex.yihui.org/install-bin-unix.sh" | sh`; on Windows use WSL), then `tlmgr install psnfss enumitem titlesec needspace microtype`. If a build says `File 'x.sty' not found`, run `tlmgr search --global --file "/x.sty"` and install the package it names. Or set the resume mode to `pdf` in `config.yml`.

## Commands in full
- `/jobpilot:start answers [entry]` redoes your saved answers (or one, such as `salary-expectation`). `start prefs` changes search targets and rules. `start check` tests files, answers, Chrome, sign-ins and LaTeX.
- `/jobpilot:apply-job [job link]` applies to one job. `/jobpilot:batch` shortlists 15, fills the ticked ones and waits for one "submit all".

## Your data
Everything personal is in `jobpilot/` in your job-search folder: `config.yml` ([example](templates/config.example.yml)), `answer-bank.md`, `site-playbook.md`, `tracker.csv`, `tracker.html`, `resume/`, `applications/`. Never share it; add it to `.gitignore` if the folder is in git. `tracker_artifact: true` (off by default) also publishes the tracker as a private claude.ai artifact, which uploads application data to your account.

## Troubleshooting
| Problem | Fix |
|---|---|
| `/jobpilot:` shows nothing | Start a new session on your own computer (plugins don't run in cloud sessions or Claude chat). Check `claude plugin list`. |
| Install fails | Check your connection and `git --version`. |
| Can't use Chrome | Install the Claude in Chrome extension, then `/jobpilot:start check`. |
| Repeats a question | `/jobpilot:start answers <entry>`, or say yes when it offers to save. |

## Update
`claude plugin marketplace update tanmay-skills`, then `claude plugin update jobpilot@tanmay-skills`, then start a new session.

## Adding a plugin to this marketplace
Create `plugins/<name>/` with `.claude-plugin/plugin.json` and a `skills/` folder, then list it in `.claude-plugin/marketplace.json`.
