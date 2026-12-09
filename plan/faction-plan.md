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

| Crypt | Stars missing | Team | To level |
|---|---|---|---|
| Sacred Order | 7 | Siegfrund, Missionary, Ezio, Godseeker Aniri, Mordecai | Missionary 40→60, Mordecai 48→50 |
| Barbarians | 8 | Scyl, Armina, Tuhanarak, Fahrakin, High Khatun | Scyl, Armina 50→60; Fahrakin 9→50 |
| Dwarves | 14 | Fodbor, Brogni, Geomancer, Morag, Keeyra | Fodbor 9→60. No reviver: Brogni's shields and heals carry it |
| Banner Lords | 17 | Dorothy, Tin Woodman, Ursala, Lordly Legionary, Lady Annabelle | Ursala 50→60, Legionary 27→50 |
| Knights Revenant | 18 | Dawncaller Sabitha, Skeletor, Skullcrown, Arix, Whisper | Sabitha, Skeletor, Arix 50→60; Skullcrown level not read |
| Dark Elves | 21 | Madame Serris, Coldheart, Pain Keeper, Crimson Helm, Kael | Serris 50→60, Crimson Helm 16→60 |
| Undead Hordes | 22 | Nethril, Mausoleum Mage, Scarecrow, Anax, Vogoth | Scarecrow 44→60, Vogoth 50→60, Mausoleum Mage 40→50, Nethril 9→60 |
| Skinwalkers | 23 | Cowardly Lion, Yuzan, Mighty Ukko, Fayne, Bowf | Ukko 50→60; Fayne level not read |
| Shadowkin | 26 | Toragi, Hotatsu, Kinagashi, Nogoryo, Fenshi | Kinagashi 23→60, Nogoryo 14→60 |
| Orcs | 36 | Gaellut, Zargala, Tagoar, Old Hermit Jorrg, Kreela | Gaellut 1→60, Kreela 9→60, Zargala and Tagoar 50→60 |
| Demonspawn | 38 | Alure, Fellhound, Peydma, Magnarr, Souldrinker | Alure, Souldrinker 40→60; Magnarr 9→60; Peydma 9→50. No reviver or cleanse yet |

The star counts are from 2026-12-07. Send a new Faction Wars screen and this table gets re-sorted.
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
