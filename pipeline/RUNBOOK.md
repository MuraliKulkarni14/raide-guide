# Weekly Raid meta pipeline — runbook

This file is what the weekly scheduled session follows. Read `CLAUDE.md` first; its rules (names-only roster, game rules, research standards) apply throughout.

## Stages

| # | Stage | Who | Output |
|---|---|---|---|
| 1 | **Scout** — search the last 30 days of YouTube per priority mode (Hydra, Demon Lord, Chimera, Faction Wars) and per key champion; drop Shorts; rank by views, recency and query overlap | `pipeline/scout.py` (YouTube Data API v3) | `runs/<date>/candidates.json` |
| 2 | **Watch** — send the top videos (3 per mode, 15 max, never one already watched) to Gemini, which processes the video and returns the teams actually used, with roles, timestamp and confidence | `pipeline/watch.py` (Gemini API) | `runs/<date>/extractions.json`, `cache/watched/<id>.json` |
| 3 | **Feasibility** — match every champion against `data/roster.csv` | `pipeline/feasibility.py` | `runs/<date>/feasibility.md` / `.json` |
| 3b | **Roles** — refresh AyumiLove kits for the roster (abilities + per-mode star ratings), rebuild role-based teams per mode, and for every video team explain *why* each champion is there (its roles) and which owned champion covers those roles | `pipeline/kits.py`, `pipeline/roles.py` | `data/kits.json`, `plan/role-teams.md`, `runs/<date>/substitutes.md` |
| 4 | **Substitute + skeptic** — Claude's judgement, below | the weekly Claude session | `research/<date>-weekly.md`, plan edits |

Run 1–3 with `bash pipeline/run.sh` (date defaults to today, UTC).

## Stage 4 — what Claude does with `feasibility.md`

1. **Keep** teams where every champion is owned. These are direct candidates.
2. **Substitute** by role, starting from `runs/<date>/substitutes.md`: for each missing champion it lists the roles that champion brings to that mode and the owned champion covering most of them (plus what is lost). Accept a substitute only if it keeps the roles the boss demands (Hydra: Hex, Veil, Provoke, Decrease ATK, Block Buffs per `pipeline/roles.py` MODES). Teams can be rebuilt fully this way; say how many roles were lost. Respect the Hydra lock against `plan/team-plan.md`'s keys.
3. **Skeptic pass** — for each candidate, try to break it before keeping it:
   - Low-confidence extractions or any `unclear` champion → not used for a plan change; note only.
   - Does a second source agree (another video this run or in `cache/watched/`, or the champion's own page)? One-video picks are labelled "single source".
   - Game rules: Hydra keys need 18 different champions across 3 keys (second copies count separately); Demon Lord must be a **killable Quick Battle** team (no Maneater speed-tuned unkillable); the user's priorities are Hydra, clan bosses, Faction Wars.
   - Does it actually beat what `plan/team-plan.md` already has? Compare head/role coverage and AyumiLove mode stars (`plan/role-teams.md`). If not clearly better, don't change the plan.
   - Sanity-check generated role flags against the skill text in `data/kits/<slug>.json` before relying on them (the parser reads tags + "places [X]" sentences).
4. **Write** `research/<date>-weekly.md`: one short section per mode: proposed changes (team, what each champion brings, video link with `&t=` timestamp, single/multi source), then "Watched, not adopted" and "Out of reach" in one line each. Include Gemini token usage from the extractions.
5. **Update** `plan/team-plan.md` only for picks that passed the skeptic pass, and add a CHANGELOG line. Commit and push to `main`.
6. **Living doc** (https://claude.ai/artifact/RRgxeAW5H64wGscnxnwA8c): if the Claude Docs tools are available in the session, apply the same plan changes there; otherwise say in the summary that the doc wasn't updated.
7. **Finish** with a short summary: what changed, what was watched, anything that failed (a missing key, a quota error, a video Gemini couldn't read).

## Failure handling
- HTTP 400/403 from googleapis.com or generativelanguage.googleapis.com → the API key is missing or invalid in the environment's Network secrets. Report it and stop; don't invent results.
- YouTube quota exhausted (403 `quotaExceeded`) → use the candidates found so far.
- A video that Gemini rejects (private, age-restricted, too long) is skipped; the rest continue.

## Account sync (screen recordings → repo)
`python3 pipeline/account_sync.py [--dry-run] <file or Drive link> ...` uploads the recording or screenshots to the Gemini File API (free tier; Google deletes them after 48 h). It reads champions (rank, level, awakening, empowerment), relics, Faction Wars stars and other progress. It writes `data/account-snapshots/<date>-<n>.json` and a `-diff.md`, then updates `data/roster.csv`/`.json` (new champions, Awakening).
- **Drive links:** the file must be shared as "Anyone with the link → Viewer". A private file makes Drive return a sign-in page, and the script stops with that message. Downloads land in `data/account-snapshots/incoming/`, which git ignores.
- After a sync: review the diff (new names may be misreadings), run `pipeline/kits.py` for new champions, then `pipeline/roles.py`. Commit the snapshot and diff, but never the video.

## Account captures
Zips from `tools/raid-capture` land in the Drive folder "Raid Recording" (id 1hnurYv1uKEBnyRLTXGhLW2oaQFMqHM6A).
Preferred: the user's HellHades "Live" share link (exact; the user runs the extractor, the link follows). The link is
private: it lives in the scheduled task's prompt and never goes in the repo. Also picture zips and saved .json files. All go through `python3 pipeline/change_report.py SHARE_LINK_OR_FILE`, which compares with
`data/account-latest.json` and prints the changes without saving. Look at the picture for any new champion or
awakening change read from a screenshot, then rerun with `--apply --drive-id ID` (add `--from
data/account-snapshots/incoming/last-readings.json` to skip a second read). New roster rows need rarity and faction.
The roster source is `data/roster.csv`; `roster.json` is rebuilt from it, so edit both.
