# Raid Team Plan — Murali

Updated 2026-12-07 (role-based rewrite). Names only: stats and levels are ignored, per the user.
**Priority modes: Hydra, Demon Lord, Chimera, Faction Wars.** Arena and dungeons come after.

**How these teams are chosen now.** Every owned champion's AyumiLove guide was read: ability list plus
star ratings for each mode, 201 of 201 pages (`data/kits/`, Oct 2026 pages). Each mode has a list of roles its
boss demands. For Hydra the list comes from HellHades' guides to each head. A pick has to cover a role the team still needs,
and AyumiLove's star rating for that mode breaks ties. For meta teams from YouTube, the pipeline works out *why* each champion is there (its roles).
Then it names the owned champion that covers those roles (`pipeline/runs/<date>/substitutes.md`). The generator
is `pipeline/roles.py`, and its full output with every alternative is in `plan/role-teams.md`.

## Relics
- **Cat's Gaze → Siegfrund the Nephilim.**
  - What HellHades' relic tier list (updated Jan 2026) says: "Best use: any non-HP-based direct damage dealer. Watch out for champions with built-in Ignore Defence, since going above 100% gives no benefit." It lists **Siegfrund** under "Good on".
  - Siegfrund hits on ATK (multipliers 2–6 ATK). His built-in Ignore DEF is 50% on one skill only, so the relic still adds value.
  - He is in more priority teams than anyone else who could hold it: Hydra Key 1, Chimera A, the Sacred Order crypt, and leading Arena B.
  - Runner-up: **Fahrakin the Fat** (4.3/7.3 ATK, no built-in Ignore DEF, so every stack counts). Pick him if Demon Lord damage matters more to you than everything else.
  - Weaker fits: Ezio (built-in 35%, plus a bonus hit that already ignores 100%) and Legate Teox (built-in up to 50%).
  - **Until Siegfrund is levelled:** he's level 8 in the 2026-12-06 recording, so leave Cat's Gaze on its current holder or put it on Ezio (level 60, awakened 5). Move it once Siegfrund is built.
- **Wand of Submission ×3:** Tuhanarak, Dorothy Gale, Visix the Unbowed (arena). Unchanged.

---

## Hydra — 3 keys, 18 different champions
What the heads demand (HellHades head guides):
- Mischief redirects 75% of hits unless **Hexed**.
- Torment True-Fears anyone attacking without **Veil**.
- Decay is the only head that can be **Provoked**, and Provoke stops its cleanse and Life Barrier.
- Wrath needs **Decrease ATK** before 15 Vengeance stacks (+ shields or Block Damage for the hit).
- Blight's Poison Cloud needs **Block Buffs** or **HP Burn**.
- Suffering's Reflect and Ally Protection need **Block Buffs**.

Block Buffs is the MVP role on four of the six heads. Every key below covers all six heads.

