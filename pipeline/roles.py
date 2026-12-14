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
    "ally_attack": r"AllyJoinAttack",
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
        ("dealer", 9, "Two real damage dealers, so one can free the other when a head devours it (EPYRE Bibi, Nov 2026)"),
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
    "Hydra (Nightmare)": None,  # filled below: Hydra needs with the ACC aura weighted up (410 ACC target)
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
        ("nuker", 9, "AoE damage to clear waves (EPYRE Bibi FW guide, Sep 2026)"),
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
MODES["Hydra (Nightmare)"] = {"rating": "Hydra", "size": 6, "needs": [
    (r, 6 if r == "aura_acc" else w, "Nightmare heads need ~410 ACC; an ACC aura covers a big part of it" if r == "aura_acc" else why)
    for r, w, why in MODES["Hydra"]["needs"]]}
# Head counters a Hydra key cannot go without (HellHades head guides): each uncovered one is worth +15 on top of its
# weight, so neither stars nor synergy can push it out of a key.
MUST = {"Hydra": {"block_buffs", "hex", "perfect_veil", "provoke", "decrease_atk", "dealer"}}
COUNT = {"dealer": 2}  # roles a team needs more than one carrier of
MUST["Hydra (Nightmare)"] = MUST["Hydra"]
# Bibi's FW guide: every crypt team needs a nuker, crowd control and a reviver (3 stars = nobody dies).
MUST["Faction Wars (general)"] = {"nuker", "crowd_control", "revive", "heal"}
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
            found = {r for r, eff in TEXT_ROLES.items() if f"[{eff}]" in part}
            # a Veil on "this Champion" protects nobody else from Torment's Fear: only team Veils count
            if "perfect_veil" in found and not re.search(r"all allies|an ally|each ally|target ally", part):
                found.discard("perfect_veil")
            out |= found
    return out


# ---------------------------------------------------------------------------------------------------------
# Synergy (user, 2026-12-07: "consider synergies before recommending teams"). Roles say what a champion brings
# alone; synergy says what two champions do together. Every rule reads the kit (AyumiLove tags or skill text);
# the reason string is shown next to the team so each bonus can be checked.
OZ = {"Dorothy Gale", "The Tin Woodman", "The Cowardly Lion", "The Scarecrow"}  # Oz Unity; Tin Woodman shares 30% damage with them
A1_EFFECTS = {"decrease_def": "Decrease DEF", "weaken": "Weaken", "poison": "Poison", "hp_burn": "HP Burn",
              "decrease_atk": "Decrease ATK", "decrease_spd": "Decrease SPD", "decrease_acc": "Decrease ACC",
              "hex": "Hex", "block_buffs": "Block Buffs", "leech": "Leech", "debuff_any": "Decrease RES"}


def a1_text(kit):
    """The default skill: the skill text before the first skill with a cooldown or a passive."""
    m = re.split(r"\n[^\n]*\((?:Cooldown|Passive)", kit.get("skills", ""), maxsplit=1)
    return m[0] if m else ""


def traits(name, kit, roles):
    tags = " ".join(kit.get("abilities", []))
    text = kit.get("skills", "")
    a1 = a1_text(kit)
    t = set()
    if any(f"[{e}]" in a1 for e in A1_EFFECTS.values()) or "RSL_Target_Poison_2.5%" in tags:
        t.add("a1_debuff")
    if re.search(r"PoisonSensitivity", tags):
        t.add("poison_amp")
    if re.search(r"Poison_Activate", tags):
        t.add("poison_tick")
    if re.search(r"for each \[Poison\] debuff on the enemy|Increases the duration of all \[Poison\]", text):
        t.add("poison_stacker")  # wants poisons to SIT on the enemy (Theimios: +5% Evade per poison, extends them)
    if re.search(r"HpBurn_Activate", tags):
        t.add("burn_amp")
    if re.search(r"RSL_(Aoe|Target)_CounterAttack", tags):
        t.add("gives_counter")
    if re.search(r"AllyJoinAttack", tags):  # Ally_BasicAreaAttack is not a team-up (Siegfrund, Joan)
        t.add("ally_attack")
    if re.search(r"RSL_(Aoe|Target)_(DecreaseSkillCooldown|ResetSkillCooldown)", tags):
        t.add("cd_reset")
    if re.search(r"RSL_(Aoe|Target)_IncreaseDebuffDuration", tags):
        t.add("debuff_extend")
    if re.search(r"RSL_(Aoe|Target|Random)_IncreaseBuffDuration", tags):
        t.add("buff_extend")
    if re.search(r"(damage|ATK)[^.]{0,60}for each debuff|for each debuff[^.]{0,80}damage", text, re.I):
        t.add("per_debuff")
    if roles & {"decrease_def", "weaken", "poison", "hp_burn", "hex", "block_buffs", "decrease_atk"}:
        t.add("debuffer")
    if roles & {"shield", "block_debuffs", "increase_atk", "increase_def", "strengthen", "perfect_veil", "ally_protection",
                "block_damage", "unkillable"}:
        t.add("buffer")
    if roles & {"hex", "block_buffs", "perfect_veil", "provoke", "decrease_def", "revive", "block_damage"}:
        t.add("key_cooldown")
    if "hp_burn" in roles:
        t.add("burner")
    if "poison" in roles:
        t.add("poisoner")
    if re.search(r"cannot be resisted if this Champion is under a \[(?:Veil|Perfect Veil)", text) \
            and not re.search(r"(PsvSelf|Self)_Veil", tags):  # Ezio veils himself every round: no teammate needed
        t.add("needs_veil")
    if "Fear] or [True Fear] is placed on this Champion" in text:
        t.add("fear_lover")
    partners = set(re.findall(r"Only available when ([\w' ]+?) is on the same team", text))
    return t, partners


