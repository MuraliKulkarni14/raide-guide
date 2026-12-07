# Raid meta pipeline

Scout (YouTube Data API) → Watch (Gemini processes the video) → Feasibility (roster match) → Substitute + skeptic (Claude). Runs weekly as a scheduled task; see `RUNBOOK.md`.

## Keys (one-time setup, free only)
Rule: **no billing account anywhere.** Without one, Google cannot charge; when a free limit is hit the API just refuses and the run stops.

**YouTube Data API key** (Google Cloud Console)
1. Create a project. Do **not** link a billing account.
2. APIs & Services → Library → enable **YouTube Data API v3**.
3. Credentials → Create credentials → API key.
4. When asked for restrictions:
   - *Application restrictions*: **None**. (Calls come from Claude's cloud machines, so website/IP/Android/iOS restrictions would block them.)
   - *API restrictions*: **Restrict key** → tick only **YouTube Data API v3**. Then a leaked key can't be used for anything else.

**Gemini API key** (Google AI Studio, aistudio.google.com → Get API key). Leave it on the **free tier** (don't "upgrade" or set up billing). The key is already limited to the Gemini API. Note: on the free tier Google may use prompts and responses to improve its products; here that's only public YouTube links and the extraction prompt.

**Save both** in the `raide-guide` cloud environment → Edit → **Network secrets**, header `x-goog-api-key`, no prefix:

| Host | Key |
|---|---|
| `www.googleapis.com` | YouTube Data API key |
| `generativelanguage.googleapis.com` | Gemini API key |

The scripts send a placeholder header that the environment's proxy replaces with the saved key. For a local run, `YOUTUBE_API_KEY` / `GEMINI_API_KEY` env vars are used instead.

## Free-tier guards
- YouTube: ~30 searches a run × 100 units = ~3,000 of the 10,000 free daily units.
- Gemini: at most 10 videos a run, 30 s apart, low media resolution, videos over 40 minutes skipped (to stay under the free per-minute token limit). A per-minute limit is waited out once; a daily limit stops the run. If the newest Flash model has no free quota, the next one is tried.
- A watched video is cached in `cache/watched/` and never sent twice.
- Free-tier limits are set by Google and change; the run log says when one was hit.
