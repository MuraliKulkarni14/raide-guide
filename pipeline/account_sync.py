"""Account sync: read Raid screen recordings / screenshots with Gemini and merge what they show
into the repo (roster, awakening, relics, progress). Free tier only, like the rest of the pipeline.

Usage:
  python3 pipeline/account_sync.py FILE [FILE ...]          # videos (mp4/mov/webm) or images (png/jpg)
  python3 pipeline/account_sync.py raid-2027-01-01.zip      # pictures from tools/raid-capture
  python3 pipeline/account_sync.py --dry-run FILE ...       # extract + show the diff, change nothing

Where files come from: anything the user attaches in the Claude app lands in the session; the weekly
run can also pull new files from the Google Drive folder "Raid Recording" (see pipeline/RUNBOOK.md).

Writes: data/account-snapshots/<date>-<n>.json (raw extraction), data/account-snapshots/<date>-diff.md,
and, unless --dry-run, updates data/roster.csv/.json (new champions, Awakening) and plan/account-state.md.
"""
import csv
import datetime as dt
import difflib
import json
import mimetypes
import pathlib
import re
import sys
import time
import urllib.request
import zipfile
from concurrent.futures import ThreadPoolExecutor

from common import CONFIG, ROOT, google_key, http_json

API = "https://generativelanguage.googleapis.com"
SNAP = ROOT / "data" / "account-snapshots"

PROMPT = """These are screen recordings or screenshots of ONE player's Raid: Shadow Legends account.
Extract what is visible. Never invent: a value that is not shown or not legible is left out, but every value that IS
shown (as stars, icons, numbers or text such as "Awakening: 3 / 6" or "Level 60") must be filled in.

champions: one entry per champion card or champion detail screen you can read. Name exactly as shown.
  rank = number of filled rank stars (1-6). level = number shown. awakening = number of awakening stars/levels
  shown (0-6) if the awakening indicator is visible. empowerment = +N if shown. Note duplicates as separate entries
  only if two different cards are clearly visible at the same time.
relics: relic name and which champion holds it, if a screen shows it.
faction_wars: crypt name and stars (x/63) per crypt, if the Faction Wars map is shown.
other: any other account progress clearly shown (Hydra/Chimera/Demon Lord difficulty or damage, Doom Tower floor,
  arena tier, currencies, soul collection). Short "label: value" strings.
screens: list the kinds of screens you saw (e.g. "champion collection grid", "champion detail", "faction wars map")."""

SCHEMA = {
    "type": "OBJECT",
    "properties": {
        "screens": {"type": "ARRAY", "items": {"type": "STRING"}},
        "champions": {"type": "ARRAY", "items": {"type": "OBJECT", "properties": {
            "name": {"type": "STRING"}, "rarity": {"type": "STRING"}, "rank": {"type": "INTEGER"},
            "level": {"type": "INTEGER"}, "awakening": {"type": "INTEGER"}, "empowerment": {"type": "INTEGER"},
            "seen_at": {"type": "STRING", "description": "mm:ss in a video, or the image file name"}},
            "propertyOrdering": ["name", "rarity", "rank", "level", "awakening", "empowerment", "seen_at"],
            "required": ["name"]}},
        "relics": {"type": "ARRAY", "items": {"type": "OBJECT", "properties": {
            "relic": {"type": "STRING"}, "holder": {"type": "STRING"}}, "required": ["relic"]}},
        "faction_wars": {"type": "ARRAY", "items": {"type": "OBJECT", "properties": {
            "crypt": {"type": "STRING"}, "stars": {"type": "INTEGER"}}, "required": ["crypt", "stars"]}},
        "other": {"type": "ARRAY", "items": {"type": "STRING"}},
        "unclear": {"type": "ARRAY", "items": {"type": "STRING"}},
    },
    "required": ["champions"],
}


def from_drive(link):
    """Download a Drive file shared as 'Anyone with the link'. Private files return Google's sign-in page."""
    m = re.search(r"(?:/d/|id=)([A-Za-z0-9_-]{20,})", link)
    if not m:
        return link
    fid = m.group(1)
    dest = SNAP / "incoming" / f"{fid}.bin"
    dest.parent.mkdir(parents=True, exist_ok=True)
    url = f"https://drive.usercontent.google.com/download?id={fid}&export=download&confirm=t"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=1800) as r:
        ctype = r.headers.get("Content-Type", "")
        if "text/html" in ctype:
            raise RuntimeError("Drive returned a web page, not the file: set the file's General access to "
                               "'Anyone with the link' (Viewer), then run again.")
        name = re.search(r'filename="?([^";]+)', r.headers.get("Content-Disposition", "")) 
        dest = dest.with_name(f"{fid}-{name.group(1) if name else 'file'}")
        with open(dest, "wb") as f:
            while chunk := r.read(1 << 20):
                f.write(chunk)
    print(f"account_sync: downloaded {dest.name} ({dest.stat().st_size // 1_000_000} MB)")
    return str(dest)


