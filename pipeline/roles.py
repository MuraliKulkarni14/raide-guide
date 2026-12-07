"""Roles: turn AyumiLove kits into team roles, then build teams from what each mode demands.

Usage:
  python3 pipeline/roles.py               # role teams for every priority mode -> plan/role-teams.md
  python3 pipeline/roles.py DATE          # also explain + substitute the video teams of runs/DATE
Needs data/kits.json (pipeline/kits.py). Unowned meta champions are fetched on demand.
"""
import csv
import json
import re
import sys
from collections import Counter

from common import CONFIG, ROOT, run_dir

# role -> regex over AyumiLove ability tags (RSL_<Scope>_<Effect>[_n%]).
TAG_ROLES = {
    "decrease_def": r"_(Aoe|Target)_DecreaseDefense|StatStack_DecDef",
    "weaken": r"_(Aoe|Target)_Weaken",
    "decrease_atk": r"_(Aoe|Target)_DecreaseAttack|StatStack_DecAtk",
    "decrease_acc": r"_(Aoe|Target)_DecreaseAccuracy|StatStack_DecAcc",
    "decrease_spd": r"_(Aoe|Target)_DecreaseSpeed",
    "block_buffs": r"_(Aoe|Target)_BlockBuffs",
    "buff_strip": r"_(Aoe|Target|PsvAoe|PsvTarget)_(RemoveBuffs|StealBuffs)",
    "hex": r"_(Aoe|Target)_Hex",
    "provoke": r"_(Aoe|Target)_Provoke",
    "poison": r"_(Aoe|Target|PsvTarget)_Poison(?!Cloud|Sensitivity)",
    "poison_sensitivity": r"_PoisonSensitivity",
    "hp_burn": r"_HpBurn(?!_Activate)",
    "enemy_max_hp": r"_EnemyMaxHp",
    "heal": r"_(Aoe|PsvAoe|LowestHp)_(Heal|ContinuousHeal)",
    "cleanse": r"_(Aoe|Target|PsvAoe)_(RemoveDebuffs|TransferDebuffs)",
    "block_debuffs": r"_(Aoe|PsvAoe)_BlockDebuffs",
    "revive": r"_(Aoe|Target|PsvAoe)_Revive",
    "shield": r"_(Aoe|LowestHp|Rely|PsvAoe)_Shield",
    "block_damage": r"_(Aoe|Target)_BlockDamage",
    "unkillable": r"_Aoe_Unkillable",
    "perfect_veil": r"_Aoe_Veil_Perfect",
    "ally_protection": r"_(Aoe|Target)_AllyProtection",
    "increase_def": r"_(Aoe|PsvAoe)_IncreaseDefense",
    "strengthen": r"_Aoe_Strengthen",
    "increase_atk": r"_Aoe_Increase(Attack|CriticalDamage|CriticalRate)",
    "increase_spd": r"_(Aoe|Random)_IncreaseSpeed",
    "tm_boost": r"_(Aoe|PsvAoe|Target)_IncreaseTurnMeter",
    "tm_reduce": r"_(Aoe|Target|PsvAoe)_(DecreaseTurnMeter|StealTurnMeter)",
    "cooldown_reset": r"_(Aoe|Target)_(DecreaseSkillCooldown|ResetSkillCooldown)",
    "cooldown_lock": r"_(Aoe|Target)_(IncreaseSkillCooldown|PutSkillOnCooldown|BlockActiveSkills)",
    "ally_attack": r"AllyJoinAttack|_Ally_BasicAreaAttack",
    "counterattack": r"_Aoe_CounterAttack",
    "crowd_control": r"_(Aoe|Target|Random)_(Stun|Freeze|Fear|Fear_True|Sleep|Petrification|Provoke)",
    "debuff_extend": r"_IncreaseDebuffDuration",
    "buff_extend": r"_IncreaseBuffDuration",
    "fervor": r"_Fervor",
    "reflect": r"_ReflectDamage",
    "leech": r"_Leech",
    "increase_res": r"_(Aoe|PsvAoe)_IncreaseResistance",
    "increase_acc": r"_Aoe_IncreaseAccuracy",
    "aura_acc": r"_AllBattles_AccuracyAura",
    "aura_spd": r"_AllBattles_SpeedAura",
    "aura_def": r"_AllBattles_DefenseAura",
    "aura_res": r"_AllBattles_ResistAura",
    "aura_atk": r"_AllBattles_AttackAura",
    "aura_hp": r"_AllBattles_HpAura",
}
# Skill-text fallback for effects the tag list misses: only sentences that PLACE the effect count
# (not "will not transfer [Provoke]", "is immune to [Hex]", "removes [Weaken]" ...).
TEXT_ROLES = {
    "hex": "Hex", "provoke": "Provoke", "block_buffs": "Block Buffs", "perfect_veil": "Perfect Veil",
    "block_debuffs": "Block Debuffs", "decrease_atk": "Decrease ATK", "hp_burn": "HP Burn", "weaken": "Weaken",
    "decrease_def": "Decrease DEF", "decrease_acc": "Decrease ACC", "unkillable": "Unkillable", "fervor": "Fervor",
    "shield": "Shield", "block_damage": "Block Damage", "poison_sensitivity": "Poison Sensitivity",
}
SKIP = re.compile(r"\b(not|immune|ignor\w*|remov\w*|transfer\w*|steal\w*|cannot|instead|extends?|activat\w*|destroy\w*)\b", re.I)

