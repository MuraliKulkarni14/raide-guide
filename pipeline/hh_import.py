"""Turn a HellHades optimiser export (tools/hellhades-export) into readings for change_report.py.

change_report.py calls this by itself for .json files. Champion, relic and blessing names come from HellHades'
public lists. Total stats aren't in the export (they depend on gear, Great Hall and arena), so none are reported.
"""
import json
import urllib.request

from account_sync import norm

SITE = "https://raidoptimiser.hellhades.com/api/StaticData/"
RESOURCES = {"2": "silver", "Silver": "silver", "4": "gems", "Gem": "gems"}
SHARDS = {"1": "mystery shards", "Mystery": "mystery shards", "3": "ancient shards", "Ancient": "ancient shards",
          "5": "sacred shards", "Legendary": "sacred shards", "6": "void shards", "Void": "void shards",
          "7": "primal shards", "Mythical": "primal shards"}


def static(name):
    req = urllib.request.Request(SITE + name, headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def is_export(data):
    return isinstance(data, dict) and isinstance(data.get("heroes"), list) and "unread" not in data


def readings(data, roster):
    """roster: names already known. Rares and below are only reported when they are on it."""
    types = {t["id"]: t for t in static("hero_types")}
    relic_names = {r["id"]: r["name"] for r in static("relicData")["relicTypes"]}
    blessings = {b["id"]: b["name"] for b in static("blessings")["blessings"]}
    relics = {r["id"]: relic_names.get(r["typeId"]) for r in data.get("relics") or []}
    known = {norm(n) for n in roster}
    out = {"champions": [], "faction_wars": [], "progress": [], "results": [], "unread": []}
    unknown = 0
    best = {}
    for h in data["heroes"]:
        t = types.get(h["typeId"])
        if not t:
            unknown += 1
            continue
        if t["rarity"] < 4 and norm(t["name"]) not in known:
            continue
        key = (h.get("level") or 0, h.get("grade") or 0, h.get("awakenedGrade") or 0, len(h.get("masteries") or []))
        if t["name"] not in best or key > best[t["name"]][0]:
            best[t["name"]] = (key, h)
    for name, (_, h) in best.items():
        c = {"picture": 1, "name": name, "view": "owned", "exact": True, "level": h.get("level"), "rank": h.get("grade"),
             "awakening": h.get("awakenedGrade") or 0, "masteries": len(h.get("masteries") or [])}
        if h.get("skillLevels"):
            c["skill levels"] = sum(h["skillLevels"].values())
        if blessings.get(h.get("blessingId")):
            c["blessing"] = blessings[h["blessingId"]]
        if "relics" in h:
            c["relic"] = ", ".join(sorted(filter(None, (relics.get(r) for r in h["relics"] or [])))) or "none"
        out["champions"].append(c)
    prog = {}
    for src, names in ((data.get("resources"), RESOURCES), (data.get("shards"), SHARDS)):
        for k, v in (src or {}).items():
            if k in names and isinstance(v, (int, float)):
                prog[names[k]] = int(v)
    if data.get("arenaPoints") is not None:
        prog["classic arena points"] = int(data["arenaPoints"])
    stars = ((data.get("accountStatistics") or {}).get("factionWars") or {}).get("stars")
    if isinstance(stars, (int, float)):  # one total; stars per crypt still need the map
        prog["faction wars stars (export total)"] = int(stars)
    out["progress"] = [{"picture": 1, "label": k, "value": str(v)} for k, v in prog.items()]
    if unknown:
        print(f"hh_import: {unknown} champions have type ids HellHades' list doesn't know")
    return out
