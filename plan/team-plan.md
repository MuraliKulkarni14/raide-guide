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
- **Now: Cat's Gaze → The Tin Woodman, Irethi Coronet → Othorion (2026-12-22, relics-and-stats.md).** Superseded:
- **Cat's Gaze → Wallmaster Othorion (2026-12-14).**
  - The rule: it goes to the best nuker for the whole account. The user's own Hydra runs say Siegfrund was a weak damage dealer, while Folan, Othorion, Tin Woodman and Cowardly Lion all hit much harder.
  - Of those four, Othorion gains the most. He has **no built-in Ignore DEF at all**, so every % the relic adds is new damage.
    - His hits are ATK plus 3.5% of the enemy's Max HP.
    - AyumiLove has him at 5★ in Hydra, Demon Lord, Faction Wars, Spider Hard and Doom Tower floors.
    - He's level 60 with skills maxed.
  - The other three already ignore DEF:
    - **Folan:** 20% built-in, plus Crushing Rend at 6★, which is about 31% against Hydra (1% per 40 boss levels).
    - **Tin Woodman:** 10%, and 5% on another skill.
    - **Cowardly Lion:** 20%.
    - Tin Woodman and Lion are DEF-based, which still counts as direct damage, but their stacks overlap what they already have.
  - Not checked: whether Othorion's Max HP part is reduced by DEF the same way. If his Hydra numbers barely move with the relic, try Folan next.
  - Superseded: Siegfrund (2026-12-07) and Armina (2026-12-13).

## Hydra — Nightmare first (user, 2026-12-07), then two Hard keys
What the heads demand (HellHades head guides):
- Mischief redirects 75% of hits unless **Hexed**.
- Torment True-Fears anyone attacking without **Veil**.
- Decay is the only head that can be **Provoked**, and Provoke stops its cleanse and Life Barrier.
- Wrath needs **Decrease ATK** before 15 Vengeance stacks (+ shields or Block Damage for the hit).
- Blight's Poison Cloud needs **Block Buffs** or **HP Burn**.
- Suffering's Reflect and Ally Protection need **Block Buffs**.

Since 2026-12-07 these five head counters are **mandatory** in every key, and synergy is scored too (see "How synergy is scored" below).

### Brutal key, Rotation 1 (from 2026-12-30; untested)
Heads (AyumiLove rotation table; inferred from Rotation 6 before it, check in game): Decay (Force), Torment (Magic), Suffering (Spirit), Mischief (Spirit); substitutes Blight (Magic), Wrath (Force).
**Mithrala Lifebane (lead, +80 ACC; level 60 on 2026-12-30), Tuhanarak, Wallmaster Othorion, Folan Silverhart, Skeuramis, Rector Drath.** Thisbe is the swap for Tuhanarak if Hex drops off. The Thisbe version below is superseded.
- Hex + Block Buffs: Thisbe; Folan spreads both. Backup Block Buffs: Othorion, Tuhanarak.
- Decay's Provoke: Skeuramis (307 ACC, 466 RES on Dec 20). It isn't an attack, so his bad affinity doesn't matter.
- Torment: Drath's Perfect Veil, only on allies at full HP. He revives too. Cleanse: Tuhanarak every turn.
- Damage: Othorion (strong into both Spirit heads), Folan (strong into Decay and Wrath).
- **ACC for Brutal: 330 in battle while Suffering is out** (corrected 2026-12-30; earlier said 280). HellHades' rule: head RES + 25, + 50 with Suffering out. Decay 310, Torment 270, Mischief 250, Suffering 330; substitutes Blight 290, Wrath 300. With Mithrala's +80 on Dec 20 stats: Folan 429, Skeuramis 387, Tuhanarak 377, Othorion 277, so **Othorion opens with Forever Marked (+50% ACC, extra turn), then Falcon Shot**. In the second key Scarecrow's Smart Thinking goes before Thisbe.
- **RES to stop Mischief's steal on Brutal: about 450** (his ACC 345 + 105, the margin in HellHades' Normal example: 250 ACC, 355 RES). Only the ally with the most buffs is hit, so one "Mischief target" is enough: **Skeuramis** (466 RES on Dec 20; gives himself Counterattack and Continuous Heal). Decrease ACC 50% on Mischief also lowers the need.
- Weak spot: Thisbe (level 50, 160 SPD). **Mithrala replaces her and leads (+80 ACC) at 60.** Dealer swap: The Cowardly Lion for Skeuramis.
- Best Brutal chest needs over 29.4M per AyumiLove.

