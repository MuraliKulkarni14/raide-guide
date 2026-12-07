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
| 1 | Searsha the Charred, Siegfrund the Nephilim (Cat's Gaze), Theimios the Everdrinker, Tuhanarak, Geomancer, Ursala the Mourner | Searsha | Theimios | Theimios | Tuhanarak, Ursala | Searsha, Tuhanarak | Siegfrund, Ursala / Siegfrund, Tuhanarak |
| 2 | Mighty Ukko, Underpriest Brogni, Ezio Auditore, Wallmaster Othorion, Brewguard Jeroboam, Stonebound Thisbe | Thisbe | Ezio | Jeroboam | Ukko, Othorion, Thisbe | Ukko, Othorion, Thisbe | Ukko / Brogni, Jeroboam |
| 3 | Gaellut Son of the Pact, Rector Drath, Lysanthir Beastbane, Fahrakin the Fat, Dhukk the Pierced, Pythion | Lysanthir | Drath | Dhukk | Drath, Dhukk | Gaellut | Drath, Pythion / Gaellut, Pythion |

**No duplicate copies are built (user's choice).** Your second Mighty Ukko and second Pythion stay unbuilt. To change that, set `build_duplicates` in `pipeline/config.json`.

Damage per key:
- **Key 1:** Searsha's HP Burn, Geomancer's Weaken + HP Burn, Theimios' poisons, Siegfrund's ally attacks with Cat's Gaze, Ursala's Increase ATK.
- **Key 2:** Ezio's Decrease DEF + poison, Othorion's ally attack + Enemy Max HP, Brogni's Increase ATK + HP Burn. No Weaken in this key.
- **Key 3:** Fahrakin's Decrease DEF + poison + HP Burn + ally attack, Lysanthir's Weaken, Dhukk's Decrease DEF.

ACC targets: ~410 for Nightmare, ~265 for Hard. Keys 1 and 2 have an ACC aura (Theimios/Tuhanarak, Thisbe). **Key 3 has none.** If its debuffs miss, swap Fahrakin for **Teodor the Savant**: you get an ACC aura and poisons, and Decrease DEF is still there from Gaellut and Dhukk.

**Video-backed alternative.** EPYRE Cob's Nightmare team ("WE 4X'd HIS CLAN BOSS DAMAGE!", 6d) is Lamasu, Bayek, Mavara, Cowardly Lion, Tin Woodman, Uugo. Rebuilt by role from your roster:
- **The Tin Woodman** and **The Cowardly Lion** stay as they are.
- **Tuhanarak** replaces Lamasu (Block Buffs, cleanse, Decrease ATK).
- **Theimios** replaces Bayek (Veil, Provoke, ACC aura; loses Decrease ACC).
- **Rector Drath** replaces Mavara (Perfect Veil, revive).
- **Gaellut** replaces Uugo (Block Buffs, Decrease DEF, cleanse; loses Block Damage and revive).

It's 6 of 6 owned, but it takes four champions out of Keys 1 and 3. Try it as Key 1 if the generated Key 1 underperforms. Then the leftovers (Searsha, Siegfrund, Geomancer, Ursala, Lysanthir, Fahrakin, Dhukk, Pythion…) re-form Key 3.

Bench, by role: Hex → none spare. Veil → none spare. Provoke → Skeuramis, Vogoth. Block Buffs → none spare. Damage → Teodor, Legate Teox, Dorothy Gale, Tin Woodman, Vestele (Hydra 5★, Weaken).

## Demon Lord — killable, Quick Battle (no speed tune)
**Team:** Fahrakin the Fat, Underpriest Brogni, Ursala the Mourner, Jintoro, Frozen Banshee. Each has 5★ for Demon Lord on AyumiLove.
- Fahrakin: Decrease DEF, poison, HP Burn, Increase ATK, ally attack. The engine of the team.
- Jintoro: Decrease DEF + Weaken, ATK aura.
- Frozen Banshee: poisons + Poison Sensitivity, Turn Meter boost.
- Brogni: Increase ATK, HP Burn, Block Debuffs (stops the AoE stun), cleanse, shield, heal.
- Ursala: Decrease ATK, Increase DEF, Increase ATK, revive.

Swaps: **Rhazin Scarhide** (Demon Lord 5★: Decrease DEF + Weaken + ally attack, and since Nov 2026 allies take 15% less damage from bosses) for Jintoro. **Teodor** (Demon Lord 5★, poisons + ACC aura) if poisons miss. **Vestele** (Demon Lord 5★, Weaken + Unkillable) if the team dies early.
Previous team, still fine: Tin Woodman (Demon Lord 5★), Tuhanarak, Brogni, Dorothy, Vestele.

## Chimera — path to Embrys
Chimera punishes debuffs and strips buffs, so the role-built team leans on Block Debuffs, shields, revives and cleanse.
- **Option A (role-built):** Siegfrund the Nephilim, Ruella, Brewguard Jeroboam, Tuhanarak, Underpriest Brogni.
  - Siegfrund: Block Debuffs, revive, cleanse, Block Damage, ally attack.
  - Ruella: Decrease DEF + Weaken + Increase ATK.
  - Jeroboam: shield, cooldown reset, buff extend.
  - Tuhanarak: Chimera 5★, cleanse + heal + Increase DEF.
  - Brogni: Block Debuffs + shield.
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
| Barbarians | 55 | Scyl of the Drakes, Valeria, Baroth the Bloodsoaked, Fahrakin the Fat, Armina | Video-verified: Nub Raids' Stage 21 (13d) runs Scyl + Valeria |
| Sacred Order | 56 | Siegfrund the Nephilim, Mordecai, Ezio Auditore, Inquisitor Shamael, Anchorite | No gap |
| Dwarves | 49 | Underpriest Brogni, Geomancer, Fodbor the Bard, Conellia, Melga Steelgirdle | No revive |
| Banner Lords | 46 | Dorothy Gale, Archmage Hellmut, Ursala the Mourner, Giscard the Sigiled, Lordly Legionary | No cleanse; Tin Woodman (FW 5★) instead of Legionary for damage |
| Knights Revenant | 45 | Arix, Dawncaller Sabitha, Miscreated Monster, Skeletor, Teodor the Savant | No gap |
| Dark Elves | 42 | Madame Serris, Visix the Unbowed, Crimson Helm, Captain Temila, Kaiden | No cleanse |
| Undead Hordes | 41 | Mausoleum Mage, Nethril, Anax, Elegaius, Seeker | No revive; The Scarecrow (revive) instead of Elegaius |
| Skinwalkers | 40 | Yuzan the Marooned, The Cowardly Lion, Mighty Ukko, Hoforees the Tusked, Scabrius | No Decrease DEF |
| Shadowkin | 37 | Lady Kimi, Jintoro, Toragi the Frog, Hotatsu, Tomoe | No revive, no cleanse |
| Orcs | 27 | Gaellut Son of the Pact, Tagoar, Kreela Witch-Arm, Dhukk the Pierced, Zargala | No gap |
| Demonspawn | 25 | Alure, Tainix Hateflower, Peydma, Magnarr, Excruciator | No revive, no cleanse. The hardest crypt |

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
1. **Underpriest Brogni**: Hydra K2, Demon Lord, Chimera A, Dwarves.
2. **Fahrakin the Fat**: Hydra K3, Demon Lord (the engine), Barbarians.
3. **Siegfrund the Nephilim** (Cat's Gaze): Hydra K1, Chimera A, Sacred Order, arena.
4. **Tuhanarak**: Hydra K1, Chimera A, arena.
5. **Mighty Ukko** (one copy only): Hydra K2 (Block Buffs, Decrease ATK, revive, Block Damage), Skinwalkers.
6. **The Hex + Veil + Provoke carriers**: Searsha, Lysanthir, Stonebound Thisbe; Theimios, Rector Drath, Ezio; Dhukk, Brewguard Jeroboam. Without these the Hydra keys break.
7. **Gaellut**: Hydra K3, Orcs. **Ursala**: Hydra K1, Demon Lord. **Valeria** + **Scyl**: Barbarians.
8. The rest of each key: Geomancer, Pythion, Wallmaster Othorion. Then Demon Lord: Jintoro, Frozen Banshee. Then Chimera A: Ruella.
9. Faction Wars gaps after that, crypt by crypt in the order above.

**No duplicates:** don't feed books, gear or masteries to second copies (Mighty Ukko #2, Pythion #2) for now.

**Fusion tokens (3):** Gnut (PvE boss farmer) or Lord Entertainer Fabian (PvP). Don't spend them on champions you already own.

## Sources
- AyumiLove guide for every owned champion (abilities + mode ratings): `data/kits/*.json`, `data/kits.json`
- Hydra heads: https://hellhades.com/hydra-clan-boss-heads/ and https://hellhades.com/hydra-guide-the-head-of-mischief/ (likewise -torment, -suffering, -blight, -wrath, -decay)
- Video teams + role substitutes: `pipeline/runs/2026-12-07/feasibility.md`, `pipeline/runs/2026-12-07/substitutes.md`
- Cat's Gaze holders: https://hellhades.com/raid-shadow-legends-relic-tier-list/
- Rhazin rework: https://hellhades.com/rhazin-scarhide-champion-spotlight/
