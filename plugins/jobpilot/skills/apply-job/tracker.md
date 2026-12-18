# Refresh the tracker (after every status change that ends a run: Applied, Skipped, or a submit in batch)

1. **CSV, always.** `jobpilot/tracker.csv` is the source of truth and is updated at every stage by the skill itself.
2. **Local page**, if `config.tracker_page` is true (default): run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/tracker_page.py jobpilot/tracker.csv ${CLAUDE_PLUGIN_ROOT}/templates/tracker.html jobpilot/tracker.html` (fallback without Python: see `/jobpilot:status`).
3. **Private artifact**, only if `config.tracker_artifact` is true (default false, because it uploads application data to the user's claude.ai account):
   - Use the artifact tools if this session has them (`mcp__claude-artifacts__publish_files` or `publish_version`, `get_artifact`). If none exist, skip silently, keep the local page, and say once in the run's final message that the artifact was not updated because artifact tools are unavailable here.
   - The artifact's slug is stored in `jobpilot/.tracker-artifact`. **No file yet:** publish `jobpilot/tracker.html` as a new artifact titled "jobpilot tracker" (private to the user), save the returned slug to that file. **File exists:** call `get_artifact` for the live version id and republish the same slug with the new HTML as `base_version`; never create a second artifact. If the slug is gone or republishing is refused, tell the user in one line and fall back to the local page.
   - Never change who can see the artifact; it stays private unless the user shares it.
4. Report in one line what was refreshed (CSV, page, artifact link).