### Second key, Rotation 1 (2026-12-30; untested)
**The Scarecrow (lead, +60 ACC), Joan the Luminant, Stonebound Thisbe, Dorothy Gale, The Tin Woodman, The Cowardly Lion.** No overlap with the Brutal key.
- Hex + Block Buffs: Thisbe (187 ACC on Dec 20, 247 with the aura, plus Scarecrow's Increase ACC). Decrease DEF: Dorothy. Damage: Tin Woodman, Lion. Revive: Joan, Scarecrow. Cleanse, Increase ATK/RES: Joan.
- Oz four: Tin Woodman takes 30% of their damage, and Dorothy's Furious Tornado has no cooldown.
- **Michinaki takes Thisbe's place at 60** (pulled 2026-12-31): stronger Hex, 60% Decrease DEF, buff strip, joins attacks. Cost: no Block Buffs, so Thisbe returns if Suffering or Blight causes trouble.
- Gaps: no Provoke for Decay, no Veil for Torment (Lion's fear reset helps only him). Try Hard first.

### Third key (planned 2026-12-31; untested)
**Theimios (lead, +60 ACC), Stonebound Thisbe, Mighty Ukko, Inquisitor Shamael, Geomancer, Siegfrund the Nephilim.** No overlap with the other two keys once Michinaki has Thisbe's place in the second.
- Hex + Block Buffs: Thisbe; backup Block Buffs and Decrease ATK: Ukko. Veil and Provoke: Theimios (15% per hit until booked). Torment: Shamael also strips Fear and True Fear.
- Damage: Shamael (ignores more DEF with each buff on him), Geomancer. Revive: Ukko, Siegfrund.
- Needs 60: Thisbe, Ukko, Shamael, Theimios.

### Key 1 — Nightmare (revised 2026-12-08)
**Theimios the Everdrinker (lead), Stonebound Thisbe, Siegfrund the Nephilim, Geomancer, Dorothy Gale, Underpriest Brogni.**

Two things changed this:
- Both Hydra guides watched on 2026-12-08 say a key needs **two real damage dealers**, so one can free the other when a head devours it. The previous key had none.
- **Siegfrund is level 60 now.**

Damage dealers are now a required role (a sourced list in `pipeline/roles.py`: Tin Woodman, Whisper, Fenax, Cowardly Lion, Shamael, Siegfrund, Ezio, Geomancer, plus every Enemy MAX HP hitter). Thisbe is pinned in on DanMind's advice.

- **Theimios** (lvl 50), lead: ACC aura +60, team Perfect Veil for Torment, Provoke for Decay. His Provoke is only 15% per hit on his A1 until booked: books raise it to 40% per hit (see Books).
- **Thisbe** (awakened 1, lvl 50): AoE **Hex + Block Buffs** on every head in one cast, Decrease ATK on her A1, and +10% team damage against heads under her debuffs. DanMind ("10 Tips to MASSIVELY Improve Your Hydra Damage!", 3 weeks) uses her as the example of a 4-role Hydra champion.
- **Siegfrund** (lvl 60, Cat's Gaze), damage dealer: his team-up attack makes Thisbe, Dorothy, Brogni and Geomancer use their debuffing A1s. He also brings revive, Block Damage for Wrath's big hit, cleanse, Block Debuffs, and extends the team's debuffs.
- **Geomancer** (awakened 1, lvl 60), damage dealer: Weaken + HP Burn. HP Burn gets through Blight's Poison Cloud, and his passive reflects damage onto burned heads.
- **Dorothy** (awakened 5, lvl 60): Decrease DEF, Weaken, buff strip.
- **Brogni** (lvl 60, skills maxed): Block Debuffs stops Suffering's and Wrath's Provoke; cleanse, shield, Increase ATK. Geomancer holds the HP Burn slot, so Brogni's own burn is a backup.
- **Weak spot:** only Thisbe carries Block Buffs. If she's resisted, Suffering's reflect goes up. Mighty Ukko (lvl 50) is the swap for Geomancer if that happens often.
- **Before Nightmare: level Thisbe and Theimios from 50 to 60.** Nightmare stat targets (DanMind, Rotation 4): about **420 ACC, 420 RES, 251 SPD**.
- **Once Searsha and Rector Drath are built,** the best Nightmare key swaps Dorothy and Brogni for **Searsha** (a second Hex + Block Buffs) and **Rector Drath** (a second Veil + revive).

### Keys 2 and 3 — Hard, from everyone left
| Key | Team | Hex | Veil | Provoke | Dec ATK | Block Buffs | Dealers |
|---|---|---|---|---|---|---|---|
| 2 | Wallmaster Othorion, Ezio Auditore, Brewguard Jeroboam, Lysanthir Beastbane, Quargan the Crowned, Mighty Ukko | Lysanthir | Quargan (lvl 14) | Jeroboam | Othorion, Ukko | Othorion, Ukko | Othorion, Ezio |
| 3 | Searsha the Charred, Rector Drath, The Tin Woodman, Toragi the Frog, Whisper, The Scarecrow | Searsha | Drath | Toragi | Drath, Toragi | Searsha | Tin Woodman, Whisper |

- **Key 2:** Othorion's team-up attack fires Lysanthir's **Hex A1**, Ukko's Decrease ATK and Ezio's Decrease DEF. Jeroboam cuts cooldowns. Quargan is level 14; until he's built, **Pythion** (lvl 60) can fill the slot, but the key then has no Veil.
- **Key 3:** Tin Woodman's team-up attack fires everyone's A1. Whisper gets extra turns when a head is under Decrease DEF + Weaken (EPYRE Bibi). Searsha is level 9, so this key is the weakest until she's built.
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
**What you actually run (2026-12-07 recording):** **Ultra-Nightmare Quick Battle** with Khamir (lead, 20% SPD aura), Legate Teox, Ezio, Tuhanarak, plus Coldheart (**37.76M**) or The Cowardly Lion (**39.65M**). The Lion key did more, so keep him in. The team below is the role-built alternative. Try it against those numbers before switching.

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

## Arena (2026-12-29, replaces the Dec 7 teams)
Built from kit text, HellHades arena ratings (0-10) and the Dec 20/25 stat panels. Untested in the user's bracket. Speeds are panel values and exclude Area Bonuses and enemy effects.

### Attack, go first: Khamir (lead), Talenna, Dorothy, Siegfrund
| Order | Champion | Panel SPD | With Khamir's 20% aura | Turn Meter after Khamir | Job |
|---|---|---|---|---|---|
| 1 | Khamir (9) | 311 | 333 | - | +25% Turn Meter, +50% ATK, +30% SPD |
| 2 | Talenna (9) | 278 | 300 | 115% | Enemy cooldowns +2, enemy buffs -2 turns |
| 3 | Dorothy (9) | 245 | 267 | 105% | Decrease DEF 60%, or steal all buffs + Stun |
| 4 | Siegfrund (10) | 239 | 261 | 103% | Seraphic Wave, then Rage (ignores 50% DEF) |

- All three followers pass 100% on Khamir's turn, so only an enemy faster than about 333 real SPD cuts in. Any follower needs about 228-231 panel SPD.
- **Swap vs Stone Skin:** Vestele for Talenna (her A2 ignores Stone Skin and Block Damage). She has 212 and needs 230.
- **Swap vs Block Damage / Unkillable:** Folan for Talenna (230, needs 231).

### Gold IV reality check (user screenshot 2026-12-29: 2,938 points, Gold V at 3,200)
Three of the four visible full teams run **Embrys the Anomaly** (Force). Portraits matched against AyumiLove images.
- **Default vs Embrys: Folan in Talenna's place** (Khamir, Dorothy, Siegfrund, Folan). Folan is Spirit, strong against Force; Siegfrund is Magic, weak against Force, so Folan kills Embrys. Folan needs 231 SPD, has 230.
- **Never use Talenna into Orynyx Mindcrawler:** raising cooldowns gives him an Instant Turn.
- Don't leave Embrys alive after buffing: The Unmaking turns buffs into debuffs.

| Opponent | Team | Call |
|---|---|---|
| Ericvv68 (+7) | Sun Wukong, Mithrala, Helicath, Embrys | Best of the three; Folan ignores Helicath's Block Damage |
| Dekapitator115 (+6) | Arbiter, Orynyx, Embrys, Vestele | Skip unless out of targets: built to go first |
| Holliebo (+9) | Embrys, Leonardo, Odin, Hilvi | Skip: 586K, stuns, freezes, strips |

### Defence now (2026-12-30): Khamir (lead), Mithrala, Siegfrund, Pythion. Before Mithrala was 60: The Cowardly Lion in her place
- Lion: +60% DEF, AoE True Fear. 204 SPD now, needs 229 to follow Khamir. Pythion (240): cleanse, Block Debuffs, revive all, 78k HP. Khamir revives all too. Siegfrund survives one fatal hit and turns into a reviver when he's last alive.
- Same gear works for attack and defence.

- **Mithrala replaces The Cowardly Lion here as soon as she's 60**: 267 SPD keeps her in Khamir's order, and Lion misses it.

### Defence later (go second): Mithrala, Joan, Siegfrund, Mighty Ukko
- Needs Mithrala, Joan and Ukko at 60. Mithrala's Hex petrifies attackers, Joan revives and carries Volcardiac Heart, Ukko steals buffs and carries a Wand of Submission.
- Replaces the old Visix defence: she is level 22.

---

## Dungeons (lower priority)
| Dungeon | Team |
|---|---|
| Hard Fire Knight | Unverified. Video team: Thor Faehammer, Grand Oak Padraig, Coldheart, Mad Hatter, Fenax (you own Coldheart and Fenax). Until checked: Criodan the Blue, Blizaar the Howler, Yakarl the Scourge, Legate Teox, Pythion |
| Hard Ice Golem | Searsha the Charred solo ("SOLO Ice Golem Hard 10!", SnackBox, 3w). Fallback: Geomancer, Mordecai, Skraank, Archmage Hellmut, Tuhanarak (HP Burn) |
| Hard Dragon | Teodor, Venomage, Madame Serris, Pythion, Ezio |
| Hard Spider | Khamir, Mordecai, Geomancer, Siegehulk, Wallmaster Othorion |

## Build order, books, masteries and gear (2026-12-08)
**Superseded for day-to-day use by `plan/build-priority.md` (2026-12-14).** Skill tomes land on a random unmaxed skill, so the per-skill orders below only say which upgrades a champion has; they aren't a choice you get to make.
Levels and awakening come from the collection reads (`data/account-snapshots/*-collection.md`). Skill levels come from the Tavern recording (`data/account-snapshots/2026-12-08-skills.md`). In the bag at that time: **Mythical tomes 5, Epic 1, Legendary 0, Rare 0.**

### Level to 60 (Nightmare first, then Faction Wars)
1. **Stonebound Thisbe** and **Theimios the Everdrinker** (both 50): the Nightmare key's Hex, Block Buffs, Veil and Provoke. This is the only thing between you and the Nightmare key.
2. **Mighty Ukko** and **Lysanthir Beastbane** (50): Key 2's Block Buffs, Decrease ATK and Hex, and Ukko is the Nightmare swap.
3. **Whisper** (50, awakened 3, skills maxed): Key 3's damage dealer. EPYRE Bibi names her as a Hydra build.
4. **Searsha the Charred** (9): the second Hex + Block Buffs for the levelled Nightmare key. **Fahrakin the Fat** (9, awakened 4): Demon Lord and Barbarians.
5. **Fenax** (50, skills maxed): EPYRE Bibi's Hydra Nightmare video says to take him to 60 as a single-target Hydra dealer.

### Skill books (what each book buys, from the kits)
- **Mythical tomes ×5 → Siegfrund's Base Form, all of them** (user asked which form, 2026-12-09). The 1/2 · 1/3 · 1/3 read is his Base Form, and Base Form is the one that fights in Hydra: he only flips to Alternate Form when his last ally dies. Order: **Rage of the Nephilim (A3) ×2** (damage +20%, cooldown 4→3; 6× ATK, ignores 50% DEF, the single-target hit on a head), then **Seraphic Wave (A2) ×2** (damage +20%, cooldown 4→3; hits every head, crits refill his Turn Meter), then **Excoriating Edge (A1) ×1** (+10%). Alternate Form (Nephilic Ward ×1, Light of the Beyond ×2, Burn It Out ×1 = 4 more) comes later; it only matters when he's left alone in Faction Wars or Doom Tower.
- **Epic tome ×1 → Stonebound Thisbe's A2** (Hex + Block Buffs): +10% and +15% chance at levels 3–4, then cooldown −1 twice. Her skill levels weren't in the recording; book A2 before her A3.
- **Legendary tomes (general order, revised 2026-12-13):** Scarecrow is done. Next: **Mighty Ukko** (A3 ×2, then A2, then A1; he's in Hydra Key 2 and the Skinwalkers crypt, and is the Nightmare swap). Then **Theimios** (A1, then A3, then A2; Nightmare lead and Arena provoker). Then **Brewguard Jeroboam** (Hydra Key 2 + Chimera). Then Skeletor for Knights Revenant. The older list below still holds for the rest:
  1. **Theimios A1** (2 books): Provoke chance per hit goes from 15% to 40%, which turns his Decay control from luck into a plan.
  2. **Theimios A3** (2 books): Veil + ACC cooldown 6 → 4 turns, so Perfect Veil stays up for Torment.
  3. **Theimios A2** (5 books): buff strip + poison chance, then cooldown −2.
  4. **Mighty Ukko** A2 (4 books, AoE Block Buffs/Decrease ATK chance) and A3 (2 books, revive cooldown −2).
  5. **Lysanthir** A1 (Hex chance) and A3.
- **Already maxed, so skip them:** Ezio, Dorothy, Brogni, Othorion, Geomancer, Rector Drath, Tuhanarak, Whisper, Fenax, Pythion, Talenna, Tin Woodman, Cowardly Lion and others (full table in the skills snapshot).
- **Not yet:** Pelagus (new; his AoE Weaken and Block Passive Skills are useful later), Inquisitor Shamael (16 books needed).

### Masteries (you'll send progress tomorrow)
From DanMind's Hydra video (3 weeks old):
- **Damage dealers** (Siegfrund, Geomancer, Othorion, Ezio, Tin Woodman, Whisper, Fenax): Offense tree down to **Warmaster** or **Helmsmasher**.
- **Supports and debuffers** (Thisbe, Theimios, Dorothy, Brogni, Ukko, Jeroboam, Lysanthir): **Defense + Support** trees. Don't trade their accuracy or survival for Warmaster.
- **Order:** the six Nightmare champions first, then Key 2. The exact picks wait on your mastery screen (scroll count and which trees are open).

### Gear
- **Nightmare targets** (DanMind, Rotation 4): ~420 ACC, ~420 RES, 251 SPD on supports and debuffers.
- **Sets used:** Merciless, Protection, Reflex, Speed, Defense, Shield. Tin Woodman-style Max HP hitters use **Lethal** (25% Ignore DEF) or Savage (EPYRE Bibi).
- **Gear presets:** save a Hydra preset and move your best gear onto the Nightmare six only for the run, then swap back (DanMind).
- **Great Hall:** Bibi says Ignore DEF and Crit Damage first, plus a few levels of Speed. DanMind's NM video says Speed, RES and ACC before Crit Damage. **For Nightmare, ACC and RES come first.**

### Fusion tokens (3) — verdict 2026-12-25 (supersedes the notes below)
**The user now owns Kro'khad**, so **Packmaster Shy'ek (2 tokens) is the right swap**. HellHades' tests put Kro'khad at about 337M Hydra damage alone and up to 715M with Shy'ek (July 2025). The "Fusion Token Buyers Guide 2027" video ranks Shy'ek #8 for accounts that own Kro'khad; Gnut (3) stays its #1.

**But the Jaxios fusion can't be finished from the events left.** 16 Pack Brigands needed, 7 in hand, 7 still obtainable = **14**. Verak the Torn (worth 4) came from Summon Rush II, which ended Dec 24, and no Verak is in the Dec 25 Epic list. HellHades calendar (UTC):

| Still open on Dec 25, 23:35 | Pack Brigands | Ends |
|---|---|---|
| Champion Training Event | 2 | Dec 28, 09:00 |
| Spider Tournament | 1 | Dec 28, 11:00 |
| Champion Chase (2,500 points) | 1 | Dec 28, 08:00 |
| Gear Enhancement III | 1 | Dec 28, 09:00 |
| Classic Arena Takedown II (opens Dec 26, 09:00) | 1 | Dec 29, 09:00 |
| Gear Hunters II (opens Dec 26, 08:00) | 1 | Dec 29, 08:00 |

- The only ways past 14: Plarium adds an event, or 2 Pack Brigands drop from shards. Skratch Plays says they can drop; no second source found.
- **Don't press Change Champion on this fusion, and don't spend silver on the Brigands.** Tokens come back from an unfinished swap; silver, energy and shards don't.
- Next: swap for Shy'ek at the start of the next Classic or Hybrid fusion. Fragment fusions don't allow it. None is announced yet.

### Earlier notes — swap timing, 2026-12-09
**How the swap works** (Cece's token video, notes in `research/2026-12-08-videos/fusion-token-mechanics-cece.md`): you earn 1 token for each Classic or Hybrid fusion you finish *without* swapping. During a live Classic or Hybrid fusion (not Fragment fusions) the Fusion tab shows a **Change Champion** button: spend 1/2/3 tokens and that event's reward becomes the champion you picked. You still have to finish the fusion, you get no token for it, and you can't switch back. If you swap and then don't finish, the tokens come back when the event closes, but the energy, gems and shards you spent don't. Champions you already own are greyed out, so Ukko, Pythion and Brogni aren't options for you. So the Shy'ek + Krokhad pair needs two swapped fusions and 5 tokens.

**The next fusion is Jaxios Zale** (Christmas, Void Legendary, Knights Revenant, classic fusion, starts **Dec 14**; Summon Rush ~Dec 18, Champion Chase ~Dec 25; EPYRE Cob estimates 15–20 Sacred shards to finish safely). His kit is Freeze, buff theft and a Void SPD aura: built for Arena. EPYRE Cob ("CHRISTMAS FUSION REVEALED! ...Is Jaxios Unskippable??", 1 day old) rates him 6–7/10, "not a must-fuse", and not for Hydra, Clan Boss or dungeons. Notes: `research/2026-12-08-videos/jaxios-epyre-cob.md`.

**Decision (user, 2026-12-09): no swap in December.** The fusion can't be guaranteed and spending is tight this month. Maybe a low-spend try at Jaxios himself, but mostly a no. Keep all 3 tokens for a later Classic or Hybrid fusion (Gnut, or Shy'ek).

**Advice:** only if the shard cost is in reach, press Change Champion on the Jaxios fusion, **pick Gnut (3 tokens)**, and finish it, the one-champion upgrade for Hydra, Demon Lord, Chimera and Faction Wars. If you'd rather start the Hydra pair, swap for **Packmaster Shy'ek (2)** and keep 1 token; Krokhad then waits for a later completed fusion. If the fusion is out of reach, skip it; tokens keep.

#### Earlier note (2026-12-08) after the user asked about Krokhad and Packmaster Shy'ek
**If Nightmare Hydra stays the #1 goal: Packmaster Shy'ek now (2 tokens), keep the 3rd token, and add Krokhad (3) once you have 3 tokens again. If you won't see 2 more tokens for a long time, Gnut (3) is still the safer all-round pick.**

**Packmaster Shy'ek** (2 tokens, Orcs, Hydra 5★ / Chimera 4★ / FW 4★, AyumiLove):
- AoE **Block Buffs** at 80%, raised by books. That makes him a second carrier next to Thisbe, which fixes the Nightmare key's weak spot.
- A **Taunt + Reflect + Shield** self-tank. When a head attacks him, his passive **Hexes that head**, so attacks bend toward him and every attacker ends up Hexed.
- **Allies deal +20% damage** to heads under his Hex. His A1 also places 60% Decrease DEF.
- **You own a Fellhound (awakened 4, lvl 50), one of the beasts his kit names.** With a Fellhound on the team, his Block Buffs can't be resisted and his Taunt, Reflect and Shield can't be removed. Fellhound is a Rare with Hydra 1★, though, so that's a slot traded for consistency. Try it on Hard first.
- The team builder puts him straight into the Nightmare key: **Thisbe, Siegfrund, Theimios, Geomancer, Shy'ek, Rector Drath**.

**Krokhad the Throatripper** (3 tokens, Orcs, Hydra 5★, FW 5★, 30% ATK aura):
- He ignores Mischief's redirect, Blight's Poison Cloud, Life Barrier, Reflect and Ally Protection.
- **With Shy'ek on the team:**
  - his Weaken and Leech can't be resisted;
  - his single-target skill hits twice;
  - his counterattacks deal double damage, and Shy'ek makes him counterattack every time Shy'ek is hit;
  - **he auto-attacks a head the moment it swallows an ally, which frees them.** That's exactly the "second damage dealer frees the first" job both Hydra guides ask for.
- **Without Shy'ek, most of that is switched off,** so don't buy him first.
- Both are Orcs, which also helps your Orcs crypt (27/63 stars).

**The trade-off, honestly:** Dissonance ("Ranking Every Fusion Token Champion by Value", 2 months) rates each of them only "Base Value" alone but "insane" as a pair, and the pair costs 5 tokens. Gnut is "Amazing Value" for one champion who is 5★ in all four of your priority modes. The pair is the better *Hydra* engine; Gnut is the better *account* pick. Both token videos show different lists, so check that Shy'ek and Krokhad are in your in-game list before swapping.

Other options (unchanged): Mad Hatter (2) + Greathoof Loriaca (1). Titus needs Wixwell and two cooldown resetters you don't own.

**No duplicates:** don't feed books, gear or masteries to second copies (Mighty Ukko #2, Pythion #2) for now.

## Sources
- AyumiLove guide for every owned champion (abilities + mode ratings): `data/kits/*.json`, `data/kits.json`
- Hydra heads: https://hellhades.com/hydra-clan-boss-heads/ and https://hellhades.com/hydra-guide-the-head-of-mischief/ (likewise -torment, -suffering, -blight, -wrath, -decay)
- Video teams + role substitutes: `pipeline/runs/2026-12-07/feasibility.md`, `pipeline/runs/2026-12-07/substitutes.md`
- Cat's Gaze holders: https://hellhades.com/raid-shadow-legends-relic-tier-list/
- Rhazin rework: https://hellhades.com/rhazin-scarhide-champion-spotlight/

## Dragon Turn Attack, Epics only (event starts about 2026-12-30)
- **Team:** Whisper (lead, +29% ATK in Dungeons), Geomancer, Siegehulk, Fenax, Rector Drath. All five fully booked. Untested. If nobody dies, swap Drath for Archmage Hellmut (+30% C.RATE, C.DMG, SPD to all; needs speed gear).
- **Order:** Geomancer (HP Burn + Weaken) → Siegehulk (Decrease DEF) → Whisper → Fenax. On Dec 20 Siegehulk had 182 SPD and Whisper 211, so Siegehulk needs about 215–220.
- **Points per run** (Calverus' Turn Attack calculator, min–max by turns): Normal 17–20 15–53 for 16 energy; 21–24 19–66 for 18; 25 23–80 for 20; Hard 1–4 25–88 for 20; Hard 5–9 26–93; Hard 10 30–106.
- **First test (user screenshot 2026-12-29):** Normal 20 won in 99 turns, 2:58 (his best with any team: 32 turns, 1:08). Team Whisper 833K, Venomage 463K, Skeuramis 768K, Geomancer 1.19M, Siegehulk 716K damage; each took only 18–27K. All Epics.
- **Next test:** Fenax for Venomage (lowest damage, second single-target Decrease DEF). Keep Skeuramis: his counterattacks add damage without using a turn. No healer needed at stage 20. Then try Hellmut in the same slot, once he has speed gear.
- Turn count includes **enemy turns**, and the lowest possible in Dragon is 3 (June 2023 patch notes, via search summary). With ~100 turns expect near the minimum points, where higher stages still pay more per energy: 20 = 0.94, 21–24 = 1.06, 25 = 1.15.
- **Second test (2026-12-29):** Fenax for Venomage: 104 turns, 3:11; Fenax only 224K because he's Spirit and stage 20 is Magic (weak hits). Rejected. Whisper 1.07M, Geomancer 1.16M, Skeuramis 799K, Siegehulk 717K.
- **Dragon affinity by Normal stage** (AyumiLove): Magic 1/5/9/13/17/**20/22**; Force 2/6/10/14/18/**21/25**; Spirit 3/7/11/15/19/**24**; Void 4/8/12/16/**23**. Hard: check in game.
- **Fifth slot now: Hilda Arnorndottr** (Force, fully booked, level 39): Increase ATK 50% on all allies, +15% team damage against her Heal Reduction or Stun, Shatter Limbs up to double damage on debuffs. 233 SPD on Dec 20, so she buffs first. Needs crit gear (Fenax's), 200+ ACC, level 50.
- **Farm target: stage 22** (Magic: strong for Geomancer and Hilda, no weak hits). Same points as 21–24. 23 (Void) is the neutral backup. Avoid 21 and 25 (Force: weak hits for Siegehulk and Skeuramis) and 24 (Spirit: weak for Geomancer and Hilda).
- **Fifth slot revised after the user asked for speed, cleanse or poison (2026-12-29): Doompriest** (Force, level 50): Increase ATK 50% on all allies, and every turn he heals all allies and removes 1 random debuff from each (the Dragon's Decrease ATK and Weaken). Needs only SPD (220+), HP, DEF. Hilda is the backup (same Increase ATK, level 39). Speed option: Archmage Hellmut. Poison option: Venomage (two 5% Poisons on all enemies), best Skeuramis swap to test. Untested.
- **Third test (2026-12-29):** Doompriest in the fifth slot: 142 turns, 4:22, he dealt 63K. Rejected; the team doesn't need healing at stage 20.
- **Finding:** total damage was 3.97M in all three runs, so turns = 3.97M ÷ damage per turn (Venomage 40K, Fenax 38K, Doompriest 28K). Buffers and healers cost turns; only harder hits lower the count.
- **Now: Whisper, Venomage, Skeuramis, Geomancer, Siegehulk (99 turns).** Borrow six-piece nuker gear for the event: Folan's (+132 SPD, +339 ACC, 271 C.DMG with accessories) → Siegehulk (182 SPD, 167 C.DMG), Ezio's (+97 SPD, 259 C.DMG) → Whisper (63 C.RATE, 125 C.DMG). This way round Siegehulk breaks defence before Whisper hits. Accessories are faction-locked, so real totals will be lower. Return the gear afterwards.
