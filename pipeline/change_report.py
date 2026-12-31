"""Change report: read a raid-capture zip, compare it with what we already know, and say what changed.
Also takes a HellHades "Live" share link or a saved .json of one: exact data, no Gemini call. If the account
hasn't been extracted again since the last --apply, it says so and stops.

Usage:
  python3 pipeline/change_report.py ZIP_OR_IMAGE_OR_DRIVE_LINK [...]          # report only, nothing saved
  python3 pipeline/change_report.py --apply --drive-id ID [...] ZIP [...]     # also save the new state
  python3 pipeline/change_report.py --from READINGS.json [--apply] [...]      # reuse readings, no Gemini call

Known state: data/account-latest.json (one entry per champion, plus Faction Wars stars and currencies).
Report-only runs write readings and report to data/account-snapshots/incoming/ (git-ignored).
--apply updates account-latest.json, roster.csv/.json (new champions, awakening) and writes
data/account-snapshots/changes/<date>-<n>.md. Suspicious readings are listed under "Check" and never saved.
"""
import argparse
import csv
import datetime as dt
import difflib
import json
import re
import time
from concurrent.futures import ThreadPoolExecutor

from account_sync import API, SNAP, from_drive, norm, unzip, upload
from common import ROOT, http_json
from hh_import import is_export, readings, share_key, shared
from watch import model_candidates

STATE = ROOT / "data" / "account-latest.json"
STATS = ["hp", "atk", "def", "spd", "c_rate", "c_dmg", "res", "acc"]
PROGRESS = ["account level", "silver", "gems", "mystery shards", "ancient shards", "void shards", "sacred shards",
            "primal shards", "prism shards", "fusion tokens", "classic arena tier", "classic arena points",
            "tag arena tier", "live arena tier", "doom tower floor", "champion slots used",
            "epic tomes", "legendary tomes", "mythical tomes"]
BATCH = 2
EMPTY = {"champions": [], "faction_wars": [], "progress": [], "results": [], "unread": []}

PROMPT = """These numbered pictures are screenshots of ONE player's own Raid: Shadow Legends account.
Return exactly one entry in "pictures" for EVERY picture, in order, even when little is legible.
Report only what is clearly legible in that picture. Use null for a field that isn't shown. Never guess, never write 0
for something you can't see, and never copy values from another picture.

picture = the number written before the picture.
screen = "champion" when the subject is one champion page (name and level in the header), "faction_wars_map",
  "battle_result", or "other".
tab = which champion tab is open: gear, relic, skills or masteries; none for other screens.
name = the champion's name exactly as in the header, without "Lvl.".
owned = false for an index, fusion, event, shop, enemy or another player's champion; true for the player's own,
  including one just summoned.
level, rank = number of stars in the header, awakening = number of RED stars in the header (pink or gold stars don't count).
power = the Power number.
hp, atk, def, spd, c_rate, c_dmg, res, acc = the Total Stats lines copied as text, both parts, such as "17,010 +33,546".
masteries_filled = coloured mastery icons of the 15 slots, only on the masteries tab (grey "+" slots are empty).
relic = only on the relic tab: the equipped relic's name, or "none" if the relic tab says no relic is equipped.
crypts = every crypt visible on the Faction Wars map with its stars out of 63.
progress = only these labels, expand K and M to full numbers: """ + ", ".join(PROGRESS) + """.
result = for battle_result: mode with difficulty or stage, outcome or damage, and the champions used.
Never report other players' names or chat."""

CRYPTS = {"lizard": "Lizardmen", "highel": "High Elves", "ogryn": "Ogryn Tribes", "sylvan": "Sylvan Watchers",
          "sacred": "Sacred Order", "dwar": "Dwarves", "skinw": "Skinwalkers", "barbar": "Barbarians",
          "banner": "Banner Lords", "orc": "Orcs", "shadowk": "Shadowkin", "knight": "Knights Revenant",
          "darkel": "Dark Elves", "undead": "Undead Hordes", "demon": "Demonspawn"}


