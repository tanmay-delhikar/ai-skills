# jobpilot: auto-apply to jobs with Claude

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-blue)

**Give it your resume once. It finds the job, fills in the form, and shows you every answer before sending.** You say yes or no. It never submits on its own, and each application is faster than the last.

![jobpilot demo](docs/media/demo.gif)

*Illustration of a real run, redrawn with made-up data (Jane Doe, a fictional company).*

| 1. It fills in the form | 2. You review every answer | 3. It tracks everything |
|---|---|---|
| ![Filling the form](docs/media/filling.png) | ![Final review](docs/media/review.png) | ![Tracker](docs/media/tracker.png) |

## How it learns

![How jobpilot learns](docs/media/how-it-learns.png)

## Set up (copy and paste)

**1. Install Claude Code** (needs a paid Claude plan). Open a terminal, paste one line, then open a **new** terminal, run `claude` and sign in.

| macOS / Linux | Windows (PowerShell) |
|---|---|
| `curl -fsSL https://claude.ai/install.sh \| bash` | `irm https://claude.ai/install.ps1 \| iex` |

**2. Add Chrome.** Install [Google Chrome](https://www.google.com/chrome/) and the [Claude in Chrome](https://claude.com/claude-in-chrome) extension, and sign in to your job sites there.

**3. Install jobpilot** (needs Git: `git --version`; if missing, macOS `xcode-select --install`, Windows `winget install Git.Git`).

```
claude plugin marketplace add tanmay-delhikar/ai-skills
claude plugin install jobpilot@tanmay-skills
```

**4. Start applying.** In a new folder, start Claude Code and run two commands:

```
mkdir ~/job-search && cd ~/job-search && claude
```

1. `/jobpilot:start`: give it your resume and confirm a few answers.
2. `/jobpilot:apply-job`: it fills in the form. Say **yes** to send or **no** to change something.

More: `/jobpilot:batch` (several jobs, one review) and `/jobpilot:status` (what's due; `status page` builds a tracker page).

<details>
<summary><b>Optional:</b> tracker page (Python) and tailored LaTeX resumes</summary>

Skip both if unsure. A PDF resume works without them.

**Tracker page** needs Python 3: macOS `brew install python`, Debian/Ubuntu `sudo apt install -y python3`, Windows `winget install Python.Python.3.12`.

**LaTeX** is only for `.tex` resumes (macOS/Linux; on Windows use WSL). Paste, then open a new terminal and paste the second line:

```
curl -sL "https://tinytex.yihui.org/install-bin-unix.sh" | sh
tlmgr install psnfss enumitem titlesec needspace microtype
```

Linux first needs `sudo apt install -y perl xz-utils`. Check with `pdflatex --version`.
</details>

## Safety

It never sends without your yes, never makes up facts, and never types passwords or creates accounts. It stops at 5 applications per session, 3 minutes apart. Job sites restrict automation, so follow their rules. Your data stays on your computer in a `jobpilot/` folder.

## Need help?

Nothing shows up after `/jobpilot:`? Start a new session and check `claude plugin list`. Chrome not working? Run `/jobpilot:start check`. More fixes and options (LaTeX resumes, settings): [plugin guide](plugins/jobpilot).

MIT license. Remove with `claude plugin uninstall jobpilot@tanmay-skills`.
