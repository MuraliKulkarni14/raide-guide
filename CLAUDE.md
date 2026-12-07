# Raid: Shadow Legends planner — Murali's account

This folder is a team-planning workspace for one Raid: Shadow Legends account. Use it to answer
"what is my best team for X", plan builds, and keep the roster and plan current.

## Files

| File | What it holds |
| --- | --- |
| `data/roster.csv` | Every champion owned (257 rows): name, rarity, faction, affinity, stars, level, total stats (base + gear), and how each stat was read |
| `data/roster.json` | Same roster as JSON, for scripts |
| `data/roster.md` | Same roster as readable tables, grouped by rarity |
| `plan/team-plan.md` | Current teams for arena, clan bosses, dungeons and Faction Wars, plus build order |
| `plan/account-state.md` | Relics, fusion tokens, goals and progress that are not in the roster |

Duplicate copies of a champion are separate roster rows.

## How the roster was made (trust levels)

- Read from an in-game screen recording on 2026-12-06. `total` = base + gear bonus.
- `check = "verified by eye"`: the stat panel was checked manually. Trust these.
- `check = "OCR"`: machine-read from video. Usually right; can be off by a digit.
- `check = "OCR - check X"`: that stat failed a sanity check and is blank. Ask the user to confirm.
- Rarity `"Epic or Rare"`: the in-game 4-star section mixed epics and rares.
- Faction is blank where it was not looked up. Visix the Unbowed was added later and has no stats.
- When the user gives new stats or levels, update `data/roster.csv` and `data/roster.json` together.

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

## Answer style

- Lead with the team, then one line per champion on what it brings (buffs/debuffs), then the key stat targets.
- Flag when a recommended champion is under-levelled or has OCR-flagged stats.