def pair_synergy(a, b, champs, mode):
    """Points and reasons for champions a and b in the same team (order-free)."""
    A, B = champs[a], champs[b]
    out = []
    for x, y, X, Y in ((a, b, A, B), (b, a, B, A)):
        if y in X["partners"]:
            out.append((6, f"{x} + {y}: partner passive (only works together)"))
        if "needs_veil" in X["traits"] and "perfect_veil" in Y["roles"]:
            out.append((3, f"{y}'s team Veil makes {x}'s debuffs unresistable"))
        if "poison_amp" in X["traits"] and "poisoner" in Y["traits"]:
            out.append((4, f"{x}'s Poison Sensitivity makes {y}'s Poison hit harder"))
        if "poison_tick" in X["traits"] and "poisoner" in Y["traits"] and "poison_amp" not in X["traits"]:
            out.append((2, f"{x} gives {y}'s Poison extra ticks"))
        if "poison_stacker" in X["traits"] and "poisoner" in Y["traits"]:
            out.append((3, f"{y}'s Poisons raise {x}'s Evade and get extended by him"))
        if "burn_amp" in X["traits"] and "burner" in Y["traits"]:
            out.append((4, f"{x} detonates {y}'s HP Burn"))
        if "ally_attack" in X["traits"] and "a1_debuff" in Y["traits"]:
            out.append((3, f"{x}'s team-up attack makes {y} use a debuffing A1"))
        if "gives_counter" in X["traits"] and "a1_debuff" in Y["traits"]:
            out.append((2, f"{x}'s Counterattack makes {y} hit back with a debuffing A1"))
        if "cd_reset" in X["traits"] and "key_cooldown" in Y["traits"]:
            out.append((2, f"{x} cuts cooldowns, so {y}'s key skill comes back sooner"))
        if "debuff_extend" in X["traits"] and "debuffer" in Y["traits"]:
            out.append((1.5, f"{x} extends {y}'s debuffs"))
        if "buff_extend" in X["traits"] and "buffer" in Y["traits"]:
            out.append((1.5, f"{x} extends {y}'s buffs"))
        if "per_debuff" in X["traits"] and "debuffer" in Y["traits"]:
            out.append((1, f"{x} hits harder for each debuff {y} places"))
    if a in OZ and b in OZ:
        out.append((2, f"{a} + {b}: Oz allies (Oz Unity; Tin Woodman takes 30% of their damage)"))
    if "burner" in A["traits"] and "burner" in B["traits"]:
        out.append((-2, f"{a} + {b}: only one HP Burn per enemy, so the second burner is wasted"))
    return out


def synergy(name, team, champs, mode):
    pts = sum(p for m in team if m != name for p, _ in pair_synergy(name, m, champs, mode))
    if mode.startswith("Hydra") and "fear_lover" in champs[name]["traits"]:
        pts += 2  # Torment's Fear resets this champion's cooldowns and gives an instant turn
    return pts


def compact(syn):
    """'X's team-up attack makes A use…', '…makes B use…' -> 'X's team-up attack makes A, B use…'."""
    groups = {}
    for p, why in syn:
        m = re.match(r"(.+?(?:'s team-up attack makes|'s Counterattack makes|cuts cooldowns, so|extends|boosts or detonates|"
                     r"detonates|hits harder for each debuff)) (.+?)((?:'s|) (?:use a debuffing A1|hit back with a debuffing A1|"
                     r"key skill comes back sooner|debuffs|buffs|Poison|HP Burn|places))$", why)
        key = (m.group(1), m.group(3), p) if m else (why, "", p)
        groups.setdefault(key, []).append(m.group(2) if m else "")
    out = []
    for (head, tail, p), who in sorted(groups.items(), key=lambda kv: -kv[0][2] * len(kv[1])):
        out.append(f"{head} {', '.join(who)}{tail} ({p:+g} each)" if tail else f"{head} ({p:+g})")
    return out


