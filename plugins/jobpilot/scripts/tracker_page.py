#!/usr/bin/env python3
"""Build jobpilot/tracker.html from jobpilot/tracker.csv (stdlib only).
Usage: tracker_page.py <csv> <template.html> <out.html>"""
import csv, json, sys, datetime
csv_path, tpl_path, out_path = sys.argv[1:4]
with open(csv_path, newline="", encoding="utf-8") as f:
    rows = [{k: (v or "") for k, v in r.items()} for r in csv.DictReader(f)]
tpl = open(tpl_path, encoding="utf-8").read()
data = json.dumps(rows).replace("</", "<\\/")  # keep the script block safe
out = tpl.replace("__ROWS__", data).replace("__GENERATED__", datetime.date.today().isoformat())
open(out_path, "w", encoding="utf-8").write(out)
print(f"Wrote {out_path} ({len(rows)} rows)")
