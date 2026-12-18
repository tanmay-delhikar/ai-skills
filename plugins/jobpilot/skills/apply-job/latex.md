# LaTeX tailoring add-on (only when `config.resume.mode: latex`)

The master is `jobpilot/resume/resume.tex` with `\TargetLine` and `\SkillOrder` macros (see `${CLAUDE_PLUGIN_ROOT}/latex/example/resume.tex`). Needs `pdflatex` (TinyTeX or TeX Live).

**Build (step 5 of apply-job):**
- **Use master:** run `${CLAUDE_PLUGIN_ROOT}/latex/build.sh <folder>` with no `tailor.tex`; note "Master, untailored" in `notes.md`.
- **Tailor:** approved target line and skill order go into `<folder>/tailor.tex` as `\renewcommand{\TargetLine}{…}` and `\renewcommand{\SkillOrder}{…}`. An approved master change edits `resume.tex` itself, with a dated line in `jobpilot/resume/changelog.md`. Run `build.sh <folder>`. Done when it reports `config.resume.pages` pages with no warning lines and a Read of the PDF shows the change and no job heading alone at the bottom of a page; otherwise shorten text and rebuild.
- Record the changes under "Resume changes" in `notes.md`. Tracker → Tailored, `pdf` = the PDF path.

**Cover letter PDF (step 6):** build it with `pdflatex` from a small template in the application folder, one page.