| Key | Team | Hex | Veil | Provoke | Dec ATK | Block Buffs | Revive / cleanse |
|---|---|---|---|---|---|---|---|
| 1 | Searsha the Charred, Siegfrund the Nephilim (Cat's Gaze), Theimios the Everdrinker, Tuhanarak, Geomancer, Pythion | Searsha | Theimios | Theimios | Tuhanarak | Searsha, Tuhanarak | Siegfrund, Pythion / Siegfrund, Tuhanarak, Pythion |
| 2 | Mighty Ukko, Underpriest Brogni, Ezio Auditore, Wallmaster Othorion, Brewguard Jeroboam, Stonebound Thisbe | Thisbe | Ezio | Jeroboam | Ukko, Othorion, Thisbe | Ukko, Othorion, Thisbe | Ukko / Brogni, Jeroboam |
| 3 | Gaellut Son of the Pact, Rector Drath, Lysanthir Beastbane, Fahrakin the Fat, Dhukk the Pierced, The Scarecrow | Lysanthir | Drath | Dhukk | Drath, Dhukk | Gaellut | Drath, Scarecrow / Gaellut |

**No duplicate copies are built (user's choice).** Your second Mighty Ukko and second Pythion stay unbuilt. To change that, set `build_duplicates` in `pipeline/config.json`.

Damage per key:
- **Key 1:** Searsha's HP Burn, Geomancer's Weaken + HP Burn, Theimios' poisons, Siegfrund's ally attacks with Cat's Gaze, Ursala's Increase ATK.
- **Key 2:** Ezio's Decrease DEF + poison, Othorion's ally attack + Enemy Max HP, Brogni's Increase ATK + HP Burn. No Weaken in this key.
- **Key 3:** Fahrakin's Decrease DEF + poison + HP Burn + ally attack, Lysanthir's Weaken, Dhukk's Decrease DEF.

ACC targets: ~410 for Nightmare, ~265 for Hard. All three keys now carry an ACC aura (Key 1 Theimios/Tuhanarak, Key 2 Thisbe, Key 3 **The Scarecrow**, who is awakened 3 and also gives ACC + RES and cooldown cuts). Awakening (red stars from the 2026-12-06 recording) breaks ties between equal picks: Pythion (awakened 1) took Ursala's Key 1 slot, and Scarecrow (awakened 3) took Pythion's Key 3 slot.

**Video-backed alternative.** EPYRE Cob's Nightmare team ("WE 4X'd HIS CLAN BOSS DAMAGE!", 6d) is Lamasu, Bayek, Mavara, Cowardly Lion, Tin Woodman, Uugo. Rebuilt by role from your roster:
- **The Tin Woodman** and **The Cowardly Lion** stay as they are.
- **Tuhanarak** replaces Lamasu (Block Buffs, cleanse, Decrease ATK).
- **Theimios** replaces Bayek (Veil, Provoke, ACC aura; loses Decrease ACC).
- **Rector Drath** replaces Mavara (Perfect Veil, revive).
- **Gaellut** replaces Uugo (Block Buffs, Decrease DEF, cleanse; loses Block Damage and revive).

It's 6 of 6 owned, but it takes four champions out of Keys 1 and 3. Try it as Key 1 if the generated Key 1 underperforms. Then the leftovers (Searsha, Siegfrund, Geomancer, Pythion, Lysanthir, Fahrakin, Dhukk, Scarecrow…) re-form Key 3.

Bench, by role: Hex → none spare. Veil → none spare. Provoke → Skeuramis, Vogoth. Block Buffs → none spare. Damage → Teodor, Legate Teox, Dorothy Gale, Tin Woodman, Vestele (Hydra 5★, Weaken).

## Demon Lord — killable, Quick Battle (no speed tune)
**Team:** Fahrakin the Fat, Underpriest Brogni, Fayne, Khamir Scald-eye, Ezio Auditore.
- Fahrakin (Demon Lord 5★, awakened 4): Decrease DEF, poison, HP Burn, Increase ATK, ally attack. The engine of the team, but **he's level 9**, so level him first.
- Fayne (Demon Lord 5★, awakened 2, level 40): Decrease DEF + Weaken + Decrease ATK + poison. She was missing from the first roster read; the 2026-12-06 recording shows her.
- Brogni (Demon Lord 5★): Increase ATK, HP Burn, Block Debuffs (stops the AoE stun), cleanse, shield, heal.
- Khamir (Demon Lord 4★, awakened 3, level 60): Increase ATK + Increase DEF, heal, revive, Turn Meter, SPD aura.
- Ezio (Demon Lord 4★, awakened 5, level 60): Decrease DEF, poison + Poison Sensitivity.
- The previous pick, Ursala, Jintoro and Frozen Banshee, still works. Jintoro is level 9; Frozen Banshee is level 60 and awakened 2, the best bench swap.

Swaps: **Rhazin Scarhide** (Demon Lord 5★: Decrease DEF + Weaken + ally attack, and since Nov 2026 allies take 15% less damage from bosses) for Jintoro. **Teodor** (Demon Lord 5★, poisons + ACC aura) if poisons miss. **Vestele** (Demon Lord 5★, Weaken + Unkillable) if the team dies early.
Previous team, still fine: Tin Woodman (Demon Lord 5★), Tuhanarak, Brogni, Dorothy, Vestele.

## Chimera — path to Embrys
Chimera punishes debuffs and strips buffs, so the role-built team leans on Block Debuffs, shields, revives and cleanse.
- **Option A (role-built):** Siegfrund the Nephilim, Ruella, Brewguard Jeroboam, Khamir Scald-eye, Pythion.
  - Siegfrund: Block Debuffs, revive, cleanse, Block Damage, ally attack. **Level 8**: not usable until he's built; Tuhanarak (Chimera 5★, level 60) holds the slot until then.
  - Ruella (awakened 1): Decrease DEF + Weaken + Increase ATK.
  - Jeroboam: shield, cooldown reset, buff extend.
  - Khamir (awakened 3): revive, heal, Increase ATK + DEF, Turn Meter.
  - Pythion (awakened 1): Block Debuffs, cleanse, heal, revive.
- **Option B (video titles):** Dorothy Gale, The Scarecrow, Godseeker Aniri, Ezio Auditore, The Cowardly Lion. This is the Oz Quick Battle style ("SCARECROW Chimera Quick Battle Team!", Bronko, 1mo). Scarecrow brings cooldown cuts + ACC/RES. Lion brings Counterattack/Reflect.
- Cold Brew's UNM team (2d), rebuilt by role:
  - Elva → **Pythion** (Block Debuffs, cleanse, heal, revive, Turn Meter: a full match).
  - Marius → **Tuhanarak** (Increase DEF).
  - Helicath → **Kunoichi** (Block Damage, Weaken).
  - Riho and Lydia could not be looked up, so their slots stay open.
- Try Option A first. Its Chimera star ratings are higher and it covers more of the survival roles.

---

## Faction Wars (Normal) — road to Lydia
Lydia comes at 945 stars (15 crypts × 63). As of 2026-12-07 you have 715. Crypts at 63/63: Lizardmen, High Elves, Ogryn Tribes, Sylvan Watchers. **Argonites has no crypt in 2026.**
Teams are built only from champions of that faction (faction per AyumiLove), picked by Faction Wars rating + roles (crowd control, turn meter, heal, revive, cleanse, Decrease DEF). King Vegeta has a "100% FREE-TO-PLAY … STAGES 1–21 (NORMAL) FULL CLEAR" for almost every crypt (last 2 weeks). Watch the one for a crypt before running it.

| Crypt | Stars | Team | Gap to watch |
|---|---|---|---|
| Barbarians | 55 | Scyl of the Drakes, Valeria, Fahrakin the Fat, Baroth the Bloodsoaked, Armina | Video-verified: Nub Raids' Stage 21 (13d) runs Scyl + Valeria; No gap |
| Sacred Order | 56 | Siegfrund the Nephilim, Mordecai, Ezio Auditore, Inquisitor Shamael, Hope | No gap |
| Dwarves | 49 | Underpriest Brogni, Geomancer, Fodbor the Bard, Conellia, Melga Steelgirdle | No revive |
| Banner Lords | 46 | Dorothy Gale, Archmage Hellmut, Ursala the Mourner, Giscard the Sigiled, Lordly Legionary | No cleanse |
| Knights Revenant | 45 | Skeletor, Doompriest, Miscreated Monster, Dawncaller Sabitha, Whisper | No gap |
| Dark Elves | 42 | Madame Serris, Visix the Unbowed, Pain Keeper, Crimson Helm, Coldheart | No cleanse |
| Undead Hordes | 41 | Mausoleum Mage, Nethril, Anax, Elegaius, Vogoth | No revive |
| Skinwalkers | 40 | Yuzan the Marooned, The Cowardly Lion, Mighty Ukko, Fayne, Hoforees the Tusked | No gap |
| Shadowkin | 37 | Lady Kimi, Jintoro, Toragi the Frog, Hotatsu, Tomoe | No revive, no cleanse |
| Orcs | 27 | Gaellut Son of the Pact, Tagoar, Old Hermit Jorrg, Kreela Witch-Arm, Dhukk the Pierced | No gap |
| Demonspawn | 25 | Alure, Tainix Hateflower, Peydma, Magnarr, Fellhound | No revive, no cleanse |

Order: Barbarians and Dark Elves first (open now, and +15 stars ends reward part 14 at 730). Then Sacred Order, Dwarves and Banner Lords. Demonspawn and Orcs are the long poles.

---

## Arena (lower priority)
- **Offence A:** Dorothy Gale (lead), Tuhanarak, Folan Silverhart, Vestele Riverthorn.
- **Offence B:** Siegfrund the Nephilim (lead), Mighty Ukko, The Cowardly Lion, Visix the Unbowed. Visix's Provoke bypasses Mercurial's Total Guard.
- **Defence:** Tuhanarak, Underpriest Brogni (RES build), Visix the Unbowed, Mighty Ukko.
- Theimios is a recent Provoke + poison arena piece (EPYRE Cob, 7d), but he is in Hydra Key 1. Arena doesn't lock champions, so use him in both.

## Dungeons (lower priority)
| Dungeon | Team |
|---|---|
| Hard Fire Knight | Unverified. Video team: Thor Faehammer, Grand Oak Padraig, Coldheart, Mad Hatter, Fenax (you own Coldheart and Fenax). Until checked: Criodan the Blue, Blizaar the Howler, Yakarl the Scourge, Legate Teox, Pythion |
| Hard Ice Golem | Searsha the Charred solo ("SOLO Ice Golem Hard 10!", SnackBox, 3w). Fallback: Geomancer, Mordecai, Skraank, Archmage Hellmut, Tuhanarak (HP Burn) |
| Hard Dragon | Teodor, Venomage, Madame Serris, Pythion, Ezio |
| Hard Spider | Khamir, Mordecai, Geomancer, Siegehulk, Wallmaster Othorion |

## Build order: champions that serve the most priority teams first
Levels and awakening come from the 2026-12-06 recording (`data/account-snapshots/2026-12-07-collection.md`). Teams are still chosen by role; levels only say who needs building.

1. **Fahrakin the Fat** (level 9, awakened 4): Hydra K3, Demon Lord (the engine), Barbarians. The cheapest big gain: he's already awakened.
2. **Siegfrund the Nephilim** (level 8, Cat's Gaze): Hydra K1, Chimera A, Sacred Order, arena.
3. **Underpriest Brogni** (level 60, not awakened): Hydra K2, Demon Lord, Dwarves. Awaken him first when soulstones allow.
4. **Gaellut, Son of the Pact** (level 1) and **Dhukk the Pierced** (level 9): Hydra K3's Block Buffs and Provoke, plus Orcs.
5. **Searsha the Charred** (level 9): Hydra K1's Hex + Block Buffs.
6. **Mighty Ukko** (one copy only, level 50): Hydra K2 (Block Buffs, Decrease ATK, revive, Block Damage), Skinwalkers.
7. **The other Hex / Veil / Provoke carriers** (level 50–60, need awakening rather than levels): Lysanthir, Stonebound Thisbe, Theimios, Rector Drath, Brewguard Jeroboam. Ezio is done (level 60, awakened 5).
8. **Fayne** (level 40): Demon Lord. **Valeria** (level 9) + **Scyl**: Barbarians.
9. Ruella (level 40) for Chimera A. Then Faction Wars gaps after that, crypt by crypt in the order above.

**No duplicates:** don't feed books, gear or masteries to second copies (Mighty Ukko #2, Pythion #2) for now.

**Fusion tokens (3):** Gnut (PvE boss farmer) or Lord Entertainer Fabian (PvP). Don't spend them on champions you already own.

## Sources
- AyumiLove guide for every owned champion (abilities + mode ratings): `data/kits/*.json`, `data/kits.json`
- Hydra heads: https://hellhades.com/hydra-clan-boss-heads/ and https://hellhades.com/hydra-guide-the-head-of-mischief/ (likewise -torment, -suffering, -blight, -wrath, -decay)
- Video teams + role substitutes: `pipeline/runs/2026-12-07/feasibility.md`, `pipeline/runs/2026-12-07/substitutes.md`
- Cat's Gaze holders: https://hellhades.com/raid-shadow-legends-relic-tier-list/
- Rhazin rework: https://hellhades.com/rhazin-scarhide-champion-spotlight/
