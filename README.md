# ai-skills

Add-ons for [Claude Code](https://claude.com/claude-code). Install one with a single command.

## jobpilot: let Claude fill in your job applications

You give it your resume once. It finds jobs on the sites you choose, fills in the application forms in your own Chrome, and shows you everything before sending. **You say yes or no. It never submits on its own.**

**Setting it up** (it asks your questions once, so later applications need less from you):

![Setting up jobpilot](docs/media/setup.gif)

**Applying to a job** (pick a job, review the answers, say yes):

![Applying to a job](docs/media/apply.gif)

**Filling in a form** (it fills each field from your saved answers, flags guesses in orange, and waits for your yes):

![jobpilot filling an application form](docs/media/fill-form.gif)

**Keeping track** (a simple page lists every application and when to follow up):

![The tracker page](docs/media/tracker.png)

*The demos above are illustrations with made-up sample data (a fictional "Jane Doe" and fictional companies; the form is a mock page, `docs/media/sample-form.html`). No real personal details appear.*

## Get started

### Step 1. What you need
- A computer with [Claude Code](https://claude.com/claude-code) (needs a paid Claude plan). The plugin only works in Claude Code on your own computer, not in the Claude website or cloud sessions.
- Google Chrome with the [Claude in Chrome](https://claude.com/claude-in-chrome) extension, signed in to the job sites you want to use. jobpilot never types your passwords.
- Git (used to download the plugin). Check with `git --version`.

Optional: Python 3 (for the tracker page) and LaTeX (only if your resume is a `.tex` file). Skip both if unsure.

### Step 2. Install
Run these two lines in your terminal, then start a **new** Claude Code session:

```
claude plugin marketplace add tanmay-delhikar/ai-skills
claude plugin install jobpilot@tanmay-skills
```

Typing `/jobpilot:` should now list the commands. To update later: `claude plugin marketplace update tanmay-skills`, then `claude plugin update jobpilot@tanmay-skills`.

### Step 3. Your first application
1. Make a folder for your job search and start Claude Code in it: `mkdir ~/job-search && cd ~/job-search && claude`
2. Run `/jobpilot:start` and give it your resume. It fills in your details for you to confirm and asks a few extra questions.
3. Run `/jobpilot:apply-job`. Pick one of the five jobs it shows. It fills in the form.
4. At the final review, read the answers (guesses are flagged). Say **yes** to send, or **no** and what to change.

Try one application first. When it feels right, `/jobpilot:batch` does several at once.

## Using jobpilot

### Commands

| Command | What it does |
|---|---|
| `/jobpilot:start` | First-time setup. Also `start answers`, `start prefs` and `start check` to redo answers, change preferences or check everything works. |
| `/jobpilot:apply-job [job link]` | Apply to one job, from search (or your link) to the final review. |
| `/jobpilot:batch` | Apply to several jobs, with one review at the end. |
| `/jobpilot:status` | See what is pending or due. `status page` builds the tracker page. |

## Good to know

### Safety
- It **never sends** an application without your yes.
- It **never** creates accounts, types passwords or enters verification codes.
- It **never makes up facts.** Answers come from your saved answers, your resume or you.
- It slows down on purpose: at most 5 applications per session, at least 3 minutes apart. Job sites restrict automated applying, so you are responsible for following their rules.

### Your data
Everything personal stays on your computer, in a `jobpilot/` folder inside your job-search folder. Never share that folder. If you keep the job-search folder in git, add `jobpilot/` to `.gitignore`. The tracker is a file called `tracker.csv`, plus an optional `tracker.html` page. Settings live in `config.yml` ([example](plugins/jobpilot/templates/config.example.yml)).

## Help

### Troubleshooting

| Problem | Fix |
|---|---|
| `/jobpilot:` shows nothing | Start a new Claude Code session on your own computer. Run `claude plugin list` to check the plugin is on. |
| Installing the plugin fails | Check your internet connection and that `git --version` works, then try again. |
| It can't use Chrome | Install the Claude in Chrome extension, then run `/jobpilot:start check`. |
| It keeps asking the same question | Run `/jobpilot:start answers`, or say yes when it offers to save an answer. |
| No tracker page | Install Python 3, or ask Claude to build it when you run `/jobpilot:status page`. |
| LaTeX resume fails to build | Set the resume mode to `pdf` in `config.yml`, or see the [LaTeX notes](plugins/jobpilot/latex). |

To remove it: `claude plugin uninstall jobpilot@tanmay-skills`. Your `jobpilot/` folder stays.

---

## Adding a plugin to this marketplace
Create `plugins/<name>/` with `.claude-plugin/plugin.json` and a `skills/` folder, then add it to `.claude-plugin/marketplace.json`. The marketplace name must not be `agent-skills` or another reserved name.

## License
MIT, see [LICENSE](LICENSE).
