# Changelog

## 2026-12-07
- Repo created. Seeded from the 2026-12-06 living doc and the 2026-12-07 Faction Wars screenshots.
- Siegfrund moved to #1 in the build order. Wands settled on the defence holders (Tuhanarak, Dorothy, Visix).
- The four contradictions in the old doc are logged in `teams/core-teams.md`.
- Roster file is waiting on the full list.

## 2026-12-07 (later)
- Imported the full workspace: CLAUDE.md, data/roster.{csv,json,md}, plan/team-plan.md, plan/account-state.md.
- Dropped the seeded teams/ and roster/ files; plan/team-plan.md supersedes them.
- Faction Wars snapshot folded into plan/account-state.md; crypt table kept as plan/faction-wars-2026-12-07.md.

## 2026-12-07 (research pass)
- research/2026-12-07-roster-audit-and-news.md: plan-vs-roster readiness audit, three Hydra keys built only from level 60s, suspect OCR values, and news (Update 12.00 Talent Tree / Abyss Devourer, 11.90 changes, Mithrala fusion status).
- team-plan.md: readiness note added to the Hydra section.

## 2026-12-07 (names only + YouTube)
- Roster reduced to names, rarity, faction and copies (201 unique). Stats are in git history before this commit.
- CLAUDE.md updated for the names-only roster.
- research/2026-12-07-youtube-pass.md: recent-video signals per owned champion, plus teams built from them.

## 2026-12-07 (plan rewrite)
- plan/team-plan.md rewritten names-only with Hydra, clan bosses and Faction Wars first; new Chimera, Hard FK/IG, arena teams; Stonebound Thisbe in Hydra Key 3; Valeria in Barbarians; Peydma + Gorlos Hellmaw for Demonspawn; Argonites dropped (no crypt in 2026).

## 2026-12-07 (pipeline)
- pipeline/: weekly scout (YouTube Data API) -> watch (Gemini) -> feasibility (roster match) -> Claude substitute + skeptic, per pipeline/RUNBOOK.md. Scheduled Sundays 02:13 UTC.

## 2026-12-07 (first Gemini test)
- Gemini watched "Fenax & Coldheart Beat Fire Knight Hard 10 in 7 Turns!" (SMZ Plays): actual team Thor Faehammer, Grand Oak Padraig, Coldheart, Mad Hatter, Fenax (3 not owned). Plan FK row corrected; title-only guesses are not reliable.
- watch.py: 503 overload waits once, then falls back to the next model.

## 2026-12-07 (first pipeline run)
- First full weekly run: 9 videos watched, 23 teams extracted, and none can be copied with the owned roster (best: 2/6). Summary in `research/2026-12-07-weekly.md`.
- Plan: no lineup changes. Added video-verified notes (Thisbe + Dorothy in Hydra, Tin Woodman as Hydra nuker, Scyl + Valeria at FW Stage 21). Valeria moves to the front of the FW gaps.
- watch.py: a 404 (retired model) now falls back to the next model, with one wait-and-retry cycle when every model is busy. Selection fills the priority modes first.

## 2026-12-07 (role-based rewrite)
- Read the AyumiLove guide for all 201 owned champions (`pipeline/kits.py` → `data/kits.json`): ability tags, faction, per-mode star ratings, skill text. The environment now allows ayumilove.net and hellhades.com.
- New `pipeline/roles.py`: maps kits to roles, builds teams from each mode's role requirements (Hydra needs from the HellHades head guides), and for every video team explains why each champion is used and which owned champion replaces it (`runs/<date>/substitutes.md`). Added to the weekly run.
- Plan rewritten around roles. All three Hydra keys now cover Hex / Veil / Provoke / Decrease ATK / Block Buffs. New Demon Lord team (Fahrakin, Brogni, Ursala, Jintoro, Frozen Banshee). Chimera has a role-built Option A. Faction Wars teams are built per crypt from faction members. The build order is ranked by how many priority teams each champion serves.
- EPYRE Cob's Hydra team rebuilt 6/6 from owned champions by role (Tuhanarak, Theimios, Rector Drath, Gaellut + Tin Woodman, Cowardly Lion).

