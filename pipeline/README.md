# Raid meta pipeline

Scout (YouTube Data API) → Watch (Gemini processes the video) → Feasibility (roster match) → Substitute + skeptic (Claude). Runs weekly as a scheduled task; see `RUNBOOK.md`.

## Keys (one-time setup)
Both keys go in the **raide-guide** cloud environment's settings → **Network secrets**, sent in the header `x-goog-api-key` (no prefix):

| Host | Key |
|---|---|
| `www.googleapis.com` | YouTube Data API v3 key (Google Cloud Console → enable "YouTube Data API v3" → Credentials → API key) |
| `generativelanguage.googleapis.com` | Gemini API key (Google AI Studio → Get API key) |

The scripts send a placeholder header that the environment's proxy replaces with the saved key. For a local run, `YOUTUBE_API_KEY` / `GEMINI_API_KEY` env vars are used instead.

## Cost and limits
- YouTube: ~30 searches a run × 100 units = ~3,000 of the 10,000 free daily units.
- Gemini: up to 15 videos a run at low media resolution; usage per video is logged in `runs/<date>/extractions.json`. Lower `max_videos_to_watch_total` in `config.json` to spend less.
- A watched video is cached in `cache/watched/` and never sent twice.