def arr(props, need):
    return {"type": "ARRAY", "items": {"type": "OBJECT", "properties": props, "required": need}}


S, I = {"type": "STRING"}, {"type": "INTEGER"}
TABS = ["gear", "relic", "skills", "masteries", "none"]
SCHEMA = {"type": "OBJECT", "required": ["pictures"], "properties": {"pictures": arr({
    "picture": I, "screen": {"type": "STRING", "enum": ["champion", "faction_wars_map", "battle_result", "other"]},
    "tab": {"type": "STRING", "enum": TABS}, "name": S, "owned": {"type": "BOOLEAN"}, "level": I, "rank": I, "awakening": I, "power": I,
    **{s: S for s in STATS}, "masteries_filled": I, "relic": S,
    "crypts": arr({"crypt": S, "stars": I}, ["crypt", "stars"]),
    "progress": arr({"label": {"type": "STRING", "enum": PROGRESS}, "value": S}, ["label", "value"]),
    "result": {"type": "OBJECT", "properties": {"mode": S, "outcome": S, "champions": {"type": "ARRAY", "items": S}}},
}, ["picture", "screen"])}}
# Gemini leaves optional fields out even when they are on screen, so every field is required and may be null.
_item = SCHEMA["properties"]["pictures"]["items"]
_item["propertyOrdering"] = list(_item["properties"])
_item["required"] = list(_item["properties"])
for _k, _v in _item["properties"].items():
    if _k not in ("picture", "screen", "tab"):
        _item["properties"][_k] = {**_v, "nullable": True}


def total(text):
    """'17,010 +33,546' -> 50556. None unless both parts are there: half a stat would look like a big drop."""
    n = [int(x.replace(",", "")) for x in re.findall(r"\d[\d,]*", str(text))]
    return n[0] + n[1] if len(n) == 2 and n[0] else None


def flatten(rows):
    out = {"champions": [], "faction_wars": [], "progress": [], "results": []}
    for r in rows:
        p = r["picture"]
        if r["screen"] == "champion" and r.get("name"):
            c = {"picture": p, "name": r["name"], "view": "other" if r.get("owned") is False else "owned"}
            c.update({k: r[k] for k in ("level", "rank", "awakening", "power", "relic") if r.get(k) not in (None, "")})
            if r.get("tab") != "relic":
                c.pop("relic", None)
            if r.get("tab") == "masteries" and r.get("masteries_filled") is not None:
                c["masteries"] = r["masteries_filled"]
            st = {k: total(r[k]) for k in STATS if r.get(k)}
            if len(st) == 8 and None not in st.values():  # all eight lines or none
                c.update(st)
            out["champions"].append(c)
        out["faction_wars"] += [{"picture": p, **x} for x in r.get("crypts") or []]
        out["progress"] += [{"picture": p, **x} for x in r.get("progress") or []]
        if r["screen"] == "battle_result" and (r.get("result") or {}).get("mode"):
            x = r["result"]
            out["results"].append({"picture": p, "mode": x["mode"], "outcome": x.get("outcome") or "?",
                                   "champions": x.get("champions") or []})
    return out