def team_synergies(team, champs, mode):
    out = []
    for i, a in enumerate(team):
        for b in team[i + 1:]:
            out += pair_synergy(a, b, champs, mode)
        if mode.startswith("Hydra") and "fear_lover" in champs[a]["traits"]:
            out.append((2, f"{a}: Torment's Fear resets their cooldowns and gives an instant turn"))
    return sorted(out, key=lambda x: -x[0])


# Hydra damage dealers. Kit numbers can't tell a carry from a support (Tin Woodman's damage comes from buffs,
# Whisper's from extra turns), so this is a sourced list plus every Enemy MAX HP hitter.
DEALERS = {
    "The Tin Woodman": "Max HP nuker, 'essential' (EPYRE Bibi, HYDRA TEAMS FOR DUMMIES, Nov 2026)",
    "Whisper": "single-target nuker, extra turns under Decrease DEF + Weaken (same video)",
    "Fenax": "top single-target Hydra damage dealer, build to 60 (EPYRE Bibi, Hydra NM team, Nov 2026)",
    "The Cowardly Lion": "counterattack secondary DPS in the Hard preset (same video)",
    "Inquisitor Shamael": "single-target damage + Fear counter in the Hard preset (same video)",
    # Siegfrund removed 2026-12-14: in the user's own Hydra runs he was a weak damage dealer next to Folan, Othorion, Tin Woodman and Lion.
    "Folan Silverhart": "strong Hydra damage in the user's own runs (2026-12-14); 6★ Crushing Rend ignores ~1% DEF per 40 boss levels (AyumiLove)",
    "Wallmaster Othorion": "strong Hydra damage in the user's own runs (2026-12-14); ATK + 3.5% enemy Max HP hits, Hydra 5★ (AyumiLove)",
    "Ezio Auditore": "Assassin bonus damage + Decrease DEF + poisons (AyumiLove Hydra 5★)",
    "Geomancer": "HP Burn + reflected damage, Hydra 5★ (AyumiLove)",
}


def is_dealer(name, roles):
    return name in DEALERS or "enemy_max_hp" in roles


def latest_levels():
    """Main-copy level per champion: each collection read (pipeline/header_reader.py) overrides older ones,
    so a partial recording only updates the champions it shows."""
    out = {}
    for snap in sorted((ROOT / "data" / "account-snapshots").glob("*-collection.json")):
        out.update({n: c[0]["level"] for n, c in json.loads(snap.read_text())["champions"].items() if c})
    return out


def load_owned():
    kits = json.loads((ROOT / "data" / "kits.json").read_text())
    copies, awake = {}, {}
    with open(ROOT / "data" / "roster.csv", newline="") as f:
        for r in csv.DictReader(f):
            copies[r["Name"]] = int(r.get("Copies") or 1)
            a = (r.get("Awakening") or "").strip()
            awake[r["Name"]] = int(a) if a.isdigit() else None  # 0-6 awakening stars; None = not recorded
    level = latest_levels()
    champs = {}
    for name, k in kits.items():
        if "error" in k or not k.get("abilities"):
            continue
        roles = roles_of(k)
        if is_dealer(name, roles):
            roles.add("dealer")
        # FW "nuker" (EPYRE Bibi, Faction Wars guide, Sep 2026): an ATK-type champion with an AoE hit clears waves.
        if (k.get("role") == "Attack" or name in DEALERS) and re.search(r"Attacks all enemies", k.get("skills", "")):
            roles.add("nuker")
        tr, partners = traits(name, k, roles)
        champs[name] = {"roles": roles, "traits": tr, "partners": partners, "level": level.get(name), "ratings": k.get("ratings", {}), "copies": copies.get(name, 1),
                        "faction": k.get("faction", ""), "awakening": awake.get(name),
                        "rarity": k.get("rarity", ""), "url": k["url"]}
    return champs


def score_pick(c, mode, covered, name=None, team=(), champs=None):
    need = dict((r, w) for r, w, _ in MODES[mode]["needs"])
    carried = Counter(r for m in team for r in champs[m]["roles"]) if champs else Counter()
    # Two carriers of a role = insurance against a resist or a cooldown; a third is a wasted slot.
    waste = sum(w * 0.5 for r, w in need.items() if r in c["roles"] and carried[r] >= max(2, COUNT.get(r, 1)))
    open_ = {r for r in need if r not in covered or carried[r] < COUNT.get(r, 1)}
    gain = sum(w + (15 if r in MUST.get(mode, ()) else 0) for r, w in need.items() if r in c["roles"] and r in open_)
    overlap = sum(w * 0.25 for r, w in need.items() if r in c["roles"] and r in covered and r not in open_)
    stars = c["ratings"].get(MODES[mode]["rating"], 0)
    # Awakened champions hit harder and survive more: 0.5 per awakening star (max 3 = one AyumiLove star), a
    # tie-breaker that never outweighs a missing boss role. Unknown awakening counts as 0.
    # Capped at 6, so synergy decides between champions that cover the boss, never instead of a missing counter.
    syn = min(6, synergy(name, team, champs, mode)) if champs and name else 0
    return gain + overlap - waste + stars * 3 + (c.get("awakening") or 0) * 0.5 + syn


