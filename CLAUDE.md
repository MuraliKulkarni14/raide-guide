# Raid: Shadow Legends planner — Murali's account

This folder is a team-planning workspace for one Raid: Shadow Legends account. Use it to answer
"what is my best team for X", plan builds, and keep the roster and plan current.

## Files

| File | What it holds |
| --- | --- |
| `data/roster.csv` | Every champion owned, **names only** (215 unique): name, rarity, faction, copies, awakening (0-6, from red stars) |
| `data/roster.json` | Same roster as JSON, for scripts |
| `data/roster.md` | Same roster as a readable list, grouped by rarity |
| `plan/team-plan.md` | Current teams for arena, clan bosses, dungeons and Faction Wars, plus build order |
| `data/kits.json`, `data/kits/` | AyumiLove guide data for every owned champion: ability tags, role, faction, per-mode star ratings, skill text |
| `plan/role-teams.md` | Generated role-based teams (Hydra keys, Demon Lord, Chimera, FW per crypt) from `pipeline/roles.py` |
| `data/souls.md`, `data/souls.json` | Altar of Souls collection (113/130 souls by rarity) and soul currencies, 2026-12-06 |
| `data/account-snapshots/*-skills.md` | Skill-book levels per champion from Tavern recordings (`pipeline/skill_reader.py`) |
| `plan/faction-plan.md` | Faction Wars crypt order and level-ups, Cursed City approach, faction Talent Tree (from 2026-12-09) |
| `plan/build-priority.md` | The one ordered build queue: levels, tomes, relic, gear (from 2026-12-14) |
| `plan/relics-and-stats.md` | Relic assignments, unused relics, real stats and stat targets (from 2026-12-22) |
| `plan/account-state.md` | Relics, fusion tokens, goals and progress that are not in the roster |

Duplicate copies of a champion are separate roster rows. **Don't plan around second copies** (user, 2026-12-07: building duplicates wastes resources for now); `pipeline/config.json` `build_duplicates: false`.

## Roster (names only)

- From an in-game screen recording on 2026-12-06, plus Visix the Unbowed added later.
- On 2026-12-07 the user asked to drop stats and keep names. Ignore levels and stats when suggesting teams; the old stat data is in git history (commit 0f3828c and earlier) if ever needed.
- **Awakening levels matter** (user, 2026-12-07): `data/roster.csv` has an `Awakening` column (0-6 stars; blank = not recorded yet). When recorded, prefer awakened champions between otherwise equal picks, weigh awakening for Hard dungeons, and put champions in the most priority teams first in line to awaken. `pipeline/roles.py` already uses the column. Second copies are never awakened (no duplicates).
- "Epic or Rare" = the 4-star section of the recording mixed the two; faction is blank where not looked up.

## Game rules to respect

- **Hydra:** 3 keys per week, 6 champions per battle, and each champion can fight only one Hydra battle per week. So the 3 keys need 18 different champions. Duplicate copies count as different champions. Nightmare needs about 410 ACC on debuffers (Hard ~265, Normal ~215).
- **Demon Lord:** the user wants a **killable team for Quick Battle**, not a Maneater speed-tuned unkillable team. Quick Battle unlocks after one key deals top-chest damage.
- **Chimera:** strips buffs and punishes debuffs; Block Debuffs, shields and revives matter. Embrys the Anomaly is the final Chimera reward and is a user goal.
- **Arena:** the user wants modern debuffer-led teams. Mercurial's Total Guard was nerfed (Provoke bypasses it; the December 2026 update stops the 9-piece refresh), so a Provoker (Theimios, Visix) is valuable.
- **Hard dungeons:** Dragon, Spider, Fire Knight and Ice Golem each have 10 Hard stages after Stage 25. Awakened champions deal more and take less damage there. Hard Ice Golem is immune to Poison (use HP Burn); Hard Spider and Dragon are immune to Decrease SPD and Turn Meter reduction.
- **Faction Wars:** finishing every Normal crypt (21 stages x 3 stars = 63 per crypt) gives Lydia the Deathsiren and unlocks Hard mode.

## How to research (user's standing instructions)

- Use **current** data (late 2026). The user rejected advice that matched the meta of 1-2 years ago.
- Prefer each champion's **own** page over "top picks" articles, which go stale.
  - AyumiLove champion pages (`ayumilove.net/raid-shadow-legends-<name>-skill-mastery-equip-guide/`) give 1-5 star ratings per mode and were updated Oct 2026.
  - HellHades champion pages (`hellhades.com/raid/champions/<name>/`) have current kits, but their ratings load by script and may not be readable.
- Check recent YouTube videos and Plarium patch notes (forum.plarium.com, RAID on X) for changes after Oct 2026.
- Cite the source for each rating or claim. Say plainly when something could not be checked.
- Only recommend champions that are in `data/roster.csv` unless the user asks about pulls or fusions.
- **Consider synergy before recommending a team** (user, 2026-12-07). Roles first: a team must cover the mode's needs. Then prefer the champions that work together, judged from kit text: team-up attacks firing debuffing A1s, poison/HP Burn detonators, Veil-dependent debuffs, cooldown cutters, the Oz four and partner passives. Avoid stacked HP Burners. `pipeline/roles.py` scores this and lists the pairs; say the synergy in one line per team.
- **Current focus** (user, 2026-12-09): Nightmare Hydra is done (all 3 keys, 2026-12-08). Focus is now **multi-faction content**: finish Faction Wars Normal (unlocks Hard + Lydia), Cursed City, and the coming faction Talent Tree. Plan: `plan/faction-plan.md`.
- **Hydra keys need two real damage dealers** (EPYRE Bibi, Nov 2026), so one can free the other when devoured. `roles.py` has a sourced `DEALERS` list; add to it only with a source.
- **Next steps the user wants answered** (2026-12-08): who to level to 60, who to book (and which skill), masteries and gear. Masteries progress is coming from the user.
- **Cat's Gaze goes to the best account-wide nuker**, never to a single mode's or crypt's nuker (user, 2026-12-14). Currently The Tin Woodman (2026-12-22; Othorion takes an Irethi Coronet instead). **The user's own results beat ratings:** Siegfrund was weak Hydra damage; Folan, Othorion, Tin Woodman and Lion were strong.
- **Don't call a champion top-tier from AyumiLove stars alone** (2026-12-22: Mina averaged 4.24 there, but recent reviewers rate her C). Cross-check with a recent tier list or review, and read how she changes form.
- **Skill tomes level a random unmaxed skill** (user, 2026-12-14): recommend which *champion* gets tomes, never which skill. The single ordered to-do list is `plan/build-priority.md`. Keep it current.
- **Pick by role, not by name** (user's instruction, 2026-12-07): work out what a mode demands (e.g. the Hydra heads' Hex / Veil / Provoke / Decrease ATK / Block Buffs needs), find out *why* each champion in a meta team is there, and replace missing ones with owned champions covering the same roles. Use `data/kits.json` and `pipeline/roles.py`.

## Answer style

- Lead with the team, then one line per champion on what it brings (buffs/debuffs), then the key stat targets.
- Say which recent source (video title + age, or page) backs each pick.