# What each mode needs, from the boss mechanics. weight = how badly the team suffers without it.
# Hydra: HellHades head guides (hellhades.com/hydra-guide-the-head-of-<head>/).
MODES = {
    "Hydra": {"rating": "Hydra", "size": 6, "needs": [
        ("block_buffs", 10, "Stops Suffering's Ally Protection/Reflect, Blight's Poison Cloud, Wrath's Increase ATK, Mischief's stolen buffs"),
        ("hex", 9, "Mischief redirects 75% of attacks unless Hexed"),
        ("decrease_def", 8, "Damage"),
        ("cleanse", 8, "Provoke from Suffering/Wrath, poisons from Blight, Fear from Torment"),
        ("perfect_veil", 7, "Torment: attacking without Veil gives True Fear"),
        ("provoke", 7, "Decay is the only provokable head; Provoke stops its cleanse and Life Barrier"),
        ("decrease_atk", 7, "Wrath at 15 Vengeance stacks hits for +300%"),
        ("revive", 7, "Devours and Wrath wipes"),
        ("weaken", 6, "Damage"),
        ("hp_burn", 6, "Goes through Blight's Poison Cloud; Blight's decap damages burned heads"),
        ("shield", 5, "Tanks Wrath's big hit (or Block Damage)"),
        ("block_damage", 5, "Tanks Wrath's big hit"),
        ("increase_atk", 4, "Damage"),
        ("ally_attack", 4, "Damage and free hits"),
        ("poison", 4, "Damage that ignores AoE damage reduction"),
        ("decrease_acc", 3, "Blight's poisons and Leech miss"),
        ("enemy_max_hp", 3, "Still strong despite the head passive"),
        ("block_debuffs", 3, "Stops Provoke/Decrease ATK landing"),
        ("aura_acc", 2, "ACC targets (410 Nightmare)"),
    ]},
    "Demon Lord (killable, Quick Battle)": {"rating": "Demon Lord", "size": 5, "needs": [
        ("decrease_def", 10, "Damage"),
        ("weaken", 9, "Damage"),
        ("decrease_atk", 8, "Survival"),
        ("poison", 7, "Clan Boss damage"),
        ("hp_burn", 6, "Clan Boss damage"),
        ("increase_atk", 6, "Damage"),
        ("ally_attack", 6, "Extra hits = extra debuff chances"),
        ("block_debuffs", 6, "Stops the Stun / Decrease TM from the AoE"),
        ("cleanse", 6, "Removes the Stun / Decrease TM"),
        ("increase_def", 5, "Survival"),
        ("shield", 5, "Survival"),
        ("heal", 5, "Survival"),
        ("revive", 4, "Lasts longer"),
        ("poison_sensitivity", 4, "Poison damage"),
        ("tm_boost", 3, "Tempo"),
        ("aura_def", 2, "Survival"), ("aura_atk", 2, "Damage"), ("aura_spd", 2, "Tempo"),
    ]},
    "Chimera": {"rating": "Chimera", "size": 5, "needs": [
        ("block_debuffs", 9, "Chimera punishes debuffs"),
        ("shield", 8, "Survival through the trial phases"),
        ("revive", 8, "Survival"),
        ("decrease_def", 8, "Damage"),
        ("weaken", 7, "Damage"),
        ("cleanse", 7, "Survival"),
        ("cooldown_reset", 6, "Scarecrow-style cooldown cuts"),
        ("block_damage", 6, "Survival"),
        ("heal", 6, "Survival"),
        ("buff_extend", 5, "Keeps buffs up through strips"),
        ("increase_atk", 5, "Damage"),
        ("ally_attack", 5, "Damage"),
        ("tm_boost", 4, "Tempo"),
        ("increase_def", 4, "Survival"),
    ]},
    "Faction Wars (general)": {"rating": "Faction Wars", "size": 5, "needs": [
        ("crowd_control", 8, "Waves and bosses"),
        ("tm_reduce", 7, "Tempo against the boss"),
        ("heal", 7, "Survival"),
        ("decrease_def", 7, "Damage"),
        ("revive", 6, "Survival"),
        ("cleanse", 6, "Survival"),
        ("tm_boost", 5, "Tempo"),
        ("increase_spd", 5, "Tempo"),
        ("weaken", 5, "Damage"),
        ("buff_strip", 5, "Boss buffs"),
        ("shield", 4, "Survival"),
        ("increase_atk", 4, "Damage"),
        ("block_debuffs", 4, "Survival"),
    ]},
}
ABBR = {"def": "DEF", "atk": "ATK", "acc": "ACC", "spd": "SPD", "res": "RES", "hp": "HP", "tm": "TM"}