def ask(batch, start):
    with ThreadPoolExecutor(4) as pool:
        files = list(pool.map(upload, batch))
    parts = []
    for n, f in enumerate(files):
        parts += [{"text": f"Picture {start + n}:"},
                  {"file_data": {"file_uri": f["uri"], "mime_type": f["mimeType"]}}]
    n = len(batch)  # without a fixed length Gemini stops after the first picture
    schema = {**SCHEMA, "properties": {"pictures": {**SCHEMA["properties"]["pictures"], "minItems": n, "maxItems": n}}}
    ask_for = f"{PROMPT}\nThere are {n} pictures, numbered {start} to {start + n - 1}: return exactly {n} entries."
    body = {"contents": [{"parts": parts + [{"text": ask_for}]}], "generationConfig": {
        "responseMimeType": "application/json", "responseSchema": schema, "temperature": 0,
        "mediaResolution": "MEDIA_RESOLUTION_HIGH"}}
    last = None
    models = model_candidates()
    for wait in (0, 20, 65):
        time.sleep(wait)
        for model in models:
            try:
                r = http_json(f"{API}/v1beta/models/{model}:generateContent", "GEMINI_API_KEY", body, timeout=60)
                return json.loads("".join(p.get("text", "") for p in r["candidates"][0]["content"]["parts"]))
            except (RuntimeError, KeyError, ValueError) as e:
                last = e
    raise RuntimeError(f"Gemini could not read pictures {start}-{start + len(batch) - 1}: {last}")


def read(pictures):
    out = {"champions": [], "faction_wars": [], "progress": [], "results": [], "unread": []}
    starts = range(0, len(pictures), BATCH)
    def one(i):
        try:
            return ask(pictures[i:i + BATCH], i + 1)["pictures"]
        except RuntimeError as e:
            print(f"change_report: {e}", flush=True)
            return []
    for g in range(0, len(starts), 4):  # four requests at a time; free tier: about ten a minute
        t = time.time()
        with ThreadPoolExecutor(4) as pool:
            for i, part in zip(starts[g:g + 4], pool.map(one, starts[g:g + 4])):
                want = set(range(i + 1, i + 1 + len(pictures[i:i + BATCH])))
                rows = [r for r in part if r["picture"] in want]
                out["unread"] += sorted(want - {r["picture"] for r in rows})
                for k, v in flatten(rows).items():
                    out[k] += v
        print(f"change_report: {min((g + 4) * BATCH, len(pictures))} of {len(pictures)} pictures done", flush=True)
        if g + 4 < len(starts):
            time.sleep(max(0, 26 - (time.time() - t)))
    return out


def combine(rows):
    """One champion from many pictures. The highest level is the main copy; the latest picture wins per field."""
    rows = sorted(rows, key=lambda r: r["picture"])
    level = max((r["level"] for r in rows if r.get("level")), default=None)
    out = {}
    for r in rows:
        if level and r.get("level") not in (None, level):
            continue
        out.update({k: v for k, v in r.items() if v not in (None, "") and k not in ("view", "name")})
    return out


def sane(c):
    lim = {"level": (1, 60), "rank": (1, 6), "awakening": (0, 6), "masteries": (0, 15), "spd": (60, 500),
           "hp": (3000, 250000), "atk": (300, 15000), "def": (300, 15000), "c_rate": (0, 250),
           "c_dmg": (0, 500), "res": (0, 1200), "acc": (0, 1200)}
    return [f"{k} {c[k]}" for k, (lo, hi) in lim.items() if k in c and not lo <= c[k] <= hi]


def moved(k, a, b):
    small = {"spd": 2, "c_rate": 2, "c_dmg": 3, "res": 5, "acc": 5}
    return abs(b - a) >= small.get(k, max(1, abs(a) * 0.02))


def num(v):
    s = str(v).replace(",", "").strip()
    return int(s) if s.isdigit() else s


def fmt(v):
    return f"{v:,}" if isinstance(v, int) else str(v)


