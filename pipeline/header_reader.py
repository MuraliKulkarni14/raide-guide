"""Header reader: exact awakening/rank/level from a recording of the champion collection.

In the collection screen the header shows the selected champion as "<Name> Lvl. <n>" followed by its stars:
  red star = awakening level · pink star = ascension · gold star = plain rank.
Gemini reads names well but miscounts star colours (it reported awakening 0 for everyone on 2026-12-07),
so this script reads the header itself: ffmpeg frames -> Tesseract OCR for the name -> pixel colours for the stars.

Usage: python3 pipeline/header_reader.py VIDEO [--apply]
Writes data/account-snapshots/<date>-collection.json and -collection.md; with --apply, fills the Awakening
column of data/roster.csv/.json from each champion's highest-level copy. Needs ffmpeg and tesseract-ocr
(the script installs tesseract with apt if missing).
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
FPS = 6          # headers can change every 0.5 s while the user taps through the grid
MIN_FRAMES = 2   # a reading counts only if this many frames agree on name AND stars


def colour(p):
    r, g, b = p
    if r > 180 and g < 90 and b < 90:
        return "R"
    if r > 180 and b > 150 and g < 140:
        return "P"
    if r > 180 and g > 150 and b < 100:
        return "Y"
    return None


def stars(im):
    """Star colours left to right, from the evenly spaced run of star blobs right of the name."""
    cols = {}
    for x in range(int(im.width * 0.35), int(im.width * 0.875)):
        for y in range(int(im.height * 0.4), int(im.height * 0.71)):
            c = colour(im.getpixel((x, y)))
            if c:
                cols.setdefault(x, []).append(c)
    blobs, cur = [], None
    for x in sorted(cols):
        if cur and x - cur["x1"] <= 1:
            cur["x1"] = x
            cur["c"] += cols[x]
        else:
            cur = {"x0": x, "x1": x, "c": list(cols[x])}
            blobs.append(cur)
    blobs = [b for b in blobs if 5 <= b["x1"] - b["x0"] <= 30]
    if not blobs:
        return None
    run = [blobs[-1]]
    for b in reversed(blobs[:-1]):
        if 15 <= run[-1]["x0"] - b["x0"] <= 40:
            run.append(b)
        else:
            break
    return "".join(max(set(b["c"]), key=b["c"].count) for b in reversed(run))


def ocr(im):
    g = im.convert("L").crop((int(im.width * 0.325), 0, int(im.width * 0.8125), im.height))
    g = g.point(lambda v: 0 if v > 170 else 255).resize((g.width * 3, g.height * 3))
    with tempfile.NamedTemporaryFile(suffix=".png") as f:
        g.save(f.name)
        return subprocess.run(["tesseract", f.name, "-", "--psm", "7"], capture_output=True, text=True).stdout.strip()


def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", s.lower().replace("'", "").replace("’", "")).strip()


def main(video, apply):
    if not shutil.which("tesseract"):
        subprocess.run(["apt-get", "install", "-y", "-q", "tesseract-ocr"], check=False, capture_output=True)
    tmp = pathlib.Path(tempfile.mkdtemp())
    w = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width",
                            "-of", "csv=p=0", video], capture_output=True, text=True).stdout.strip() or 1600)
    h = round(w * 45 / 1600)  # header band height scales with width (calibrated on 1600x720)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-vf", f"fps={FPS},crop={w}:{h}:0:0",
                    str(tmp / "%05d.png")], check=True)
    segs = []
    for f in sorted(tmp.glob("*.png")):
        im = Image.open(f).convert("RGB")
        if im.width != 1600:
            im = im.resize((1600, 45))
        m = re.match(r"(.+?)\s*Lv[l1I]\.?\s*(\d+)", ocr(im))
        key = (m.group(1).strip(), int(m.group(2))) if m else None
        s = stars(im)
        if segs and segs[-1]["key"] == key:
            segs[-1]["stars"].append(s)
        else:
            segs.append({"key": key, "t": round((int(f.stem) - 1) / FPS, 2), "stars": [s]})
    shutil.rmtree(tmp)

    with open(ROOT / "data" / "roster.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    names = {norm(r["Name"]): r["Name"] for r in rows}
    read, unmatched = collections.defaultdict(dict), []
    for s in segs:
        st = [x for x in s["stars"] if x]
        if not s["key"] or not st:
            continue
        # longest run of consecutive identical star readings inside the segment (skips transition frames)
        best, run = (None, 0), (None, 0)
        for x in s["stars"]:
            run = (x, run[1] + 1) if x and x == run[0] else (x, 1 if x else 0)
            if run[1] > best[1]:
                best = run
        seq, agree = best
        if not seq:
            continue
        nm, lvl = s["key"]
        close = difflib.get_close_matches(norm(nm), list(names), 1, 0.8)
        if not close:
            if agree < MIN_FRAMES:
                continue
            unmatched.append({"name": nm, "level": lvl, "stars": seq, "t": s["t"]})
            continue
        k = (lvl, seq)
        if agree < MIN_FRAMES:
            unsure = read[names[close[0]]].setdefault(("unsure", lvl), {"level": lvl, "rank": len(seq), "awakening": None,
                                                                          "ascension": None, "stars": seq, "frames": agree,
                                                                          "t": s["t"], "uncertain": True})
            continue
        if k not in read[names[close[0]]] or agree > read[names[close[0]]][k]["frames"]:
            read[names[close[0]]][k] = {"level": lvl, "rank": len(seq), "awakening": seq.count("R"),
                                         "ascension": seq.count("R") + seq.count("P"), "stars": seq,
                                         "frames": agree, "t": s["t"]}
    champs = {}
    for n, v in read.items():
        sure = [c for c in v.values() if not c.get("uncertain")]
        # an uncertain reading is kept only for a level no certain reading covers
        extra = [c for c in v.values() if c.get("uncertain") and c["level"] not in {x["level"] for x in sure}]
        champs[n] = sorted(sure, key=lambda c: (-c["level"], -c["awakening"])) + sorted(extra, key=lambda c: -c["level"])
    today = dt.date.today().isoformat()
    SNAP.mkdir(parents=True, exist_ok=True)
    snap = {"source": pathlib.Path(video).name, "method": "header OCR + star colours",
            "legend": "red star = awakening, pink = ascension, gold = rank; copies sorted by level, first = main copy",
            "champions": champs, "unmatched": unmatched}
    (SNAP / f"{today}-collection.json").write_text(json.dumps(snap, indent=1, ensure_ascii=False) + "\n")

    changes = []
    for r in rows:
        c = champs.get(r["Name"])
        if c and c[0]["awakening"] is not None and str(c[0]["awakening"]) != (r.get("Awakening") or ""):
            changes.append(f"- {r['Name']}: {r.get('Awakening') or 'unrecorded'} → {c[0]['awakening']}")
            r["Awakening"] = str(c[0]["awakening"])
    md = [f"# Collection read — {today}", "", f"Source: {snap['source']} · {len(champs)}/{len(rows)} roster champions read · "
          f"{len(unmatched)} names not in the roster", "",
          "| Champion | Awakening | Rank | Level | Stars | Other copies |", "|---|---|---|---|---|---|"]
    for n, c in sorted(champs.items(), key=lambda kv: (-(kv[1][0]["awakening"] if kv[1][0]["awakening"] is not None else -1), -kv[1][0]["level"], kv[0])):
        m = c[0]
        aw = m["awakening"] if m["awakening"] is not None else "? (1 frame)"
        md.append(f"| {n} | {aw} | {m['rank']} | {m['level']} | {m['stars']} | "
                  + ", ".join(f"lvl {x['level']} {x['stars']}" for x in c[1:]) + " |")
    if unmatched:
        md += ["", "## Not in the roster (new pull or misread)"] + [f"- {u['name']} lvl {u['level']} {u['stars']} at {u['t']}s" for u in unmatched]
    missing = [r["Name"] for r in rows if r["Name"] not in champs]
    if missing:
        md += ["", "## Roster champions not seen in this recording", ", ".join(missing)]
    (SNAP / f"{today}-collection.md").write_text("\n".join(md) + "\n")
    if apply and changes:
        with open(ROOT / "data" / "roster.csv", "w", newline="") as f:
            wr = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            wr.writeheader()
            wr.writerows(rows)
        js = json.loads((ROOT / "data" / "roster.json").read_text())
        for e in js:
            c = champs.get(e["name"])
            if c and c[0]["awakening"] is not None:
                e["awakening"] = c[0]["awakening"]
        (ROOT / "data" / "roster.json").write_text(json.dumps(js, indent=1, ensure_ascii=False) + "\n")
    print(f"header_reader: {len(champs)} champions read, {len(changes)} awakening change(s)"
          + (" applied" if apply else " (not applied; add --apply)") + f", {len(unmatched)} unmatched")


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--apply"]
    if not args:
        sys.exit(__doc__)
    main(args[0], "--apply" in sys.argv)