def label(role):
    return " ".join(ABBR.get(w, w.capitalize()) for w in role.split("_"))


def roles_of(kit):
    tags = kit.get("abilities", [])
    out = {r for r, pat in TAG_ROLES.items() if any(re.search(pat, t) for t in tags)}
    for sentence in re.split(r"(?<=[.!])\s+|\n", kit.get("skills", "")):
        if not re.search(r"\b(plac|grant|appl)\w*", sentence, re.I):
            continue
        clause = re.split(r"(?i)\bthen\b", sentence)
        for part in clause:
            if SKIP.search(part):
                continue
            out |= {r for r, eff in TEXT_ROLES.items() if f"[{eff}]" in part}
    return out


def load_owned():
    kits = json.loads((ROOT / "data" / "kits.json").read_text())
    copies, awake = {}, {}
    with open(ROOT / "data" / "roster.csv", newline="") as f:
        for r in csv.DictReader(f):
            copies[r["Name"]] = int(r.get("Copies") or 1)
            a = (r.get("Awakening") or "").strip()
            awake[r["Name"]] = int(a) if a.isdigit() else None  # 0-6 awakening stars; None = not recorded
    champs = {}
    for name, k in kits.items():
        if "error" in k or not k.get("abilities"):
            continue
        champs[name] = {"roles": roles_of(k), "ratings": k.get("ratings", {}), "copies": copies.get(name, 1),
                        "faction": k.get("faction", ""), "awakening": awake.get(name),
                        "rarity": k.get("rarity", ""), "url": k["url"]}
    return champs


def score_pick(c, mode, covered):
    need = dict((r, w) for r, w, _ in MODES[mode]["needs"])
    gain = sum(w for r, w in need.items() if r in c["roles"] and r not in covered)
    overlap = sum(w * 0.25 for r, w in need.items() if r in c["roles"] and r in covered)
    stars = c["ratings"].get(MODES[mode]["rating"], 0)
    # Awakened champions hit harder and survive more: 0.5 per awakening star (max 3 = one AyumiLove star), a
    # tie-breaker that never outweighs a missing boss role. Unknown awakening counts as 0.
    return gain + overlap + stars * 3 + (c.get("awakening") or 0) * 0.5