def unzip(path):
    """Pictures inside a raid-capture zip, in order. Only plain .jpg/.png names are taken out."""
    path = pathlib.Path(path)
    if not zipfile.is_zipfile(path):
        return [str(path)]
    dest = SNAP / "incoming" / path.stem
    dest.mkdir(parents=True, exist_ok=True)
    out = []
    with zipfile.ZipFile(path) as z:
        for i in sorted(z.infolist(), key=lambda i: i.filename):
            name = pathlib.PurePosixPath(i.filename.replace("\\", "/")).name
            if re.fullmatch(r"[\w-]+\.(jpe?g|png)", name, re.I) and i.file_size < 20_000_000:
                (dest / name).write_bytes(z.read(i))
                out.append(str(dest / name))
    if not out:
        raise RuntimeError(f"{path.name}: no pictures inside")
    return out


def extract_all(files):
    """Many pictures go in batches of 50, to stay under the free tier's tokens per minute."""
    total = {}
    batches = [files[i:i + 50] for i in range(0, len(files), 50)]
    for n, batch in enumerate(batches):
        if n:
            time.sleep(61)
        with ThreadPoolExecutor(4) as pool:
            part = extract(list(pool.map(upload, batch)))
        print(f"account_sync: read batch {n + 1} of {len(batches)}", flush=True)
        for k, v in part.items():
            if isinstance(v, list):
                total[k] = total.get(k, []) + [x for x in v if x not in total.get(k, [])]
            elif k == "usage":
                total.setdefault("usage", []).append(v)
            else:
                total[k] = v
    return total


def upload(path):
    """Gemini File API, resumable upload. Files are deleted by Google after 48 h."""
    path = pathlib.Path(path)
    mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    size = path.stat().st_size
    key = google_key("GEMINI_API_KEY")
    start = urllib.request.Request(
        f"{API}/upload/v1beta/files", method="POST",
        data=json.dumps({"file": {"display_name": path.name}}).encode(),
        headers={"x-goog-api-key": key, "Content-Type": "application/json",
                 "X-Goog-Upload-Protocol": "resumable", "X-Goog-Upload-Command": "start",
                 "X-Goog-Upload-Header-Content-Length": str(size), "X-Goog-Upload-Header-Content-Type": mime})
    with urllib.request.urlopen(start, timeout=120) as r:
        url = r.headers["X-Goog-Upload-URL"]
    put = urllib.request.Request(url, method="POST", data=path.read_bytes(), headers={
        "x-goog-api-key": key, "Content-Length": str(size),
        "X-Goog-Upload-Offset": "0", "X-Goog-Upload-Command": "upload, finalize"})
    with urllib.request.urlopen(put, timeout=900) as r:
        f = json.loads(r.read())["file"]
    for _ in range(60):  # videos are processed before they can be used
        if f.get("state") == "ACTIVE":
            return f
        if f.get("state") == "FAILED":
            raise RuntimeError(f"Gemini could not process {path.name}")
        time.sleep(5)
        f = http_json(f"{API}/v1beta/{f['name']}", "GEMINI_API_KEY")
    raise RuntimeError(f"{path.name} still processing after 5 minutes")


def extract(files):
    from watch import model_candidates  # same free Flash models and fallback as the video watcher
    parts = [{"file_data": {"file_uri": f["uri"], "mime_type": f["mimeType"]}} for f in files]
    parts.append({"text": PROMPT})
    body = {"contents": [{"parts": parts}], "generationConfig": {
        "responseMimeType": "application/json", "responseSchema": SCHEMA, "temperature": 0,
        "mediaResolution": "MEDIA_RESOLUTION_HIGH"}}  # small text on cards needs full resolution
    last = None
    for model in model_candidates():
        for attempt in range(2):
            try:
                r = http_json(f"{API}/v1beta/models/{model}:generateContent", "GEMINI_API_KEY", body, timeout=900)
                out = json.loads("".join(p.get("text", "") for p in r["candidates"][0]["content"]["parts"]))
                out["model"], out["usage"] = model, r.get("usageMetadata", {})
                return out
            except RuntimeError as e:
                last = e
                if "HTTP 503" in str(e) and attempt == 0:
                    time.sleep(20)
                    continue
                if "HTTP 429" in str(e) and "limit: 0" not in str(e) and attempt == 0:
                    time.sleep(65)
                    continue
                break  # 404 / limit 0 / still busy: next model
    raise RuntimeError(f"every Gemini model failed; last error: {last}")


