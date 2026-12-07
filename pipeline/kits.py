"""Kits: read each champion's AyumiLove guide and keep what matters for team building:
the structured ability list (e.g. RSL_Aoe_DecreaseDefense_60%), the role, the per-mode star
ratings (Hydra, Demon Lord, Chimera, Faction Wars, dungeons) and the skill text.

Usage:
  python3 pipeline/kits.py              # every owned champion (data/roster.csv)
  python3 pipeline/kits.py "Name" ...   # extra champions, e.g. unowned meta picks from videos
Cache: data/kits/<slug>.json (re-fetched after 30 days). Combined: data/kits.json (owned only).
"""
import csv
import datetime as dt
import html
import json
import re
import sys
import time
import urllib.request

from common import ROOT

UA = {"User-Agent": "Mozilla/5.0 (raide-guide personal planner)"}
INDEX = "https://ayumilove.net/raid-shadow-legends-list-of-champions-by-rarity/"
KITS = ROOT / "data" / "kits"
MAX_AGE = 30


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8", "replace")


def norm(s):
    s = html.unescape(s).lower().replace("’", "").replace("'", "")
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def index():
    """name (normalised) -> guide URL, from AyumiLove's champions-by-rarity list."""
    cache = KITS / "_index.json"
    if cache.exists() and (time.time() - cache.stat().st_mtime) < MAX_AGE * 86400:
        return json.loads(cache.read_text())
    page = get(INDEX)
    out = {}
    for url, label in re.findall(r'href="(https://ayumilove\.net/raid-shadow-legends-[a-z0-9-]+-skill-mastery-equip-guide/)"[^>]*>([^<]+)', page):
        name = re.sub(r"\s*\([^)]*\)\s*$", "", html.unescape(label)).strip()
        out.setdefault(norm(name), url)
    KITS.mkdir(parents=True, exist_ok=True)
    cache.write_text(json.dumps(out, indent=0, sort_keys=True))
    return out


ALIASES = {  # names videos/Gemini use -> AyumiLove's spelling (normalised)
    "conan": "conan the barbarian",
    "lydia the soulseeker": "lydia the deathsiren",  # Gemini's misreading; the only Lydia on AyumiLove/HellHades
    "lydia the death siren": "lydia the deathsiren",
    "mikey": "michelangelo", "donnie": "donatello", "leo": "leonardo", "raph": "raphael",  # TMNT nicknames
    "vulkanos fjurm": "vulkanos fumor",
}


def find_url(name, idx):
    """Exact name, then ignoring spaces/hyphens (Death-siren = Deathsiren), then a unique
    prefix or whole-word containment (Narses -> Wight King Narses), then a close fuzzy match."""
    import difflib
    n = ALIASES.get(norm(name), norm(name))
    if n in idx:
        return idx[n]
    squash = {k.replace(" ", ""): k for k in idx}
    if n.replace(" ", "") in squash:
        return idx[squash[n.replace(" ", "")]]
    hits = [k for k in idx if k.startswith(n + " ") or n.startswith(k + " ") or f" {n} " in f" {k} "]
    if len(hits) == 1:
        return idx[hits[0]]
    close = difflib.get_close_matches(n.replace(" ", ""), list(squash), n=1, cutoff=0.85)
    if close:
        return idx[squash[close[0]]]
    slug = re.sub(r"[^a-z0-9]+", "-", html.unescape(name).lower().replace("'", "")).strip("-")
    return f"https://ayumilove.net/raid-shadow-legends-{slug}-skill-mastery-equip-guide/"


def text_of(fragment):
    t = re.sub(r"<script.*?</script>|<style.*?</style>", "", fragment, flags=re.S)
    t = re.sub(r"<br\s*/?>|</p>|</li>|</h\d>", "\n", t)
    t = html.unescape(re.sub(r"<[^>]+>", "", t))
    return re.sub(r"\n\s*\n+", "\n", t).strip()


def parse(page, url):
    k = {"url": url}
    m = re.search(r'<h1 class="entry-title">(.*?)\s*\|', page)
    k["name"] = html.unescape(m.group(1)).strip() if m else ""
    m = re.search(r'datetime="([0-9-]{10})', page)
    k["page_updated"] = m.group(1) if m else ""
    ov = re.search(r'id="rsl_overview_start"(.*?)id="rsl_overview_end"', page, re.S)
    ov = text_of(ov.group(1)) if ov else ""
    for field in ("FACTION", "RARITY", "ROLE", "AFFINITY", "RANK"):
        m = re.search(field + r":\s*(.+)", ov)
        k[field.lower()] = m.group(1).strip() if m else ""
    k["abilities"] = re.findall(r"RSL_\S+", ov)
    k["ratings"] = {m.group(2).strip(): m.group(1).count("★")
                    for m in re.finditer(r"([★✰]{5})\s*([^\n]+)", ov)}
    sk = re.search(r"<h2[^>]*>[^<]*Skills</h2>(.*?)<h2", page, re.S)
    k["skills"] = text_of(sk.group(1))[:4000] if sk else ""
    return k


def fetch(name, idx):
    url = find_url(name, idx)
    slug = url.rstrip("/").split("raid-shadow-legends-")[1].replace("-skill-mastery-equip-guide", "")
    path = KITS / f"{slug}.json"
    if path.exists():
        k = json.loads(path.read_text())
        if "error" not in k and (dt.date.today() - dt.date.fromisoformat(k["fetched"])).days < MAX_AGE:
            return k, False
    try:
        k = parse(get(url), url)
    except Exception as e:  # 404 or network: record it so the gap is visible
        k = {"url": url, "name": name, "error": str(e)[:200]}
    k["roster_name"] = name
    k["fetched"] = dt.date.today().isoformat()
    path.write_text(json.dumps(k, indent=1, ensure_ascii=False))
    return k, True


def main(names=None):
    KITS.mkdir(parents=True, exist_ok=True)
    idx = index()
    owned = names is None
    if owned:
        with open(ROOT / "data" / "roster.csv", newline="") as f:
            names = [r["Name"] for r in csv.DictReader(f)]
    out, bad = {}, []
    for n in names:
        k, fresh = fetch(n, idx)
        if fresh:
            time.sleep(1.0)  # be gentle with a free site
        if "error" in k or not k.get("abilities"):
            bad.append(f"{n} ({k.get('error', 'no abilities parsed')[:60]})")
        out[n] = k
    if owned:
        (ROOT / "data" / "kits.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
    print(f"kits: {len(out) - len(bad)}/{len(out)} parsed" + ("; missing: " + "; ".join(bad) if bad else ""))
    return out


if __name__ == "__main__":
    main(sys.argv[1:] or None)
