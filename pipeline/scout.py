"""Scout: find recent Raid videos per priority mode with the YouTube Data API v3.

Usage: python3 pipeline/scout.py YYYY-MM-DD
Writes pipeline/runs/<date>/candidates.json (ranked, de-duplicated, with full descriptions).
Quota: each search costs 100 units (daily free quota 10,000); videos.list costs 1 per call.
"""
import datetime as dt
import json
import math
import re
import sys
import urllib.parse

from common import CONFIG, http_json, run_dir

API = "https://www.googleapis.com/youtube/v3"


def iso_seconds(d):
    m = re.fullmatch(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", d or "")
    if not m:
        return 0
    dd, h, mi, s = (int(x or 0) for x in m.groups())
    return dd * 86400 + h * 3600 + mi * 60 + s


def search(q, after):
    params = {
        "part": "snippet", "q": q, "type": "video", "order": "relevance",
        "publishedAfter": after, "maxResults": CONFIG["results_per_query"],
        "relevanceLanguage": "en",
    }
    r = http_json(f"{API}/search?" + urllib.parse.urlencode(params), "YOUTUBE_API_KEY")
    return [i["id"]["videoId"] for i in r.get("items", [])]


def details(ids):
    out = {}
    for i in range(0, len(ids), 50):
        params = {"part": "snippet,contentDetails,statistics", "id": ",".join(ids[i:i + 50])}
        r = http_json(f"{API}/videos?" + urllib.parse.urlencode(params), "YOUTUBE_API_KEY")
        for v in r.get("items", []):
            sn = v["snippet"]
            out[v["id"]] = {
                "video_id": v["id"],
                "url": f"https://www.youtube.com/watch?v={v['id']}",
                "title": sn["title"],
                "channel": sn["channelTitle"],
                "published": sn["publishedAt"],
                "description": sn.get("description", ""),
                "duration_s": iso_seconds(v["contentDetails"].get("duration")),
                "views": int(v.get("statistics", {}).get("viewCount", 0)),
            }
    return out


def main(date):
    now = dt.datetime.fromisoformat(date).replace(tzinfo=dt.timezone.utc)
    after = (now - dt.timedelta(days=CONFIG["max_age_days"])).strftime("%Y-%m-%dT%H:%M:%SZ")
    hits = {}  # video_id -> set of tags (mode or champion query)
    queries = [(m, q) for m, qs in CONFIG["modes"].items() for q in qs]
    queries += [("champion:" + q, q + " raid shadow legends" if "raid" not in q.lower() else q)
                for q in CONFIG["champion_queries"]]
    for tag, q in queries:
        for vid in search(q, after):
            hits.setdefault(vid, set()).add(tag)
    info = details(list(hits))
    cands = []
    for vid, v in info.items():
        if v["duration_s"] < CONFIG["min_duration_seconds"]:
            continue  # drops Shorts and clips
        if v["duration_s"] > CONFIG.get("max_duration_seconds", 2400):
            continue  # long streams blow the Gemini free-tier token-per-minute limit
        text = (v["title"] + " " + v["description"]).lower()
        if "raid" not in text and "rsl" not in text:
            continue
        age_days = max((now - dt.datetime.fromisoformat(v["published"].replace("Z", "+00:00"))).days, 0)
        v["age_days"] = age_days
        v["tags"] = sorted(hits[vid])
        v["score"] = round(math.log10(v["views"] + 10) * 2 - age_days / 10 + len(v["tags"]) * 0.5, 2)
        cands.append(v)
    cands.sort(key=lambda c: -c["score"])
    out = run_dir(date) / "candidates.json"
    out.write_text(json.dumps(cands, indent=1))
    print(f"scout: {len(queries)} queries, {len(info)} videos, {len(cands)} candidates -> {out}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else dt.date.today().isoformat())