def build(mode, champs, available, lead=None, bias=lambda n: 0):
    team, covered = [], set()
    if lead:
        team.append(lead)
        covered |= champs[lead]["roles"]
    while len(team) < MODES[mode]["size"]:
        pool = [n for n in available if n not in team]
        if not pool:
            break
        best = max(pool, key=lambda n: score_pick(champs[n], mode, covered, n, team, champs) + bias(n))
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
        lv = f", lvl {c['level']}" if c.get("level") else ""
        lines.append(f"- **{n}** ({MODES[mode]['rating']} {c['ratings'].get(MODES[mode]['rating'], '?')}★{aw}{lv}): "
                     + (", ".join(mine) if mine else "damage / filler"))
    covered = set().union(*(champs[n]["roles"] for n in team)) if team else set()
    syn = team_synergies(team, champs, mode)
    if syn:
        lines.append("- *Synergies:* " + "; ".join(compact(syn)))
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
    # Hydra: the Nightmare key picks first from the whole roster (user, 2026-12-07: clear Nightmare with one key),
    # then the two Hard keys draft the rest in turns (snake order) so neither hoards a scarce role like Hex.
    # Each champion fights one Hydra battle a week. Second copies are not built unless config says so.
    dupes = CONFIG.get("build_duplicates", False)
    pool = Counter({n: (c["copies"] if dupes else 1) for n, c in champs.items()})

    def ready(n):  # Nightmare heads need ~410 ACC and real HP/DEF: an underlevelled champion can't carry a role there
        lv = champs[n].get("level")
        return -5 if lv is None else 0 if lv >= 60 else -3 if lv >= 50 else -25  # a level-9 champion is dead weight in Nightmare

    core = CONFIG.get("nightmare_core")  # champion pinned into the Nightmare key on video evidence (config.json)
    ideal, _ = build("Hydra (Nightmare)", champs, list(pool), lead=core)
    nm, _ = build("Hydra (Nightmare)", champs, list(pool), lead=core, bias=ready)
    for n in nm:
        pool[n] -= 1
    keys, cov = [[], []], [set(), set()]
    for rnd in range(MODES["Hydra"]["size"]):
        for i in ((0, 1) if rnd % 2 == 0 else (1, 0)):
            avail = [n for n, k in pool.items() if k > 0 and n not in keys[i]]
            best = max(avail, key=lambda n: score_pick(champs[n], "Hydra", cov[i], n, keys[i], champs))
            keys[i].append(best)
            cov[i] |= champs[best]["roles"]
            pool[best] -= 1
    out.append("## Hydra (3 keys, 18 different champions)")
    out += ["", "### Key 1, Nightmare (ready now: champions at level 60 preferred, under 50 avoided): " + ", ".join(nm)]
    out += explain(nm, "Hydra (Nightmare)", champs)
    if set(ideal) != set(nm):
        out += ["", "#### Nightmare key once everyone is levelled: " + ", ".join(ideal)] + explain(ideal, "Hydra (Nightmare)", champs)
    for i, team in enumerate(keys):
        out += ["", f"### Key {i + 2}, Hard: " + ", ".join(team)] + explain(team, "Hydra", champs)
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
        def fw_ready(n):  # prefer who's already levelled so the level-up list stays short
            lv = champs[n].get("level")
            return -3 if lv is None else 0 if lv >= 60 else -2 if lv >= 50 else -6 if lv >= 40 else -10
        team, _ = build("Faction Wars (general)", champs, members, bias=fw_ready)
        out += ["", f"### {fac} ({len(members)} owned): " + ", ".join(team)] + explain(team, "Faction Wars (general)", champs)
        key = {"nuker", "crowd_control", "revive"}
        todo = []
        for n in team:
            lv, want = champs[n].get("level"), (60 if champs[n]["roles"] & key else 50)
            if lv is None:
                todo.append(f"{n} (level not read yet)")
            elif lv < want:
                todo.append(f"{n} {lv}→{want}")
        if todo:
            out.append("- *To level (Bibi: nuker, CC and reviver at 60, the rest 50):* " + "; ".join(todo))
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
