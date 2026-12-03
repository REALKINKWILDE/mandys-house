#!/usr/bin/env python3
"""Sync tracker.json + EDITORIAL-CALENDAR.md with article front-matter status."""
import os, re, json, datetime

OUT = os.path.dirname(os.path.abspath(__file__))
ARTS = os.path.join(OUT, "articles")
tracker_path = os.path.join(OUT, "tracker.json")

rows = json.load(open(tracker_path, encoding="utf-8"))
by_day = {r["day"]: r for r in rows}

for fn in os.listdir(ARTS):
    if not fn.endswith(".md"):
        continue
    s = open(os.path.join(ARTS, fn), encoding="utf-8").read()
    m = re.match(r"---\n(.*?)\n---", s, re.S)
    if not m:
        continue
    fm = m.group(1)
    dm = re.search(r"day:\s*(\d+)", fm)
    sm = re.search(r'status:\s*"([^"]+)"', fm)
    if not dm:
        continue
    day = int(dm.group(1))
    if day in by_day and sm:
        by_day[day]["status"] = sm.group(1)

json.dump(rows, open(tracker_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

# rewrite calendar with current statuses
out = ["# 365-Day Editorial Calendar", "",
       f"Start: {rows[0]['date']} · End: {rows[-1]['date']} · {len(rows)} articles", "",
       "One unique topic per day. Series are marked. Categories rotate by month.", ""]
theme = None
for r in rows:
    if r["theme"] != theme:
        theme = r["theme"]
        out.append(f"\n## {r['theme']} — {r['category']}\n")
        out.append("| Day | Date | Title | Series | Status |")
        out.append("|-----|------|-------|--------|--------|")
    out.append(f"| {r['day']} | {r['date']} | {r['title']} | {r['series']} | {r['status']} |")
open(os.path.join(OUT, "EDITORIAL-CALENDAR.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")

pub = sum(1 for r in rows if r["status"] == "published")
print(f"published: {pub}/{len(rows)} | planned: {len(rows)-pub}")
