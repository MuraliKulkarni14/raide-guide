# Faction content plan (from 2026-12-09)

The user cleared Nightmare Hydra with all 3 keys on 2026-12-08 (played by hand, three runs). The focus moves to content that needs **many factions**: Faction Wars (Normal, then Hard), Cursed City, and the coming faction **Talent Tree**.

## 1. Faction Wars: finish Normal, because Hard and Lydia are locked behind it
Stars on 2026-12-07: 715 / 945 (15 crypts × 63). Four crypts are done. Hard mode and Lydia the Deathsiren need every Normal crypt at 63.

**What every crypt team needs** (EPYRE Bibi, "GET LYDIA FAST! The ULTIMATE Factions Wars Guide", Sep 2026; notes in `research/2026-12-08-videos/fw-guide-epyre-bibi.md`):
- 1–2 **nukers** (AoE wave clear): 100% crit rate, 100%+ crit damage, 180+ SPD.
- At least 1 **crowd control** champion: Stun, Provoke, skill lock, Freeze or True Fear. Waves bring Maneaters, revivers and Block Debuffs.
- 1–2 **supports**, at least one a **reviver**: 3 stars means nobody may die. Supports want 180–200 SPD and 50k+ HP.
- Levels: **3 at 60 (nuker, CC, reviver) + 2 at 50** clears stage 21.
- **Stage 21 boss** (e.g. Mirrorer) ignores DEF and swaps HP with your highest-HP champion. Counter it with HP, Turn Meter reduction, steady heals or shields and a reviver.
- **Gear is free to swap.** Make 4 global presets (fast reviver, tanky support, ACC debuffer, crit nuker) and move them to whichever crypt is open. Useful sets: Regeneration or Immortal, Divine Life or Bolster, Lifesteal on nukers, Provoke/Stun/Reflex on champions with no CC. These farm from Fire Knight, Dragon and Ice Golem.
- **Don't skip crypt days** when a Progress Mission needs a stage: each crypt opens only on set weekdays.

