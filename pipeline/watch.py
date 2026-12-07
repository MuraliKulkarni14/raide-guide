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
import time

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


def model_candidates():
    """Stable Flash models, newest first. On the free tier some models have no quota
    (429 with limit 0); watch() then falls back to the next one."""
    want = CONFIG.get("gemini_model", "auto")
    if want != "auto":
        return [want]
    models = http_json(f"{API}/models?pageSize=200", "GEMINI_API_KEY").get("models", [])
    found = []
    for m in models:
        name = m["name"].split("/")[-1]
        if "generateContent" not in m.get("supportedGenerationMethods", []):
            continue
        if not re.fullmatch(r"gemini-(\d+(?:\.\d+)?)-flash", name):
            continue  # stable Flash models only: no -lite, -preview, -exp, tts, image
        found.append((float(re.match(r"gemini-(\d+(?:\.\d+)?)", name).group(1)), name))
    if not found:
        raise RuntimeError("no stable gemini-*-flash model found; set gemini_model in config.json")
    return [n for _, n in sorted(found, reverse=True)]


class QuotaExhausted(Exception):
    pass


class ModelBusy(Exception):
    """503 overload, or 404 (model retired for new users): try the next one."""


PRIORITY = ("hydra", "demon_lord", "chimera", "faction_wars")


def select(cands):
    """Priority modes (Hydra, Demon Lord, Chimera, Faction Wars) get their slots first;
    champion-query videos only fill what is left."""
    fresh = [c for c in cands if not (CACHE / f"{c['video_id']}.json").exists()]

    def mode_of(c):
        tags = {t.split(":")[0] for t in c["tags"]}
        return next((m for m in PRIORITY if m in tags), next((m for m in CONFIG["modes"] if m in tags), "champion"))

    per_mode, chosen = {}, []
    cap, total = CONFIG["videos_to_watch_per_mode"], CONFIG["max_videos_to_watch_total"]
    for pass_modes in (PRIORITY, None):  # pass 1: priority modes only; pass 2: everything else
        for c in fresh:  # already ranked by scout
            if len(chosen) >= total or c in chosen:
                continue
            mode = mode_of(c)
            if pass_modes and mode not in pass_modes:
                continue
            if per_mode.get(mode, 0) >= cap:
                continue
            per_mode[mode] = per_mode.get(mode, 0) + 1
            chosen.append(c)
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
    for attempt in range(2):
        try:
            r = http_json(f"{API}/models/{model}:generateContent", "GEMINI_API_KEY", body, timeout=600)
            break
        except RuntimeError as e:
            msg = str(e)
            if "HTTP 404" in msg:
                raise ModelBusy(msg) from None  # retired / unavailable model
            if "HTTP 503" in msg:
                if attempt == 1:
                    raise ModelBusy(msg) from None
                time.sleep(20)
                continue
            if "HTTP 429" not in msg:
                raise
            if "limit: 0" in msg or "PerDay" in msg or attempt == 1:
                raise QuotaExhausted(msg) from None
            time.sleep(65)  # per-minute free-tier limit: wait it out once
    text = "".join(p.get("text", "") for p in r["candidates"][0]["content"]["parts"])
    out = json.loads(text)
    out["usage"] = r.get("usageMetadata", {})
    return out


def main(date):
    rd = run_dir(date)
    cands = json.loads((rd / "candidates.json").read_text())
    CACHE.mkdir(parents=True, exist_ok=True)
    all_models = model_candidates()
    models = list(all_models)
    model = models.pop(0)
    cycles = 0
    chosen = select(cands)
    print(f"watch: model {model}, {len(chosen)} new videos (free tier only: {CONFIG.get('free_tier_only', True)})")
    results = []
    for n, c in enumerate(chosen):
        if n:
            time.sleep(CONFIG.get("gemini_seconds_between_calls", 30))
        while True:
            try:
                ext = watch(model, c)
                break
            except ModelBusy:
                if models:
                    model = models.pop(0)
                    print(f"  model overloaded, trying {model}")
                    continue
                if cycles < 1:  # every model busy: wait, then try the list once more
                    cycles += 1
                    models = list(all_models)
                    model = models.pop(0)
                    print(f"  every model busy, waiting 120s and retrying with {model}")
                    time.sleep(120)
                    continue
                print(f"  FAILED {c['video_id']}: every model overloaded")
                ext = False
                break
            except QuotaExhausted as e:
                if models and "limit: 0" in str(e):
                    model = models.pop(0)
                    print(f"  no free quota on that model, trying {model}")
                    continue
                print(f"  free-tier quota used up, stopping after {len(results)} videos: {str(e)[:120]}")
                ext = None
                break
            except Exception as e:  # one bad video must not sink the run
                print(f"  FAILED {c['video_id']} {c['title'][:60]}: {e}")
                ext = False
                break
        if ext is None:
            break
        if ext is False:
            continue
        rec = {k: c[k] for k in ("video_id", "url", "title", "channel", "published", "age_days", "views", "tags")}
        rec.update(model=model, watched_on=date, extraction=ext)
        (CACHE / f"{c['video_id']}.json").write_text(json.dumps(rec, indent=1))
        results.append(rec)
        print(f"  ok {c['video_id']} {len(ext.get('teams', []))} team(s)  {c['title'][:60]}")
    (rd / "extractions.json").write_text(json.dumps(results, indent=1))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else dt.date.today().isoformat())
