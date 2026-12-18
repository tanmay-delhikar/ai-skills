# jobpilot: auto-apply to jobs with Claude

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-blue)

A [Claude Code](https://claude.com/claude-code) plugin that fills in job applications in your own Chrome. Give it your resume once. It finds a job, fills in the form, and shows you every answer before sending. **You say yes or no. It never submits on its own.**

![jobpilot demo](docs/media/demo.gif)

*Illustration of a real run, redrawn with made-up data (Jane Doe, a fictional company).*

| 1. It fills in the form | 2. You review every answer | 3. It tracks everything |
|---|---|---|
| ![Filling the form](docs/media/filling.png) | ![Final review](docs/media/review.png) | ![Tracker](docs/media/tracker.png) |

## Set up

**You need:** Claude Code on your own computer (paid Claude plan), Google Chrome with the [Claude in Chrome](https://claude.com/claude-in-chrome) extension signed in to your job sites, and Git. Optional: Python 3 (tracker page), LaTeX (`.tex` resumes).

**Install**, then start a new Claude Code session:

```
claude plugin marketplace add tanmay-delhikar/ai-skills
claude plugin install jobpilot@tanmay-skills
```

## Use it

1. In a new folder (`mkdir ~/job-search && cd ~/job-search && claude`), run `/jobpilot:start` and give it your resume. Confirm your details and answer a few questions.
2. Run `/jobpilot:apply-job` (or add a job link). It fills in the form.
3. At the final review, check the answers (guesses are flagged). Say **yes** to send, or **no** and what to change.

| Command | What it does |
|---|---|
| `/jobpilot:start` | First-time setup. Add `answers`, `prefs` or `check` to redo answers, change preferences or test your setup. |
| `/jobpilot:apply-job [link]` | One application, from search to final review. |
| `/jobpilot:batch` | Several applications, one review. |
| `/jobpilot:status` | What is pending or due. `status page` builds a tracker page. |

## Safety and privacy

- Never sends without your yes. Never creates accounts, types passwords or enters verification codes.
- Never makes up facts: answers come from your saved answers, your resume or you.
- Limits itself to 5 applications per session, 3 minutes apart. Job sites restrict automation, so follow their rules.
- Your data stays on your computer in a `jobpilot/` folder ([settings example](plugins/jobpilot/templates/config.example.yml)). Never share it, and add it to `.gitignore` if the folder is in git.

## Troubleshooting

| Problem | Fix |
|---|---|
| `/jobpilot:` shows nothing | Start a new session on your own computer. Check `claude plugin list`. |
| Install fails | Check your connection and `git --version`. |
| Can't use Chrome | Install the Claude in Chrome extension, then run `/jobpilot:start check`. |
| Repeats a question | Run `/jobpilot:start answers`, or say yes when it offers to save. |
| No tracker page | Install Python 3, or ask Claude to build it with `/jobpilot:status page`. |
| LaTeX build fails | Set the resume mode to `pdf` in `config.yml`, or see the [LaTeX notes](plugins/jobpilot/latex). |

Update: `claude plugin marketplace update tanmay-skills`, then `claude plugin update jobpilot@tanmay-skills`. Remove: `claude plugin uninstall jobpilot@tanmay-skills` (your `jobpilot/` folder stays).

---
Adding a plugin to this marketplace: create `plugins/<name>/` with `.claude-plugin/plugin.json` and a `skills/` folder, then list it in `.claude-plugin/marketplace.json`. MIT license, see [LICENSE](LICENSE).
