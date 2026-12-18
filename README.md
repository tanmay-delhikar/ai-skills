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

## Set up in 2 minutes

You need [Claude Code](https://claude.com/claude-code) (paid plan) and Chrome with the [Claude in Chrome](https://claude.com/claude-in-chrome) extension, signed in to your job sites. Then:

```
claude plugin marketplace add tanmay-delhikar/ai-skills
claude plugin install jobpilot@tanmay-skills
```

Start a new Claude Code session in a new folder (`mkdir ~/job-search && cd ~/job-search && claude`) and run:

1. `/jobpilot:start`: give it your resume and confirm a few answers.
2. `/jobpilot:apply-job`: it fills in the form. Say **yes** to send or **no** to change something.

More: `/jobpilot:batch` (several jobs, one review) and `/jobpilot:status` (what's due; `status page` builds a tracker page).

## Safety

It never sends without your yes, never makes up facts, and never types passwords or creates accounts. It stops at 5 applications per session, 3 minutes apart. Job sites restrict automation, so follow their rules. Your data stays on your computer in a `jobpilot/` folder.

## Need help?

Nothing shows up after `/jobpilot:`? Start a new session and check `claude plugin list`. Chrome not working? Run `/jobpilot:start check`. More fixes and options (LaTeX resumes, settings): [plugin guide](plugins/jobpilot).

MIT license. Remove with `claude plugin uninstall jobpilot@tanmay-skills`.
