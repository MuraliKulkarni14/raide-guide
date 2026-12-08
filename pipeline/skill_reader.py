"""Skill reader: skill-book status per champion from a recording of the Tavern's "Upgrade Skills" screen.

The screen shows the selected champion's short name (e.g. "Ezio", "Teox") in a plate at the top centre and one
"Lvl. a/b" label per skill. a < b means the skill still takes books. Tesseract OCR reads both; a reading counts
only if MIN_FRAMES frames agree. Calibrated on 1600x720.

Usage: python3 pipeline/skill_reader.py VIDEO
Writes data/account-snapshots/<date>-skills.json and -skills.md (books still needed per champion).
"""
import collections
import csv
import datetime as dt
import difflib
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

from PIL import Image

from common import ROOT

SNAP = ROOT / "data" / "account-snapshots"
FPS = 2
MIN_FRAMES = 2


def ocr(im, box, psm=7, thresh=150):
    g = im.crop(box).convert("L").point(lambda v: 0 if v > thresh else 255)
    g = g.resize((g.width * 3, g.height * 3))
    with tempfile.NamedTemporaryFile(suffix=".png") as f:
        g.save(f.name)
        return subprocess.run(["tesseract", f.name, "-", "--psm", str(psm)], capture_output=True, text=True).stdout.strip()


def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", s.lower().replace("'", "").replace("’", "")).strip()


SHORT = {"the lion": "The Cowardly Lion", "tin man": "The Tin Woodman"}  # Tavern nicknames


def match(short, names):
    """Short Tavern name -> roster name: nickname, exact, then a whole word of the full name, then fuzzy."""
    n = norm(short)
    if n in SHORT and SHORT[n] in names:
        return SHORT[n]
    if not n or len(n) < 3:
        return None
    full = {norm(x): x for x in names}
    if n in full:
        return full[n]
    hits = [x for k, x in full.items() if n in k.split() or k.startswith(n + " ")]
    if len(hits) == 1:
        return hits[0]
    close = difflib.get_close_matches(n, list(full), 1, 0.85)
    if close:
        return full[close[0]]
    words = {w: x for k, x in full.items() for w in k.split() if len(w) > 3}
    close = difflib.get_close_matches(n, list(words), 1, 0.85)
    return words[close[0]] if close else None


def main(video):
    with open(ROOT / "data" / "roster.csv", newline="") as f:
        names = [r["Name"] for r in csv.DictReader(f)]
    tmp = pathlib.Path(tempfile.mkdtemp())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-vf", f"fps={FPS},scale=1600:720",
                    str(tmp / "%05d.png")], check=True)
    seen = collections.defaultdict(collections.Counter)
    raw_names = collections.Counter()
    for f in sorted(tmp.glob("*.png")):
        im = Image.open(f).convert("RGB")
        if "Upgrade Skills" not in ocr(im, (700, 615, 1070, 655)):
            continue
        name = ocr(im, (800, 70, 1020, 105), thresh=170).split("\n")[0]
        skills = re.findall(r"(\d)\s*/\s*(\d)", ocr(im, (600, 490, 1180, 525), psm=6, thresh=170))
        if not name or not skills:
            continue
        raw_names[name] += 1
        seen[name][tuple((int(a), int(b)) for a, b in skills if int(a) <= int(b))] += 1
    shutil.rmtree(tmp)
    out, unmatched = {}, []
    for short, readings in seen.items():
        sk, n = readings.most_common(1)[0]
        if n < MIN_FRAMES or not sk:
            continue
        full = match(short, names)
        if not full:
            unmatched.append({"read": short, "skills": sk})
            continue
        if full in out and out[full]["frames"] >= n:
            continue
        need = sum(b - a for a, b in sk)
        out[full] = {"short": short, "skills": [f"{a}/{b}" for a, b in sk], "books_needed": need, "frames": n}
    today = dt.date.today().isoformat()
    SNAP.mkdir(parents=True, exist_ok=True)
    (SNAP / f"{today}-skills.json").write_text(json.dumps({"source": pathlib.Path(video).name, "champions": out,
                                                           "unmatched": unmatched}, indent=1, ensure_ascii=False) + "\n")
    md = [f"# Skill books — {today}", "", f"Source: {pathlib.Path(video).name} · {len(out)} champions read", "",
          "| Champion | Skills (level/max) | Books still needed |", "|---|---|---|"]
    for n, c in sorted(out.items(), key=lambda kv: (-kv[1]["books_needed"], kv[0])):
        md.append(f"| {n} | {' · '.join(c['skills'])} | {c['books_needed'] or 'maxed'} |")
    if unmatched:
        md += ["", "## Names not matched", *[f"- {u['read']}: {u['skills']}" for u in unmatched]]
    (SNAP / f"{today}-skills.md").write_text("\n".join(md) + "\n")
    print(f"skill_reader: {len(out)} champions, {len(unmatched)} unmatched")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(sys.argv[1])
