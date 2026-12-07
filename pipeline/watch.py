"""Watch: send the top candidate videos to Gemini, which processes the video itself
(frames + audio) and returns the teams shown, as strict JSON.

Usage: python3 pipeline/watch.py YYYY-MM-DD
Reads runs/<date>/candidates.json, writes runs/<date>/extractions.json.
Each video is watched once ever: results are cached in pipeline/cache/watched/<id>.json.
"""
import datetime as dt
import json
import re
import sys

from common import CONFIG, PIPE, http_json, run_dir

API = "https://generativelanguage.googleapis.com/v1beta"
CACHE = PIPE / "cache" / "watched"

PROMPT = """You are extracting Raid: Shadow Legends team information from this video for a player who
will check every name against their own roster. Accuracy matters more than completeness.

Title: {title}
Channel: {channel}
Description (may list the team): {description}

Report every team the video actually USES in a battle (not champions merely mentioned).
For each team give: game mode, difficulty/stage, and each champion's exact in-game name as shown
on screen or in the description, the role it plays (e.g. "Decrease DEF", "cleanse", "Provoke",
"Unkillable", "ally attack", "damage"), and any build notes shown (speed, accuracy, sets, masteries, relics).
Give the timestamp (mm:ss) where the team is clearly visible. If a name is not legible, write "unclear"
instead of guessing. Set confidence to high only when the team is shown clearly on screen."""

SCHEMA = {
    "type": "OBJECT",
    "properties": {
        "summary": {"type": "STRING"},
        "teams": {"type": "ARRAY", "items": {"type": "OBJECT", "properties": {
            "mode": {"type": "STRING", "description": "hydra | demon_lord | chimera | faction_wars | arena | dungeon | other"},
            "difficulty": {"type": "STRING"},
            "faction_crypt": {"type": "STRING"},
            "timestamp": {"type": "STRING"},
            "champions": {"type": "ARRAY", "items": {"type": "OBJECT", "properties": {
                "name": {"type": "STRING"},
                "role": {"type": "STRING"},
                "build_notes": {"type": "STRING"}},
                "required": ["name", "role"]}},
            "strategy": {"type": "STRING"},
            "result": {"type": "STRING"},
            "confidence": {"type": "STRING", "enum": ["high", "medium", "low"]}},
            "required": ["mode", "champions", "confidence"]}},
        "unclear": {"type": "ARRAY", "items": {"type": "STRING"}},
    },
    "required": ["teams"],
}


def pick_model():
    want = CONFIG.get("gemini_model", "auto")
    if want != "auto":
        return want
    models = http_json(f"{API}/models?pageSize=200", "GEMINI_API_KEY").get("models", [])
    best = None
    for m in models:
        name = m["name"].split("/")[-1]
        if "generateContent" not in m.get("supportedGenerationMethods", []):
            continue
        if not re.fullmatch(r"gemini-(\d+(?:\.\d+)?)-flash", name):
            continue  # stable Flash models only: no -lite, -preview, -exp, tts, image
        ver = float(re.match(r"gemini-(\d+(?:\.\d+)?)", name).group(1))
        if best is None or ver > best[0]:
            best = (ver, name)
    if not best:
        raise RuntimeError("no stable gemini-*-flash model found; set gemini_model in config.json")
    return best[1]


def select(cands):
    per_mode = {}
    chosen = []
    for c in cands:  # already ranked by scout
        if (CACHE / f"{c['video_id']}.json").exists():
            continue
        modes = {t.split(":")[0] for t in c["tags"]}
        mode = next((m for m in CONFIG["modes"] if m in modes), "champion")
        if per_mode.get(mode, 0) >= CONFIG["videos_to_watch_per_mode"]:
            continue
        per_mode[mode] = per_mode.get(mode, 0) + 1
        chosen.append(c)
        if len(chosen) >= CONFIG["max_videos_to_watch_total"]:
            break
    return chosen


def watch(model, c):
    body = {
        "contents": [{"parts": [
            {"file_data": {"file_uri": c["url"]}},
            {"text": PROMPT.format(title=c["title"], channel=c["channel"], description=c["description"][:4000])},
        ]}],
        "generationConfig": {
            "responseMimeType": "application/json",
            "responseSchema": SCHEMA,
            "mediaResolution": CONFIG.get("gemini_media_resolution", "MEDIA_RESOLUTION_LOW"),
            "temperature": 0,
        },
    }
    r = http_json(f"{API}/models/{model}:generateContent", "GEMINI_API_KEY", body, timeout=600)
    text = "".join(p.get("text", "") for p in r["candidates"][0]["content"]["parts"])
    out = json.loads(text)
    out["usage"] = r.get("usageMetadata", {})
    return out


def main(date):
    rd = run_dir(date)
    cands = json.loads((rd / "candidates.json").read_text())
    CACHE.mkdir(parents=True, exist_ok=True)
    model = pick_model()
    chosen = select(cands)
    print(f"watch: model {model}, {len(chosen)} new videos")
    results = []
    for c in chosen:
        try:
            ext = watch(model, c)
        except Exception as e:  # one bad video must not sink the run
            print(f"  FAILED {c['video_id']} {c['title'][:60]}: {e}")
            continue
        rec = {k: c[k] for k in ("video_id", "url", "title", "channel", "published", "age_days", "views", "tags")}
        rec.update(model=model, watched_on=date, extraction=ext)
        (CACHE / f"{c['video_id']}.json").write_text(json.dumps(rec, indent=1))
        results.append(rec)
        print(f"  ok {c['video_id']} {len(ext.get('teams', []))} team(s)  {c['title'][:60]}")
    (rd / "extractions.json").write_text(json.dumps(results, indent=1))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else dt.date.today().isoformat())