def build(mode, champs, available, lead=None):
    team, covered = [], set()
    if lead:
        team.append(lead)
        covered |= champs[lead]["roles"]
    while len(team) < MODES[mode]["size"]:
        pool = [n for n in available if n not in team]
        if not pool:
            break
        best = max(pool, key=lambda n: score_pick(champs[n], mode, covered))
        team.append(best)
        covered |= champs[best]["roles"]
    return team, covered


def explain(team, mode, champs):
    needs = MODES[mode]["needs"]
    lines = []
    for n in team:
        c = champs[n]
        mine = [label(r) for r, _, _ in needs if r in c["roles"]]
        aw = f", awakened {c['awakening']}" if c.get("awakening") is not None else ""
        lines.append(f"- **{n}** ({MODES[mode]['rating']} {c['ratings'].get(MODES[mode]['rating'], '?')}★{aw}): "
                     + (", ".join(mine) if mine else "damage / filler"))
    covered = set().union(*(champs[n]["roles"] for n in team)) if team else set()
    gaps = [f"{label(r)} ({why})" for r, w, why in needs if w >= 6 and r not in covered]
    if gaps:
        lines.append(f"- *Not covered:* " + "; ".join(gaps))
    return lines


def role_teams():
    champs = load_owned()
    out = ["# Role-based teams (generated)", "",
           "Built by `pipeline/roles.py` from AyumiLove kits (ability tags + per-mode star ratings) and the boss",
           "mechanics listed in that script. Each pick is the owned champion that covers the most still-uncovered",
           "required roles, plus 3 points per AyumiLove star for that mode. Treat these as a starting point to check, not a verdict.", ""]
    # Hydra: 3 keys, every copy usable once.
    # Hydra: the 3 keys draft in turns (snake order) so no key hoards a scarce role like Hex.
    # Second copies are not built unless config says so (user: duplicates waste resources for now).
    dupes = CONFIG.get("build_duplicates", False)
    pool = Counter({n: (c["copies"] if dupes else 1) for n, c in champs.items()})
    keys, cov = [[], [], []], [set(), set(), set()]
    for rnd in range(MODES["Hydra"]["size"]):
        for i in (range(3) if rnd % 2 == 0 else range(2, -1, -1)):
            avail = [n for n, k in pool.items() if k > 0 and n not in keys[i]]
            best = max(avail, key=lambda n: score_pick(champs[n], "Hydra", cov[i]))
            keys[i].append(best)
            cov[i] |= champs[best]["roles"]
            pool[best] -= 1
    out.append("## Hydra (3 keys, 18 different champions)")
    for i, team in enumerate(keys):
        out += ["", f"### Key {i + 1}: " + ", ".join(team)] + explain(team, "Hydra", champs)
    for mode in ("Demon Lord (killable, Quick Battle)", "Chimera"):
        team, _ = build(mode, champs, list(champs))
        out += ["", f"## {mode}: " + ", ".join(team)] + explain(team, mode, champs)
    # Faction Wars: one team per crypt, only that faction's champions.
    done = set(json.loads((ROOT / "plan" / "fw-complete.json").read_text())) if (ROOT / "plan" / "fw-complete.json").exists() else set()
    out += ["", "## Faction Wars, per crypt"]
    for fac in sorted({c["faction"] for c in champs.values() if c["faction"]}):
        if fac in done:
            continue
        members = [n for n, c in champs.items() if c["faction"] == fac]
        team, _ = build("Faction Wars (general)", champs, members)
        out += ["", f"### {fac} ({len(members)} owned): " + ", ".join(team)] + explain(team, "Faction Wars (general)", champs)
    # Best use of each champion: which priority mode rates it highest.
    out += ["", "## Best priority mode per champion (AyumiLove stars, 4★+)", "",
            "| Champion | Hydra | Demon Lord | Chimera | Faction Wars | Key roles |", "|---|---|---|---|---|---|"]
    rows = []
    for n, c in champs.items():
        r = c["ratings"]
        best = max(r.get("Hydra", 0), r.get("Demon Lord", 0), r.get("Chimera", 0), r.get("Faction Wars", 0))
        if best >= 4:
            key = [label(x) for x in ("block_buffs", "hex", "provoke", "perfect_veil", "decrease_def", "weaken",
                                               "decrease_atk", "cleanse", "revive", "shield", "block_debuffs", "hp_burn",
                                               "poison", "ally_attack", "cooldown_reset") if x in c["roles"]]
            rows.append((-best, n, f"| {n} | {r.get('Hydra', '-')} | {r.get('Demon Lord', '-')} | {r.get('Chimera', '-')} "
                                   f"| {r.get('Faction Wars', '-')} | {', '.join(key)} |"))
    out += [row for _, _, row in sorted(rows)]
    path = ROOT / "plan" / "role-teams.md"
    path.write_text("\n".join(out) + "\n")
    print(f"roles: wrote {path}")