def compare(state, seen, today, roster, index):
    known = {norm(n): n for n in list(state["champions"]) + roster}
    changes, first, new, check, same = [], [], [], [], []
    groups = {}
    for r in seen["champions"]:
        if r.get("view") != "owned":
            continue
        n = norm(r["name"])
        if n not in known and n not in index:
            m = difflib.get_close_matches(n, list(known) + list(index), n=1, cutoff=0.88)
            if not m:
                check.append(f"{r['name']} (picture {r['picture']}): not a champion name I know")
                continue
            n = m[0]
        groups.setdefault(n, []).append(r)
    for n, rows in groups.items():
        c = combine(rows)
        pic = c.pop("picture", "?")
        exact = c.pop("exact", False)  # from an export, not read off a picture
        name = known.get(n) or rows[0]["name"]
        bad = sane(c)
        if bad:
            check.append(f"{name} (picture {pic}): impossible reading, {', '.join(bad)}")
            continue
        old = state["champions"].get(name, {})
        if not exact and c.get("masteries", 99) < old.get("masteries", 0):
            check.append(f"{name} (picture {pic}): masteries read {c.pop('masteries')}, was {old['masteries']}. "
                         "Reset or miscount; kept the old number")
        if n not in known:
            new.append(f"**{name}**, level {c.get('level', '?')}" + ("" if exact else f" (picture {pic})"))
        ups, firsts, keep = [], [], dict(c)
        for k, v in c.items():
            if k not in old:
                firsts.append(f"{k} {fmt(v)}")
                continue
            a = old[k]
            if k in ("level", "rank", "awakening") and v < a and not exact:
                check.append(f"{name} (picture {pic}): {k} reads {v}, was {a}. Second copy or misread; kept {a}")
                keep = {}
                ups = firsts = []
                break
            if (norm(str(a)) != norm(str(v))) if isinstance(v, str) else moved(k, a, v):
                sign = "" if isinstance(v, str) or k in ("level", "rank", "awakening") else f" ({v - a:+,})"
                ups.append(f"{k} {fmt(a)} → {fmt(v)}{sign}")
        if ups:
            changes.append(f"**{name}** (since {old.get('seen', 'earlier')}{'' if exact else f', picture {pic}'}): " + "; ".join(ups))
        elif keep and n in known:
            same.append(name)
        if firsts and n in known and (not exact or c["level"] >= 50):
            first.append(f"{name}: " + ", ".join(firsts))
        if keep:
            state["champions"][name] = {**old, **keep, "seen": today}
    crypts = []
    for f in {x["crypt"]: x for x in seen["faction_wars"]}.values():
        flat = re.sub(r"[^a-z]", "", f["crypt"].lower())
        m = [v for k, v in CRYPTS.items() if flat.startswith(k)]
        old = state["faction_wars"].get(m[0]) if m else None
        if old is None or not 0 <= f["stars"] <= 63 or f["stars"] < old:
            check.append(f"Faction Wars {f['crypt']}: reads {f['stars']}, was {old}")
            continue
        if f["stars"] > old:
            crypts.append(f"{m[0]}: {old} → {f['stars']} (+{f['stars'] - old}, {63 - f['stars']} left)")
        state["faction_wars"][m[0]] = f["stars"]
    if seen.get("unread"):
        check.append(f"pictures the reader skipped: {', '.join(map(str, seen['unread']))}")
    prog = []
    for p in {x["label"]: x for x in sorted(seen["progress"], key=lambda x: x["picture"])}.values():
        v, old = num(p["value"]), state["progress"].get(p["label"], {}).get("value")
        if old is None:
            prog.append(f"{p['label']}: {fmt(v)} (first reading)")
        elif old != v:
            d = f" ({v - old:+,})" if isinstance(v, int) and isinstance(old, int) else ""
            prog.append(f"{p['label']}: {fmt(old)} → {fmt(v)}{d}")
        state["progress"][p["label"]] = {"value": v, "seen": today}
    res = list(dict.fromkeys(f"{r['mode']}: {r['outcome']}" +
                             (f" with {', '.join(r['champions'])}" if r.get("champions") else "")
                             for r in seen["results"]))
    return {"New champions": new, "Champion changes": changes, "Faction Wars": crypts,
            "Currencies and progress": prog, "Battle results seen": res, "Check (not saved)": check,
            "First readings (nothing to compare with)": first, "Seen, unchanged": [", ".join(same)] if same else []}, groups


