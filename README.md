# ai-skills

A Claude Code plugin marketplace with my skills. One repo, one install line; each skill bundle is its own plugin.

| Plugin | What it does |
|---|---|
| [`jobpilot`](#jobpilot) | Applies to jobs for you in your own Chrome: finds listings, fills the forms from your saved answers, and asks you **yes or no** before submitting. |

---

## jobpilot

**In short:** you give it your resume once. It searches the job boards you pick, fills each application automatically, and shows you one final review. You answer yes or no. It never submits on its own, and it learns from every application.

### 1. Quick start

1. Set up the tools below (about 10 minutes, one time).
2. Install the plugin (2 commands).
3. Run `/jobpilot:start`, then `/jobpilot:apply-job`.

### 2. Set up the tools (one time)

Open a terminal (macOS: Terminal; Windows: PowerShell; Linux: your terminal). Copy each block, run it, then run the **Check** line. Steps A and B are required, C and D are optional.

> **Plugins only work in a local Claude Code session** on your own computer, not in cloud sessions, Claude chat or Cowork.

#### A. Claude Code (needs a paid Claude plan)

| macOS / Linux | Windows (PowerShell) |
|---|---|
| `curl -fsSL https://claude.ai/install.sh \| bash` | `irm https://claude.ai/install.ps1 \| iex` |

Then open a **new** terminal, run `claude`, and sign in in the browser window that opens.
**Check:** `claude --version` prints a version number.
**Git** is also needed to fetch the plugin. **Check:** `git --version`. If missing: macOS `xcode-select --install`, Debian/Ubuntu `sudo apt install -y git`, Windows `winget install Git.Git`.
*(Alternatives: macOS `brew install --cask claude-code`; Windows `winget install Anthropic.ClaudeCode`. The desktop app works too: use its **Code** tab.)*

#### B. Claude in Chrome (jobpilot drives your own Chrome)

1. Install Google Chrome if you don't have it.
2. Install the **Claude in Chrome** extension from https://claude.com/claude-in-chrome (sign in with the same Claude account).
3. In that Chrome, sign in to the job boards you want to use (LinkedIn, Indeed, ...). jobpilot never types your passwords.

#### C. Python 3 (optional: only for the visual tracker page)

| macOS | Linux (Debian/Ubuntu) | Windows |
|---|---|---|
| `brew install python` | `sudo apt install -y python3` | `winget install Python.Python.3.12` |

**Check:** `python3 --version` (on Windows: `python --version`).

#### D. LaTeX (optional: only if your resume is a `.tex` file or you want tailored resumes)

If your resume is a PDF you can skip this; jobpilot works without it.

| macOS / Linux | Windows |
|---|---|
| `curl -sL "https://tinytex.yihui.org/install-bin-unix.sh" \| sh` | Use **WSL** (Windows Subsystem for Linux) and follow the Linux line inside it. The LaTeX build script needs a Unix shell. |

*(Linux needs `perl` and `xz` first: `sudo apt install -y perl xz-utils`.)* Then open a **new** terminal and install the packages the example resume uses:
```
tlmgr install psnfss enumitem titlesec needspace microtype
```
**Check:** `pdflatex --version` prints a version. If a build later fails with `File 'something.sty' not found`, find and install it: `tlmgr search --global --file "/something.sty"` then `tlmgr install <package it names>`.

### 3. Install the plugin

**Terminal (works everywhere):**
```
claude plugin marketplace add tanmay-delhikar/ai-skills
claude plugin install jobpilot@tanmay-skills
```
**Desktop app instead:** open a **local Code session**, click **+** → **Plugins** → **Manage plugins**, add the marketplace `tanmay-delhikar/ai-skills`, install **jobpilot**.

Then **start a new Claude Code session**. **Check:** typing `/jobpilot:` shows `start`, `apply-job`, `batch` and `status`.

**Update later:** `claude plugin marketplace update tanmay-skills`, then `claude plugin update jobpilot@tanmay-skills`, then start a new session.

### 4. Your first application

1. Make a folder for your job search, for example `mkdir ~/job-search && cd ~/job-search`, and start `claude` there. Your private files go in `jobpilot/` inside it.
2. Run **`/jobpilot:start`**. Give it your resume. It fills in your details from the resume for you to confirm, asks a few things the resume can't tell it (target jobs, locations, work authorization, salary), and runs a health check.
3. Run **`/jobpilot:apply-job`**. It shows 5 ranked listings. You pick one. It fills every page of the form itself and stops only if it has no answer, needs a consent tick, or needs you to sign in.
4. At the **final review** you see the role, resume version and every answer (guesses flagged). Say **yes** to submit, or **no** and what to change.
5. Confirm which new answers to save. Next time it asks less.

Start with one application. When that feels right, try `/jobpilot:batch`.

### 5. Commands

| Command | What it does |
|---|---|
| `/jobpilot:start` | First run: workspace, resume, answers, health check. Also upgrades an older setup. |
| `/jobpilot:start answers [entry]` | Redo your saved answers, or one (for example `salary-expectation`). |
| `/jobpilot:start prefs` | Change search targets and rules. |
| `/jobpilot:start check` | Health check: files, answers, Chrome, sign-ins, LaTeX. |
| `/jobpilot:apply-job [job URL]` | One application, from search (or your URL) to the final review. |
| `/jobpilot:batch` | Several at once: shortlist 15, tick, fill, one review, "submit all" with enforced gaps. |
| `/jobpilot:status [page]` | What's pending, due and skipped. `page` builds a visual `jobpilot/tracker.html`. |

### 6. Safety (built in)
- **Never submits** without your yes (or "submit all" in batch mode).
- **Never** creates accounts, types passwords or enters verification codes. Consent boxes are ticked only on your say-so.
- **Never invents facts.** Answers come from your answer bank, your resume or you.
- **No mass-applying.** Batch mode warns you, allows at most 5 submissions per session and waits at least 3 minutes between them (settings in `config.yml`). Job sites, LinkedIn especially, restrict bulk and automated applying: you are responsible for following each site's terms.

### 7. Your data and options
Everything personal is in `jobpilot/` in your job-search folder (add it to `.gitignore`; never share it): `config.yml` (your rules; template [`config.example.yml`](plugins/jobpilot/templates/config.example.yml)), `answer-bank.md`, `site-playbook.md`, `tracker.csv`, `tracker.html`, `resume/`, `applications/`.

- **Tracker:** `tracker.csv` is always updated. `tracker_page: true` (default) rebuilds `tracker.html` after each application. `tracker_artifact: true` (off by default) also republishes it as one private claude.ai artifact; this uploads your application data to your claude.ai account and only works in sessions with artifact tools.
- **Resume modes:** `pdf` (default) attaches your PDF as is. `latex` tailors the target line and skill order per application (see [`latex/`](plugins/jobpilot/latex)).

### 8. Troubleshooting

| Problem | Fix |
|---|---|
| `/jobpilot:` shows nothing | Start a **new** local session after installing. Type the colon: `/jobpilot:`. Check the plugin is enabled (`claude plugin list`). |
| Marketplace add fails or shows an error | Check your internet connection and that `git` is installed (`git --version`), then try again. |
| "Marketplace name reserved" | You added an old copy. Remove it and add `tanmay-delhikar/ai-skills` again. |
| It can't use Chrome | Install and enable the extension (step B), then `/jobpilot:start check`. |
| It keeps asking the same question | `/jobpilot:start answers <entry>`, or confirm it at the end-of-run save step. |
| No `tracker.html` | Install Python (step C), or Claude builds the page by hand when you run `/jobpilot:status page`. |
| LaTeX build fails | Fix with the `tlmgr` line in step D, or set `resume.mode` to `pdf`. |

**Uninstall:** `claude plugin uninstall jobpilot@tanmay-skills`. Your `jobpilot/` folder stays.

---

## Adding a plugin to this marketplace
Create `plugins/<name>/` with `.claude-plugin/plugin.json` and a `skills/` folder, then add it to `.claude-plugin/marketplace.json`. The marketplace name must not be `agent-skills` or another reserved name.

## License
MIT, see [LICENSE](LICENSE).