## 2026-12-07 (kit fixes, no duplicates, Cat's Gaze)
- Kit lookup fixed: hyphen/apostrophe-insensitive matching, aliases (Conan → Conan the Barbarian, Lydia the Soulseeker/Death-siren → Lydia the Deathsiren, Mikey/Donnie → Michelangelo/Donatello, Vulkanos Fjurm → Fumor), and 404s are no longer cached. Passive stat stacks (Conan's Dec DEF/ATK/ACC) now count as roles. 45/46 meta kits found; only Olynyx is on neither site.
- Second copies aren't built (`build_duplicates: false`). Hydra keys regenerated without Ukko #2 / Pythion #2: Ursala joins Key 1, and Keys 2 and 3 are reshuffled. All three keys still cover Hex / Veil / Provoke / Decrease ATK / Block Buffs.
- Cat's Gaze → Siegfrund the Nephilim (HellHades relic tier list: "any non-HP-based direct damage dealer", lists Siegfrund). Runner-up Fahrakin.

## 2026-12-07 (souls + awakening)
- Added the Altar of Souls collection (113/130) and soul currencies: `data/souls.md`, `data/souls.json`; summary in `plan/account-state.md`.
- New `Awakening` column in `data/roster.csv` / `awakening` in `roster.json` (0–6; blank = not recorded). `pipeline/roles.py` uses it as a tie-breaker (+1.5 per awakening star; never outweighs a missing boss role). CLAUDE.md records the rule. Awakening priority list in account-state.

## 2026-12-07 (account sync)
- New `pipeline/account_sync.py`: reads Raid screen recordings/screenshots (local file or Drive link) with Gemini and merges champions, awakening, relics, Faction Wars stars and other progress into the repo. Tested on a synthetic card: rank, level, awakening, relic and FW stars came back correct. Environment now allows drive.google.com and drive.usercontent.google.com.

## 2026-12-07 (first real account sync)
- Read the 2026-12-06 screen recording (from Drive). Gemini named champions correctly but reported awakening 0 for everyone. Star colours, checked by eye: red = awakening, pink = ascension, gold = rank. New `pipeline/header_reader.py` reads names with Tesseract OCR and counts red stars from pixels: 6 fps, and a reading counts only when 2+ consecutive frames agree. 199/201 roster champions read; spot-checked by eye.
- Awakening filled into the roster: 9 champions at 5 (Dorothy, Ezio, Cowardly Lion, Skeuramis…), 3 at 4 (incl. Fahrakin, still level 9), 14 at 3, 7 at 2, 30 at 1. 10 Epics the first roster pass missed were added (Fayne, Hope, Carlinia, Corpse Collector, Defiled Sinner, Kytis, Skullcrown, Alika, Old Hermit Jorrg, Frostbringer). The roster is now 211.
- Awakening weight in roles.py cut to 0.5/star after 1.5 knocked Veil and Hex out of two Hydra keys. Plan: Pythion into Hydra K1, Scarecrow into K3 (all keys now have an ACC aura). New Demon Lord team: Fahrakin, Brogni, Fayne, Khamir, Ezio. Chimera A: Siegfrund, Ruella, Jeroboam, Khamir, Pythion. FW table refreshed. Build order now notes levels: Siegfrund 8, Gaellut 1, Fahrakin/Searsha/Dhukk 9.
- Hydra and Demon Lord progress from the recording are in account-state. Gemini's wrong dry run was discarded.

## 2026-12-07 (synergy + Nightmare focus)
- pipeline/roles.py scores **synergy** from kit text: partner passives, poison/HP Burn detonators, team-up/ally attacks firing debuffing A1s, Veil-dependent debuffs (Ezio), cooldown cutters, buff/debuff extenders, Oz Unity, a penalty for stacked HP Burners. Capped at +6 per pick; every team lists the pairs it found.
- The Hydra head counters (Hex, Veil, Provoke, Decrease ATK, Block Buffs) are now mandatory in every key.
- Hydra plan is Nightmare-first: Key 1 (Nightmare) = Stonebound Thisbe, Theimios (lead, 60 ACC aura), Brogni, Ezio, Mighty Ukko, Wallmaster Othorion; Keys 2-3 (Hard) drafted from the rest. Levels from the collection read decide only who must be levelled (Thisbe, Theimios, Ukko 50 → 60 first).
- Build order reordered for Nightmare first, then Faction Wars.

## 2026-12-08 (Nightmare key revision, user feedback)
- User: Theimios wants poisons on the heads; Ukko, Othorion and Thisbe carry the same debuffs.
- roles.py: a third carrier of the same role now costs points, so Othorion leaves the Nightmare key and Dorothy joins (fills Weaken). Poison rules split: Sensitivity +4, poisons feeding Theimios' Evade +3, activation (extra ticks) +2. The Veil rule ignores self-veiled champions; Ezio veils himself, so the claimed Theimios→Ezio Veil synergy was wrong and is removed.
- Nightmare key: Theimios (lead), Thisbe, Ukko, Ezio, Dorothy, Brogni. Toragi is the Ezio swap if activation is seen to strip stacks in game. Key 2 now has Geomancer and Othorion.

## 2026-12-08 (second recording: skills, Pelagus, Hydra research, fusion)
- New `pipeline/skill_reader.py`: skill-book levels from the Tavern "Upgrade Skills" screen (OCR, 2-frame agreement). 63 champions read; Siegfrund's from his detail screen.
- Pelagus the Wavewalker added (Legendary, Argonites; AoE Weaken, Block Passive Skills).
- Siegfrund is level 60 (the old "8" predated his levelling); levels now merge across all collection reads.
- Demon Lord: user runs Ultra-Nightmare Quick Battle (37.76M / 39.65M).
- YouTube research via Gemini (DanMind, EPYRE Bibi ×2, Dissonance, Cece Raid): Hydra needs two damage dealers; Nightmare targets 420 ACC / 420 RES / 251 SPD; masteries Warmaster/Helmsmasher for dealers, Defense+Support for supports; fusion consensus Gnut.
- roles.py: damage dealers are a required Hydra role (count 2); only team Veils count (Ezio's self-Veil no longer does); level penalty under 50 raised; Thisbe pinned in the Nightmare key (config `nightmare_core`).
- Nightmare key: Theimios (lead), Thisbe, Siegfrund, Geomancer, Dorothy, Brogni. Books: 5 Mythical tomes → Siegfrund; Epic → Thisbe A2; Legendary → Theimios A1, A3, A2, then Ukko, Lysanthir.
- Fusion revisited at the user's question: Packmaster Shy'ek (2) now + Krokhad (3) later as the Nightmare Hydra pair (user owns a Fellhound, one of Shy'ek's beasts); Gnut stays the all-round fallback.

## 2026-12-09
- Mythical tomes go to Siegfrund's Base Form (A3, A2, then A1); Alternate Form later. Legendary tomes: Scarecrow first (user's call), then Theimios A1. Epic: Thisbe A2.
- Fusion: swaps need a completed fusion. Next fusion is Jaxios Zale (Dec 14, Arena pick, not must-fuse per EPYRE Cob); advice is complete-and-swap for Gnut, or Shy'ek, or skip.
- Fusion-token mechanics corrected from Cece's video: the swap happens *during* a live Classic or Hybrid fusion, and you still have to finish it. Tokens are refunded if you don't finish. Owned champions are greyed out.
- User decision: no token swap on the December (Jaxios) fusion; maybe a low-spend attempt, mostly a skip. Tokens held at 3.
- Nightmare Hydra cleared (3 keys, 2026-12-08). Focus moved to multi-faction content: new `plan/faction-plan.md` covering FW crypt order and level-ups, Cursed City and the Talent Tree. roles.py: FW teams now need a nuker, CC, a reviver and a healer (EPYRE Bibi FW guide), prefer levelled champions, and list who to level.

## 2026-12-11
- Joan the Luminant added (Mythical, Banner Lords; roster 213); kit fetched; she leads the Banner Lords crypt. roles.py: AyumiLove's Ally_BasicAreaAttack tag no longer counts as a team-up attack (it wrongly credited Siegfrund, Joan, Othorion and Galapo).

## 2026-12-13
- Scarecrow fully booked; Folan awakened 6★ with Crushing Rend; Sacred Order FW done (fw-complete.json).
- Cat's Gaze rethought: Armina now (Barbarians next), Joan the Luminant long-term; Siegfrund no longer in any remaining crypt.
- Next Legendary books for FW: Mighty Ukko (A3 first), then Skeletor.
- FW screenshots 2026-12-13: 730/945; crypt table re-sorted by next opening time, with a levelling queue.
- General Legendary book order: Ukko → Theimios → Jeroboam → Skeletor. Scarecrow's skills marked maxed in the skills JSON.

## 2026-12-14
- Corrected: skill tomes go to a random skill, so advice now names champions, not skills. New `plan/build-priority.md`, a single ordered queue: FW level-ups by crypt opening, tomes (Ukko → Theimios → Jeroboam → Skeletor; Mythical Siegfrund → Joan; Epic Thisbe), masteries and gear presets, parked items.
- Cat's Gaze: stays on Siegfrund. The user's rule is the best account-wide nuker, so the Armina note is withdrawn. AyumiLove 11-mode total: Siegfrund 51, Joan 47, Othorion 46, Teox 43.
- Cat's Gaze → Wallmaster Othorion, from the user's Hydra experience (Siegfrund weak as damage). roles.py DEALERS: Siegfrund out, Folan and Othorion in (sourced to the user's runs); role-teams regenerated.
- Siegfrund rebuild: tank (HP/DEF, Regeneration), aimed at his last-one-standing Alternate Form revive (HellHades Alternate Form Tank preset). Added to build-priority.
- Siegfrund: the user says he's fine in dungeons and FW. No rebuild; a Hydra-only tank preset instead. His damage grows with Mythical tomes and awakening.
- Siegfrund's books maxed (user). Mythical tomes now go to Joan.

## 2026-12-21
- build-priority: HellHades builds for Joan (two presets), Othorion and Ukko; mastery order Othorion → Joan → Ukko → Armina/Scyl → Theimios. The Dec 20 recording couldn't be read (private on Drive).

## 2026-12-21
- Dec 20 recording synced: Mina (Mythical) and Wurlim Frostking added (roster 215); awakenings Joan 1, Magnarr 5, Valeria 2 (OCR, checked by eye; Gemini's "awakening 1 for all" rejected). Kits fetched, role-teams regenerated.
- Meta pass since Dec 13 (research/2026-12-21-weekly.md): Talent Tree live (core pins permanent; one alliance → Telerian League), Abyss Devourer fixes in March, Chimera rewards by total trials in spring.
- build-priority: Mina after Joan for levels and Mythical tomes; Talent Tree section; Cat's Gaze still needs moving in game.

## 2026-12-21 (masteries)
- Read the mastery tab of every champion page in the Dec 20 recording: data/account-snapshots/2026-12-21-masteries.md.
- Othorion is already fully mastered, so he leaves the mastery queue. New order in plan/build-priority.md C1b: Joan → Ukko → Armina/Scyl → Siegfrund (0/15, Defense + Support for the Hydra tank role) → Theimios → Scarecrow 8→15 → Mina.

## 2026-12-21 (Mina vs Mikage)
- Lady Mikage (permanent Shadowkin Mythical fusion; the user has the pieces and a 3★ soul) added to the build queue behind Mina: levels A8, Mythical tomes after Mina, masteries after Mina. Sources: AyumiLove pages (Oct 2026), HellHades pages (Apr 2026).

## 2026-12-22 (Mina corrected)
- The user questioned Mina's rating and was right. KruYseN's Nov 30 tier list has her in C ("needs a buff"); Mazoku HQ (Aug 31) likes her only against bosses that fill their own Turn Meter. She can't change form at will: she has to die and be revived.
- Queue: Mina moved to hold (no tomes or masteries). Scarecrow and Vogoth lead the Undead levels; Mikage is next for Mythical tomes after Joan.
- Not checked: Ja3's Dec 14 arena list and ASH's Sept list (the video reader timed out).
- HellHades ratings are readable: `https://hellhades.com/wp-json/hh-api/v3/raid/ratings/<post id>` (id is in the champion page's `wp-json/wp/v2/champions/<id>` link). Overall 1-10: Mina 9 / 9, Mikage 10 / 9 (base / alternate); clan boss 8 / 8 vs 10 / 6; Hydra 8 / 8 vs 10 / 7. AyumiLove's stars look like these numbers halved, so the two sites aren't independent evidence. The sites like Mina; the hands-on reviewers don't. Mina stays on hold.

## 2026-12-22 (Siegfrund masteries)
- Siegfrund goes first in the mastery queue with HellHades' "Wave Nuker" setup (Offense to Helmsmasher + Defense). The earlier Defense + Support advice was wrong for how he's used: it only pays off in his Alternate Form.

## 2026-12-22 (Joan masteries)
- Joan: HellHades' Base Form setup, Defense + Support with Timely Intervention, because her planned teams already have a nuker.

## 2026-12-22 (relics and stat targets)
- New plan/relics-and-stats.md from the Dec 20 recording's relic storage and stat panels plus HellHades' relic picks.
- Cat's Gaze now goes to The Tin Woodman: HellHades doesn't list it for Othorion, whose first pick is an Irethi Coronet, and the account has two.

## 2026-12-25 (Dec 25 recording, Jaxios fusion verdict)
- Roster 219: Mithrala Lifebane, Kro'khad the Throatripper, Gracchos Turn-drake, Tatsu. Kits fetched.
- Jaxios fusion can't be finished from the events left (14 of 16 Rares); tokens held for Packmaster Shy'ek, now that Kro'khad is owned.
- Build queue: Mithrala, Joan, Kro'khad first. Dec 25 stats for Othorion, Tin Woodman and Scarecrow.

## 2026-12-29
- New relic Volcardiac Heart assigned to Joan (replaces the Journal of Necrotos move).
- Arena attack and defence rebuilt around Khamir's 311 SPD. Cat's Gaze is on Tin Woodman and a Wand of Submission is on Ukko (user).
