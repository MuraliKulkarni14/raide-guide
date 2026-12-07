"""Feasibility: check every champion in every extracted team against data/roster.csv.

Usage: python3 pipeline/feasibility.py YYYY-MM-DD [extractions.json ...]
Default input: runs/<date>/extractions.json. Writes runs/<date>/feasibility.json and feasibility.md.
This step is mechanical (name matching). Substitutes for missing champions and the skeptic review
are done by Claude in the weekly session, following pipeline/RUNBOOK.md.
"""
import csv
import datetime as dt
import difflib
import json
import re
import sys

from common import ROOT, run_dir


def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower().replace("the ", ""))


def load_roster():
    rows = list(csv.DictReader(open(ROOT / "data" / "roster.csv")))
    return {norm(r["Name"]): r for r in rows}


def match(name, roster):
    n = norm(name)
    if not n or n == "unclear":
        return "unclear", None
    if n in roster:
        return "owned", roster[n]["Name"]
    # first name only ("Siegfrund" -> "Siegfrund the Nephilim"), only if unique
    starts = [k for k in roster if k.startswith(n) and len(n) >= 4]
    if len(starts) == 1:
        return "owned", roster[starts[0]]["Name"]
    close = difflib.get_close_matches(n, roster.keys(), n=1, cutoff=0.88)
    if close:
        return "probable", roster[close[0]]["Name"]
    return "missing", None


def main(date, paths):
    rd = run_dir(date)
    paths = paths or [rd / "extractions.json"]
    recs = [r for p in paths for r in json.loads(open(p).read())]
    roster = load_roster()
    out, lines = [], [f"# Feasibility — {date}\n",
                      "Status per champion: owned / probable (fuzzy name match, confirm) / missing / unclear.\n"]
    for rec in recs:
        for i, t in enumerate(rec["extraction"].get("teams", [])):
            champs = []
            for c in t.get("champions", []):
                status, owned_as = match(c.get("name", ""), roster)
                champs.append({**c, "status": status, "owned_as": owned_as})
            n_owned = sum(c["status"] == "owned" for c in champs)
            team = {"video_id": rec["video_id"], "url": rec["url"], "title": rec["title"],
                    "channel": rec["channel"], "age_days": rec.get("age_days"), "team_index": i,
                    "mode": t.get("mode"), "difficulty": t.get("difficulty"),
                    "faction_crypt": t.get("faction_crypt"), "timestamp": t.get("timestamp"),
                    "confidence": t.get("confidence"), "strategy": t.get("strategy"),
                    "owned": n_owned, "size": len(champs), "champions": champs}
            out.append(team)
    out.sort(key=lambda t: (-(t["owned"] / max(t["size"], 1)), t["mode"] or ""))
    for t in out:
        ts = f"&t={t['timestamp']}" if t.get("timestamp") else ""
        lines.append(f"## {t['mode']} {t.get('difficulty') or ''} — {t['owned']}/{t['size']} owned "
                     f"({t['confidence']} confidence)\n")
        lines.append(f"[{t['title']}]({t['url']}) · {t['channel']} · {t['age_days']} days old · at {t.get('timestamp')}\n")
        for c in t["champions"]:
            tag = {"owned": "✔", "probable": "?", "missing": "✘", "unclear": "…"}[c["status"]]
            extra = f" (= {c['owned_as']})" if c["status"] == "probable" else ""
            lines.append(f"- {tag} {c['name']}{extra} — {c.get('role', '')}")
        lines.append("")
    (rd / "feasibility.json").write_text(json.dumps(out, indent=1))
    (rd / "feasibility.md").write_text("\n".join(lines))
    print(f"feasibility: {len(out)} teams -> {rd / 'feasibility.md'}")


if __name__ == "__main__":
    args = sys.argv[1:]
    date = args[0] if args else dt.date.today().isoformat()
    main(date, args[1:])