**Order and who to level** (teams from `pipeline/roles.py`, now with Bibi's nuker/CC/reviver musts, preferring champions already levelled; full lists in `plan/role-teams.md`):

**Stars on 2026-12-13: 730 / 945** (screenshots `data/account-snapshots/2026-12-13-fw-map-*.png`). That's reward-chain part 15/21; the next chest is at 735, and Lydia is at 945. Done: Lizardmen, High Elves, Ogryn Tribes, Sylvan Watchers, Sacred Order. Since 2026-12-07: Sacred Order +7, Knights Revenant +3, Demonspawn +3, Dwarves +2.

Sorted by **when the crypt opens next**, so nothing waits a week:

| Crypt | Stars | Missing | Opens (from 2026-12-13) | Team | To level |
|---|---|---|---|---|---|
| Dwarves | 51 | 12 | **open now** (9h 37m left) | Fodbor, Brogni, Geomancer, Morag, Keeyra | Fodbor 9→60. No reviver: Brogni's shields and heals carry it |
| Skinwalkers | 40 | 23 | **open now** (9h 37m left) | Cowardly Lion, Yuzan, Mighty Ukko, Fayne, Bowf | Ukko 50→60 + A3 books; Fayne level not read |
| Barbarians | 55 | 8 | in 9h 37m | Scyl, Armina, Tuhanarak, Fahrakin, High Khatun | Scyl, Armina 50→60; Fahrakin 9→50 |
| Banner Lords | 46 | 17 | in 9h 37m | **Joan the Luminant**, Dorothy, Tin Woodman, Lady Annabelle, Giscard | Joan 31→60, Giscard 23→60 |
| Orcs | 27 | 36 | in 2d | **Kro'khad** (new), Gaellut, Zargala, Tagoar, Old Hermit Jorrg | Kro'khad 22→60, Tagoar 50→60, Gaellut 23→60 |
| Shadowkin | 37 | 26 | in 4d | Toragi, Hotatsu, Kinagashi, Nogoryo, Fenshi | Kinagashi 23→60, Nogoryo 14→60 |
| Knights Revenant | 48 | 15 | in 5d | Dawncaller Sabitha, Skeletor, Skullcrown, Arix, Whisper | Sabitha, Skeletor, Arix 50→60 |
| Dark Elves | 42 | 21 | in 5d | **Mithrala** (new), Coldheart, Madame Serris, Pain Keeper, Kael | Mithrala 22→60, Serris 50→60 |
| Undead Hordes | 41 | 22 | in 5d | **Blood Marchioness Mina**, Mausoleum Mage, Scarecrow, Anax, Vogoth | Scarecrow 42→60, Vogoth 50→60, Mausoleum Mage 40→50. Mina 1→60 only if the crypt stalls (she needs to die to reach her damage form) |
| Demonspawn | 28 | 35 | in 1w 3d | Alure, **Gracchos** (new), Peydma, Magnarr, Souldrinker | Alure, Souldrinker 40→60; Magnarr 9→60; Peydma 9→50. No reviver or cleanse yet |

**Levelling queue, ordered by crypt opening:** Armina and Scyl (Barbarians, in 9h) and Joan (Banner Lords, in 9h) first. Then Zargala and Tagoar before the Orcs open in 2 days. Then Skeletor, Sabitha and Arix before Knights Revenant opens in 5 days.
Rule of thumb: the cheapest stars first (Sacred Order, Barbarians, Dwarves), then the big level-up crypts. Orcs and Demonspawn are the long tail; a pull or fusion from those factions shortens it most.

## 2. Cursed City (Sintranos)
(BuzzRSL, "Use ANY Champion to Beat the Cursed City!", Jul 2026; notes in `research/2026-12-08-videos/cursed-city-buzzrsl.md`)
- Districts: Cobble Market, Deadrise and Plagueholm, then Soulcross in the middle, ending at Amius and Karnage. Keys found in the outer districts open the gates.
- **Normal rewards include the Merciless set** ("the single best damage gear set"). **Hard** gives Remnants (Mythical summons) and Eternal coins.
- Each stage restricts picks by **role, rarity, faction or affinity**. That's why a wide roster (212 champions) matters more than a deep one.
- Buzz's approach is universal gear over specific champions. **Golden Elixir** accessory + **Regeneration** handles many-hit bosses (Scarab King, Dreadhorn). **Regeneration + Mercurial** solos Hard Ice Golem through its Heal Reduction. **Warmaster** finishes inside turn limits. Decrease SPD + Heal Reduction handles Fire Knight, no Freeze needed. A 100k-HP champion in Regeneration with positive affinity handles Sand Devil.
- More stage-by-stage free-to-play guides are on YouTube (Gypka, King Vegeta, SMZ Plays, Ja3 Raid, Nov–Dec 2026). Pull the matching video once we know which stage you're stuck on.

## 3. Something new: the faction Talent Tree and the Abyss Devourer
(Plarium, "What's Next in RAID? Episode 11", Dec 2026; no release dates given; notes in `research/2026-12-08-videos/whats-next-ep11-plarium.md`)
- The **Talent Tree** (Great Hall) has four paths, one per faction alliance:
  - **Telerian League** (Banner Lords, High Elves, Sacred Order, Barbarians): 58 owned, 11 at level 60, 8 at 50–59.
  - **Gaellen Pact** (Ogryn Tribes, Lizardmen, Skinwalkers, Orcs): 49 owned, 6 at 60, 12 at 50–59.
  - **The Corrupted** (Demonspawn, Undead Hordes, Dark Elves, Knights Revenant): 54 owned, 5 at 60, 12 at 50–59.
  - **Nyresan Union** (Dwarves, Shadowkin, Sylvan Watchers, Argonites): 50 owned, 5 at 60, 11 at 50–59.
- Nodes give stat and mastery-like boosts to a whole alliance in particular modes. Milestone pins boost an alliance in every mode; they come from the clan shop, events, or **unbinding duplicate Legendaries**. Your duplicate copies may finally have a use there.
- Talent resources come from the **Abyss Devourer**: a 3-player live co-op boss (level 37+), 2 champions each, 3 auras, 30 boss turns.
- **What this means now:** every Faction Wars level-up also feeds an alliance. Telerian League is your deepest and the natural first path, but wait for the release before spending.

## Joan the Luminant (new Mythical, 2026-12-11)
Banner Lords, Magic, Telerian League. AyumiLove (`data/kits/joan-the-luminant.json`): Hydra 5★, Faction Wars 5★, Dragon Hard 5★, Floors 5★, Arena Offense 5★, Demon Lord 4★, Chimera 4★.
- **Base Form is a support.** Her A1 heals all allies, scaled on RES and 5% of their max HP. Her A2 cleanses all allies, gives them +50% ATK and +50% RES and 15% Turn Meter. Her A3 revives one ally at 75% HP with Unkillable and an Instant Turn. Her passive gives the team +15% damage against enemies with lower RES than theirs, and fires a revive or cleanse whenever an **enemy** revives.
- **Alternate Form is a nuker.** AoE hits plus double-damage counterattacks. Pierced By Light steals 25% Turn Meter from all enemies (can't be resisted) and gives her Block Damage. Seraphic Swoop ignores Shield, Block Damage and Unkillable, and places Block Revive.
- **Aura:** +80 RES for allies in all battles.
- **Build:** RES is in every one of her damage and heal formulas, so build ATK + RES + HP, not ACC.
- **Where she goes:**
  - She leads the **Banner Lords** crypt as nuker + reviver + cleanser in one slot.
  - She fits **Hydra** (5★): cleanse + revive + Block Damage.
  - She counters **enemy revivers** (Faction Wars waves, Arena).
- **Mythical tomes:** Base Form A2 (Symbol of Hope) and A3 (Faith Restored) take 1 tome each, cooldown 4→3. That's the best 2 tomes on the account after Siegfrund's Base Form.

## Legendary skill books for Faction Wars (2026-12-13)
*Tomes go to a random unmaxed skill (user, 2026-12-14): the order below picks champions; the skill notes only show what their books can buy. Queue: `plan/build-priority.md`.*
Scarecrow is fully booked (user, 2026-12-13). Next:
1. **Mighty Ukko** (Skinwalkers reviver, 10 books). **A3 Ukko's Mercy first: 2 books, cooldown 6→4.** It revives *all* allies with Block Damage plus 30% SPD, and 3 stars means no deaths. Then A2 (4 books: buff strip and Block Buffs chance +25%, damage +20%), then A1 (4 books). He also sits in Hydra Key 2 and needs 50→60.
2. **Skeletor** (Knights Revenant crowd control, awakened 5, 13 books). A2 Skull Comet first: Petrification chance +25%, cooldown 5→3. Then A3: cooldown 5→3, steal chance +25%.
3. Not read yet: Scyl of the Drakes, Arix, Keeyra the Watcher. Send their skill screens before booking them.
The other Legendaries in the remaining crypt teams (Dorothy, Tin Woodman, Tuhanarak, Brogni, Cowardly Lion) are already maxed. Kreela and Nethril are level 9, so books on them can wait.
