# Raid Team Plan — Murali

Updated 2026-12-07 (role-based rewrite; synergy scoring and a Nightmare-first Hydra plan added the same day). Names only for team picks; levels are used only to say who must be levelled before Nightmare.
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
  - He is in more priority teams than anyone else who could hold it: Hydra (Key 2 now; Nightmare once levelled), Chimera A, the Sacred Order crypt, and leading Arena B.
  - Runner-up: **Fahrakin the Fat** (4.3/7.3 ATK, no built-in Ignore DEF, so every stack counts). Pick him if Demon Lord damage matters more to you than everything else.
  - Weaker fits: Ezio (built-in 35%, plus a bonus hit that already ignores 100%) and Legate Teox (built-in up to 50%).
  - **Until Siegfrund is levelled:** he's level 8 in the 2026-12-06 recording, so leave Cat's Gaze on its current holder or put it on Ezio (level 60, awakened 5). Move it once Siegfrund is built.
- **Wand of Submission ×3:** Tuhanarak, Dorothy Gale, Visix the Unbowed (arena). Unchanged.

---

## Hydra — Nightmare first (user, 2026-12-07), then two Hard keys
What the heads demand (HellHades head guides):
- Mischief redirects 75% of hits unless **Hexed**.
- Torment True-Fears anyone attacking without **Veil**.
- Decay is the only head that can be **Provoked**, and Provoke stops its cleanse and Life Barrier.
- Wrath needs **Decrease ATK** before 15 Vengeance stacks (+ shields or Block Damage for the hit).
- Blight's Poison Cloud needs **Block Buffs** or **HP Burn**.
- Suffering's Reflect and Ally Protection need **Block Buffs**.

Since 2026-12-07 these five head counters are **mandatory** in every key, and synergy is scored too (see "How synergy is scored" below).

### Key 1 — Nightmare
**Theimios the Everdrinker (lead), Stonebound Thisbe, Mighty Ukko, Ezio Auditore, Dorothy Gale, Underpriest Brogni.**
Revised 2026-12-08 after the user pointed out that Ukko, Othorion and Thisbe carry the same debuffs. Othorion is out and Dorothy is in, which also fills the Weaken gap.
- **Theimios** (lvl 50), lead: ACC aura +60, team Perfect Veil for Torment, Provoke for Decay. He wants **poisons sitting on the heads**: his Evade rises 5% per Poison on the enemy team (up to 65%), and each time he isn't evaded past he extends the attacker's poisons by a turn.
- **Ezio** (awakened 5, lvl 60): his A3 places two Poisons plus Poison Sensitivity on every head, which feeds Theimios' Evade. His "instantly activates all Poison" (only on heads under 4+ debuffs) is an extra tick, in the same wording as Theimios' own passive, so it shouldn't strip the stacks. See the note below if you see otherwise in game. He veils himself every round, so his Decrease DEF is unresistable on its own; Theimios isn't needed for that.
- **Thisbe** (awakened 1, lvl 50): AoE Hex + Block Buffs on every head in one cast, Decrease ATK on her A1, +10% team damage against heads carrying her debuffs.
- **Mighty Ukko** (lvl 50): the second Block Buffs + Decrease ATK carrier. That isn't waste: it's insurance when Thisbe's skill is resisted or on cooldown. He also brings Block Damage for Wrath's big hit and a revive.
- **Dorothy** (awakened 5, lvl 60): Weaken + a second Decrease DEF, plus buff strip.
- **Brogni** (lvl 60): Block Debuffs stops Suffering's and Wrath's Provoke; cleanse, shield, Increase ATK, and the only HP Burn for Blight's Poison Cloud.
- **Rule now in the builder:** two carriers of the same role is insurance, and a third costs points. That's what removed Othorion.
- **If you see Ezio wiping Theimios' stacks in game,** swap Ezio for **Toragi the Frog** (lvl 60, awakened 2: poison, Provoke, Decrease ATK, shield). The team keeps a poisoner without any activation, but loses Ezio's Decrease DEF and Veil (Dorothy keeps Decrease DEF).
- **Before Nightmare: level Thisbe, Theimios and Ukko from 50 to 60,** then build ACC to about 410.
- **Once the champions under level 10 are built,** the best Nightmare key becomes Thisbe, Theimios, Siegfrund, Searsha, Dorothy, Brogni.