def substitutes(date):
    """For every video team: why each champion is there (its roles), and the owned champion that
    covers those roles best (not already in the team)."""
    import kits as K
    champs = load_owned()
    feas = json.loads((run_dir(date) / "feasibility.json").read_text())
    missing = sorted({ch["name"] for t in feas for ch in t["champions"] if ch["status"] == "missing"})
    meta = K.main(missing)  # cached after the first fetch
    mode_map = {"hydra": "Hydra", "demon_lord": "Demon Lord (killable, Quick Battle)", "chimera": "Chimera",
                "faction_wars": "Faction Wars (general)"}
    out = [f"# Why these champions, and your replacements — {date}", "",
           "Roles come from each champion's AyumiLove ability list. A replacement must be owned, not already in the",
           "team, and is ranked by how many of the missing champion's mode-relevant roles it covers, then by its",
           "AyumiLove star rating for that mode.", ""]
    for t in feas:
        mode = mode_map.get(t["mode"])
        if not mode:
            continue
        needs = {r for r, _, _ in MODES[mode]["needs"]}
        owned_in = [ch["owned_as"] for ch in t["champions"] if ch["status"] in ("owned", "probable")]
        out += [f"## {t['mode']} {t.get('difficulty', '')} — [{t['title']}]({t['url']}) · {t['channel']}", ""]
        used = set(owned_in)
        for ch in t["champions"]:
            if ch["status"] in ("owned", "probable"):
                out.append(f"- ✔ **{ch['owned_as']}**: {ch.get('role', '')}")
                continue
            k = meta.get(ch["name"], {})
            why = roles_of(k) & needs if k.get("abilities") else set()
            if not k.get("abilities"):
                out.append(f"- ✘ {ch['name']}: not on AyumiLove ({ch.get('role', '')}); pick by the video's stated role")
                continue
            if not why:  # kit found, but it is a pure damage dealer for this mode: replace by mode rating
                best = max((n for n in champs if n not in used),
                           key=lambda n: champs[n]["ratings"].get(MODES[mode]["rating"], 0))
                used.add(best)
                out.append(f"- ✘ {ch['name']}: damage slot, no {MODES[mode]['rating']} role in the kit → **{best}** "
                           f"({MODES[mode]['rating']} {champs[best]['ratings'].get(MODES[mode]['rating'], '?')}★)")
                continue
            ranked = sorted((n for n in champs if n not in used),
                            key=lambda n: (-len(champs[n]["roles"] & why),
                                           -champs[n]["ratings"].get(MODES[mode]["rating"], 0)))[:3]
            best = ranked[0]
            used.add(best)
            cov = champs[best]["roles"] & why
            miss = why - cov
            alts = ", ".join(ranked[1:])
            out.append(f"- ✘ {ch['name']} is there for **{', '.join(label(r) for r in sorted(why))}** → "
                       f"**{best}** covers {', '.join(label(r) for r in sorted(cov)) or 'none'}"
                       + (f"; loses {', '.join(label(r) for r in sorted(miss))}" if miss else "")
                       + (f" (alts: {alts})" if alts else ""))
        out.append("")
    path = run_dir(date) / "substitutes.md"
    path.write_text("\n".join(out) + "\n")
    print(f"roles: wrote {path}")


if __name__ == "__main__":
    role_teams()
    if len(sys.argv) > 1:
        substitutes(sys.argv[1])