def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", s.lower().replace("'", "").replace("’", "")).strip()


def merge(snap, dry):
    path = ROOT / "data" / "roster.csv"
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
    by = {norm(r["Name"]): r for r in rows}
    notes, new = [], []
    for c in snap.get("champions", []):
        n = norm(c["name"])
        r = by.get(n)
        if not r:
            close = difflib.get_close_matches(n, list(by), n=1, cutoff=0.88)
            r = by.get(close[0]) if close else None
        if not r:
            new.append(c)
            continue
        aw = c.get("awakening")
        if aw is not None and str(aw) != (r.get("Awakening") or ""):
            notes.append(f"- {r['Name']}: awakening {r.get('Awakening') or 'unrecorded'} → {aw}")
            r["Awakening"] = str(aw)
    for c in new:  # name not in the roster: a new pull (or a misread; the diff says so)
        notes.append(f"- **New:** {c['name']} ({c.get('rarity', 'rarity ?')}) — check the spelling, then it's added")
        rows.append({"Name": c["name"], "Rarity": c.get("rarity", ""), "Faction": "", "Copies": "1",
                     "Awakening": "" if c.get("awakening") is None else str(c["awakening"])})
    if not dry and notes:
        with open(path, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)
        js = [{"name": r["Name"], "rarity": r["Rarity"], "faction": r["Faction"], "copies": int(r["Copies"] or 1),
               "awakening": int(r["Awakening"]) if (r.get("Awakening") or "").isdigit() else None} for r in rows]
        (ROOT / "data" / "roster.json").write_text(json.dumps(js, indent=1, ensure_ascii=False) + "\n")
    return notes, new


def main(args):
    dry = "--dry-run" in args
    files = [a for a in args if a != "--dry-run"]
    if not files:
        sys.exit(__doc__)
    SNAP.mkdir(parents=True, exist_ok=True)
    today = dt.date.today().isoformat()
    SNAP.mkdir(parents=True, exist_ok=True)
    files = [from_drive(f) if "drive.google.com" in f or "drive.usercontent" in f else f for f in files]
    pictures = [p for f in files for p in unzip(f)]
    print(f"account_sync: {len(pictures)} file(s) to read")
    snap = extract_all(pictures)
    snap["source_files"] = [pathlib.Path(p).name for p in files]
    n = len(list(SNAP.glob(f"{today}-*.json"))) + 1
    (SNAP / f"{today}-{n}.json").write_text(json.dumps(snap, indent=1, ensure_ascii=False) + "\n")
    notes, new = merge(snap, dry)
    md = [f"# Account sync — {today} #{n}" + (" (dry run)" if dry else ""), "",
          f"Files: {', '.join(snap['source_files'])} · screens: {', '.join(snap.get('screens', [])) or '?'} · "
          f"{len(snap.get('champions', []))} champion readings", "", "## Roster changes"] + (notes or ["- none"])
    if snap.get("relics"):
        md += ["", "## Relics seen"] + [f"- {x['relic']}: {x.get('holder', '?')}" for x in snap["relics"]]
    if snap.get("faction_wars"):
        md += ["", "## Faction Wars stars"] + [f"- {x['crypt']}: {x['stars']}/63" for x in snap["faction_wars"]]
    if snap.get("other"):
        md += ["", "## Other progress"] + [f"- {x}" for x in snap["other"]]
    if snap.get("unclear"):
        md += ["", "## Not legible"] + [f"- {x}" for x in snap["unclear"]]
    out = SNAP / f"{today}-{n}-diff.md"
    out.write_text("\n".join(md) + "\n")
    print(f"account_sync: {len(notes)} roster change(s), {len(new)} new name(s) -> {out}")


if __name__ == "__main__":
    main(sys.argv[1:])