### Keys 2 and 3 — Hard, from everyone left
| Key | Team | Hex | Veil | Provoke | Dec ATK | Block Buffs | ACC aura |
|---|---|---|---|---|---|---|---|
| 2 | Searsha the Charred, Rector Drath, Brewguard Jeroboam, Siegfrund the Nephilim, Geomancer, Wallmaster Othorion | Searsha | Drath | Jeroboam | Drath, Othorion | Searsha, Othorion | none: Searsha needs the ACC from gear |
| 3 | Tuhanarak, Primus Atalact, Lysanthir Beastbane, Fahrakin the Fat, The Scarecrow, Gaellut Son of the Pact | Lysanthir | Primus | Primus | Tuhanarak | Tuhanarak, Gaellut | Tuhanarak (70) |

- **Key 2 synergy:** Jeroboam cuts cooldowns and extends buffs and debuffs. Siegfrund's and Othorion's team-up attacks fire Searsha's and Drath's A1s.
- **Key 3 synergy:** Primus' and Fahrakin's team-up attacks fire Lysanthir's **Hex A1**, a second way to keep Mischief Hexed. Scarecrow cuts every cooldown.
- **The trade-off:** the Nightmare key takes your six best level-50/60 counters, so the Hard keys now lean on champions under level 10 (Searsha 9, Siegfrund 8, Fahrakin 9, Primus 1, Gaellut 1). Until those are levelled, Hard damage will drop. If you would rather keep Hard steady, run Key 1 on Hard too until Thisbe, Theimios and Ukko reach 60.
- **No duplicate copies are built (user's choice).** To change that, set `build_duplicates` in `pipeline/config.json`.

### How synergy is scored (`pipeline/roles.py`)
Every rule comes from kit text, and each team in `plan/role-teams.md` lists the pairs it found.
- **Partner passives** (Sikara + Alika): +6.
- **Poison Sensitivity on a poisoner's targets** (Ezio, Teodor, Frozen Banshee): +4.
- **Poisons feeding Theimios' Evade** (he wants poisons to stay on the enemy): +3.
- **Poison activation** (extra ticks): +2.
- **HP Burn detonated** (Teodor, Keberon): +4.
- **Team-up or ally attacks firing a teammate's debuffing A1** (Othorion, Siegfrund, Fahrakin, Tin Woodman, Primus, Teox…): +3.
- **Veil making a teammate's debuffs unresistable:** +3, but only for a champion who doesn't veil himself (Ezio does, so he no longer counts).
- **A third carrier of the same role:** −half that role's weight.
- **Cooldown cuts on a teammate with a key cooldown skill** (Jeroboam, Scarecrow): +2.
- **The Oz four together** (Tin Woodman shares their damage): +2.
- **Debuff or buff extension:** +1.5.
- **"More damage per debuff" with debuffers:** +1.
- **A second HP Burner:** −2, because only one HP Burn sits on an enemy.
- **Cowardly Lion in Hydra:** +2, because Torment's Fear resets his cooldowns.
- **Caps:** synergy is capped at +6 per pick, so it chooses between champions who already cover the boss. It never replaces a missing counter.

**Video-backed alternative.** EPYRE Cob's Nightmare team ("WE 4X'd HIS CLAN BOSS DAMAGE!", 6d) is Lamasu, Bayek, Mavara, Cowardly Lion, Tin Woodman, Uugo. Rebuilt by role from your roster: Tin Woodman, Cowardly Lion, Tuhanarak (for Lamasu), Theimios (for Bayek), Rector Drath (for Mavara), Gaellut (for Uugo). It has the Oz pair's synergy (Lion's counterattacks, Tin Woodman's team-up and damage share), but Gaellut is level 1. Keep it as the second option for Nightmare once Gaellut is built.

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
- Theimios is a recent Provoke + poison arena piece (EPYRE Cob, 7d), but he is in the Nightmare Hydra key. Arena doesn't lock champions, so use him in both.

## Dungeons (lower priority)
| Dungeon | Team |
|---|---|
| Hard Fire Knight | Unverified. Video team: Thor Faehammer, Grand Oak Padraig, Coldheart, Mad Hatter, Fenax (you own Coldheart and Fenax). Until checked: Criodan the Blue, Blizaar the Howler, Yakarl the Scourge, Legate Teox, Pythion |
| Hard Ice Golem | Searsha the Charred solo ("SOLO Ice Golem Hard 10!", SnackBox, 3w). Fallback: Geomancer, Mordecai, Skraank, Archmage Hellmut, Tuhanarak (HP Burn) |
| Hard Dragon | Teodor, Venomage, Madame Serris, Pythion, Ezio |
| Hard Spider | Khamir, Mordecai, Geomancer, Siegehulk, Wallmaster Othorion |

## Build order: champions that serve the most priority teams first
Levels and awakening come from the 2026-12-06 recording (`data/account-snapshots/2026-12-07-collection.md`). Teams are still chosen by role; levels only say who needs building.

**Nightmare Hydra first (user, 2026-12-07), then Faction Wars.**
1. **Stonebound Thisbe, Theimios the Everdrinker, Mighty Ukko: level 50 → 60.** They're the Nightmare key's Hex, Block Buffs, Veil, Provoke and Decrease ATK, and the only thing stopping that key is their level. After that, give the six Nightmare champions ACC up to ~410.
2. **Underpriest Brogni** (level 60, not awakened): Nightmare key, Demon Lord, Dwarves. Awaken him first when soulstones allow. Next in line to awaken are Thisbe (awakened 1) and Othorion (awakened 1).
3. **Fahrakin the Fat** (level 9, awakened 4): Hydra K3, Demon Lord (the engine), Barbarians. The cheapest big gain outside Nightmare: he's already awakened.
4. **Siegfrund the Nephilim** (level 8, Cat's Gaze): Hydra K2, Chimera A, Sacred Order, arena, and the best Nightmare key once he's built.
5. **Searsha the Charred** (level 9): Hydra K2's Hex + Block Buffs, and the levelled Nightmare key.
6. **Gaellut, Son of the Pact** (level 1) and **Primus Atalact** (level 1): Hydra K3's Block Buffs, Veil and Provoke, plus Orcs (Gaellut).
7. **Fayne** (level 40): Demon Lord. **Valeria** (level 9) + **Scyl**: Barbarians.
8. Ruella (level 40) for Chimera A. Then Faction Wars gaps, crypt by crypt.

**No duplicates:** don't feed books, gear or masteries to second copies (Mighty Ukko #2, Pythion #2) for now.

**Fusion tokens (3):** Gnut (PvE boss farmer) or Lord Entertainer Fabian (PvP). Don't spend them on champions you already own.

## Sources
- AyumiLove guide for every owned champion (abilities + mode ratings): `data/kits/*.json`, `data/kits.json`
- Hydra heads: https://hellhades.com/hydra-clan-boss-heads/ and https://hellhades.com/hydra-guide-the-head-of-mischief/ (likewise -torment, -suffering, -blight, -wrath, -decay)
- Video teams + role substitutes: `pipeline/runs/2026-12-07/feasibility.md`, `pipeline/runs/2026-12-07/substitutes.md`
- Cat's Gaze holders: https://hellhades.com/raid-shadow-legends-relic-tier-list/
- Rhazin rework: https://hellhades.com/rhazin-scarhide-champion-spotlight/