def save_roster(state, rows, groups, info):
    info = {norm(k): v for k, v in info.items()}
    by = {norm(r["Name"]): r for r in rows}
    for n in groups:
        name = next((k for k in state["champions"] if norm(k) == n), None)
        if not name:
            continue
        r = by.get(n)
        if not r:
            r = {"Name": name, "Rarity": "", "Faction": "", "Copies": "1", "Awakening": ""}
            rows.append(r)
        if n in info:
            r["Rarity"], r["Faction"], r["Copies"] = info[n]["rarity"], info[n]["faction"], str(info[n]["copies"])
        if "awakening" in state["champions"][name]:
            r["Awakening"] = str(state["champions"][name]["awakening"])
    with open(ROOT / "data" / "roster.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    js = [{"name": r["Name"], "rarity": r["Rarity"], "faction": r["Faction"], "copies": int(r["Copies"] or 1),
           "awakening": int(r["Awakening"]) if r["Awakening"].isdigit() else None} for r in rows]
    (ROOT / "data" / "roster.json").write_text(json.dumps(js, indent=1, ensure_ascii=False) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="*")
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--from", dest="readings")
    ap.add_argument("--drive-id", action="append", default=[])
    a = ap.parse_args()
    today = dt.date.today().isoformat()
    work = SNAP / "incoming"
    work.mkdir(parents=True, exist_ok=True)
    with open(ROOT / "data" / "roster.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    names = [r["Name"] for r in rows]
    if a.readings:
        seen = json.load(open(a.readings))
    else:
        keys = [k for k in map(share_key, a.files) if k]
        local = [from_drive(f) if f.startswith("http") else f for f in a.files if not share_key(f)]
        exports = [f for f in local if f.lower().endswith(".json")]
        pictures = [p for f in local if f not in exports for p in unzip(f)]
        if not local and not keys:
            ap.error("give a zip, pictures, a HellHades export, or --from")
        seen = {**(read(pictures) if pictures else EMPTY), "pictures": pictures}
        for data in [shared(k) for k in keys] + [json.loads(open(f, encoding="utf-8-sig").read()) for f in exports]:
            if not is_export(data):
                ap.error("that isn't a HellHades account")
            stamp = f"hellhades {data.get('createdOn')}"
            if stamp in json.loads(STATE.read_text()).get("processed", []):
                print(f"change_report: nothing new, still the extraction of {data.get('createdOn')}")
                return
            seen["extracted"] = stamp
            for k, v in readings(data, names).items():
                seen[k] = v if k == "roster" else seen[k] + v
        (work / "last-readings.json").write_text(json.dumps(seen, indent=1, ensure_ascii=False))
    state = json.loads(STATE.read_text())
    index = json.loads((ROOT / "data" / "kits" / "_index.json").read_text())
    index = {norm(k): v for k, v in index.items()}
    parts, groups = compare(state, seen, today, names, index)
    md = [f"# Account changes, {today}", ""]
    if not any(parts[k] for k in list(parts)[:5]):
        md += ["Nothing changed.", ""]
    for head, lines in parts.items():
        if lines:
            md += [f"## {head}"] + [f"- {x}" for x in lines] + [""]
    text = "\n".join(md)
    if a.apply:
        a.drive_id += [seen["extracted"]] if seen.get("extracted") else []
        state["processed"] = state.get("processed", []) + [i for i in a.drive_id if i not in state.get("processed", [])]
        STATE.write_text(json.dumps(state, indent=1, ensure_ascii=False) + "\n")
        save_roster(state, rows, groups, seen.get("roster", {}))
        out = SNAP / "changes"
        out.mkdir(exist_ok=True)
        path = out / f"{today}-{len(list(out.glob(today + '-*.md'))) + 1}.md"
    else:
        path = work / "last-report.md"
    path.write_text(text)
    print(text)
    print(f"change_report: {'saved' if a.apply else 'report only'} -> {path}")


if __name__ == "__main__":
    main()
