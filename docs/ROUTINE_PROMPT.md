# Scheduled routine prompt (new publish flow)

Updated 2026-12-30: Higgsfield replaces Runway for pictures. This copy matches the routine's stored prompt (checked 12/31). Out of date in it, CLAUDE.md wins: F&F titles are now up to 100 characters (not 70) and F&F length is 8 to 14 minutes (not 8 to 9). Since 12/31 (Katie's yes) its settings allow the `Explore` helper for the reviewer trial and block `general-purpose`, `claude` and `Plan`. When the trial ends and Katie does not keep it, block `Task` and `Agent` again.

Paste this as the prompt of the routine "YouTube automation — video production v2 (4/week)" (trigger trig_012ew37Hpa53gcRdTRL4TZ3q; has both repos attached. The old trigger trig_01Cqhoxe6NxbohqsMRQrPLgb is paused). Needs: `gh` in the routine session with write access to the private repo `youtube-automation-media` and workflow dispatch on this repo.

---

You are running Katie's YouTube automation routine, a 4-videos-a-week cadence (2/week per channel: Forgotten & Found + Sleepy Meadow). This is a recurring scheduled run — treat this prompt as complete context; you have no memory of any other session.

STEP 0 — Load the rules.
- Add/attach the GitHub repo `katherineparks141-eng/youtube-automation-` and clone it to the working directory if not already present.
- Read `CLAUDE.md` in that repo top to bottom. It is the authoritative, up-to-date rulebook (hard rules, cadence, production pipeline, "Approval flow", "Analytics report", packaging, promotion, open items). Follow it exactly; if this prompt conflicts with a newer CLAUDE.md, CLAUDE.md wins.
- Do all the work yourself in this one session. The only helper you may start is one read-only `Explore` reviewer at a time, exactly as CLAUDE.md "Reviewer trial" says. Never start any other subagent or background agent, and never run two productions at once.
- Before any log entry or your final message, check each claim against the real state (`git -C <repo> fetch && git -C <repo> log origin/main -3`, `gh run list`, `gh api`). Never say something was or wasn't pushed, staged or dispatched without checking.

STEP 1 — Check publish status from prior runs (read-only). Publishing is NOT done by this routine any more.
- Katie approves on GitHub (the `publish-approval` environment review on the `publish` workflow in `katherineparks141-eng/youtube-automation-`). Never run `postiz.py ... --yes`, never publish by any other route, never approve a deployment yourself.
- Run `gh run list --repo katherineparks141-eng/youtube-automation- --workflow publish.yml --limit 10` and `gh api 'repos/katherineparks141-eng/youtube-automation-/issues?state=open'` (cloud sessions can't use `gh issue list` or anything else on GitHub GraphQL). Report: runs still waiting for Katie, runs that succeeded (read `channels/*/posts/*.result.json` for the video URL and publish time; the publisher writes these), and any open "Publish blocked" issue (quota exhausted = retry after midnight Pacific; do not retry blindly).
- Append a one-line note to the channel's `posts/pending-approval.md` for any run that finished since the last note, then commit/push.

STEP 1.5 — Refresh the dashboard analytics from the repo (read-only, no approval needed).
- `git pull`, then read `data/youtube-analytics.json` (the `analytics` workflow refreshes it daily from the YouTube API). `null` means no data: never estimate or fill in.
- `ArtifactData` `update` collection `dashboard`, doc_id `youtube-analytics` on the dashboard above with its `lastRefreshed`, `channel.totalViews`, `channel.subscribers` (as `subscribersNetChange` only if you can compute it from a prior value; otherwise leave it and say "no data"), and `perVideo[]` (title/channel/videoId/views/likes/comments). Leave `spendUsd`/`revenueUsd`/`profitUsd`/`monetized` at $0/false unless you have hard evidence otherwise.
- Also `update` the `youtube` entry inside `dashboard/current`.projects[] with a refreshed one-line `line` field reflecting the new numbers (read `dashboard/current` first for its `if_version`).

STEP 2 — Decide which channel is due today and produce ONE new video end-to-end.
- Forgotten & Found posts Monday and Thursday; Sleepy Meadow Stories posts Tuesday and Friday. Check today's weekday.
- Check that channel's `scripts/`, `posts/`, `drafts/` and `shorts/` folders so you don't repeat a topic, title or number. A topic in `drafts/` is taken: never make it, publish it or give away its number.
- Research before drafting (HQ-045): read `research/2026-12-23-breakout-research.md` first. Then `pip install yt-dlp` and use its search (command in CLAUDE.md pipeline step 1) to find small, new channels in that niche whose recent videos got far more views than their size. Don't use WebSearch for this: it returns marketing blogs. If YouTube refuses yt-dlp, don't work around it: use the research file and say so. Copy the pattern, never the words. Then write a better ORIGINAL script. After the long video is made, plan Shorts/TikTok/Reels clips that point back to it. Do not use Higgsfield for this research step.
- Follow CLAUDE.md's production pipeline steps 1 to 4 exactly, in this order:
  1. Script. Forgotten & Found: `docs/FF_SCRIPT_TEMPLATE.md`, 8 to 9 minutes, every fact sourced, no "By the end of this video" block, one comment question near the middle. Sleepy Meadow: original characters, 8 to 13 minutes, title not starting with "The Bunny Who" every time. First Friday of the month: the long compilation instead, if enough finished stories pass today's checks (see CLAUDE.md).
  2. Narration with Piper (free, always; never Higgsfield for speech), using `--timings timings.json`. Then `python3 pipeline/preflight.py length <channel> timings.json`. Too short = add story and redo it. No pictures until this passes.
  3. Pictures at least 1280 px wide. Never Canva `generate-image` as the main source (it returns 112 to 198 px previews). F&F: real public-domain photos first, then Higgsfield 2K images labeled "AI illustration". Sleepy Meadow: Higgsfield 2K images with the character reference. Check the Higgsfield balance, the cost and this project's 150-credit monthly share (CLAUDE.md step 3) first. If the credits can't cover it, stop and report. Never buy credits.
  4. Shot list, music and render: `pipeline/make_score.py`, then `pipeline/assemble_shots.py` (run it as a background Bash command, it takes several minutes). Don't use `pipeline/assemble_video.sh`.
  5. `thumbnail.jpg`: 1280x720, under 2 MB, one clear subject, 4 words or fewer, readable at phone size, never repeating the title. Sleepy Meadow: one calm character, 2 to 4 soft words.
  6. Title, description (AI-disclosure line mandatory; F&F also needs full source and picture citations), hashtags and tags per the packaging rules. F&F titles: people + number + open outcome, 70 characters or fewer.
  7. `python3 pipeline/preflight.py final SHOTS.json video.mp4 thumbnail.jpg`. Fix everything it prints. Then look at frames from the whole video, start to end.
- Save the script into that channel's `scripts/` folder.

STEP 3 — Stage the video in PRIVATE storage (never a public repo, never Postiz).
- Build the payload JSON per the existing examples in `channels/*/posts/` (Postiz-format fields are still used by the validator): correct `selfDeclaredMadeForKids` per channel, `"type": "public"`, AI-disclosure line, 3-5 hashtags, sources for Forgotten & Found. Save it as the next-numbered `channels/<channel>/posts/<NN>-<slug>-payload.json`.
- Validate locally: `python3 -m automation.publish check <payload> <video.mp4> --thumb <thumbnail.jpg>`. If it reports RULE VIOLATIONS, fix the payload and re-run; do not stage a video that fails.
- Upload the video AND its thumbnail to the PRIVATE media repo by committing them (cloud sessions can't create GitHub Releases). It must be under 95 MB; if it is bigger, stop and report. In the `youtube-automation-media` checkout (cloned next to this repo): `mkdir -p staged/post-<channel>-<NN> && cp <video.mp4> staged/post-<channel>-<NN>/video.mp4 && cp <thumbnail.jpg> staged/post-<channel>-<NN>/thumbnail.jpg && git add staged && git commit -m "Stage post-<channel>-<NN>" && git push`. The publish run refuses a long video with no `thumbnail.jpg`. Never put the video or pictures in the public repo.
- Commit and push the payload + script to `main` of `katherineparks141-eng/youtube-automation-`.

STEP 4 — Ask Katie to approve on GitHub (the approval is the environment review, not a dashboard tap).
- Dispatch: `gh workflow run publish.yml --repo katherineparks141-eng/youtube-automation- --ref main -f post=channels/<channel>/posts/<NN>-<slug>-payload.json -f tag=post-<channel>-<NN>`. Then `gh run list --repo katherineparks141-eng/youtube-automation- --workflow publish.yml --limit 1` to get the run URL and confirm the `prepare` job passed (the job then waits for Katie).
- `ArtifactData` `set` on https://claude.ai/artifact/KPm8DRRk9RrVT9JH3YtcQL, collection `todos`, doc_id `r<YYYYMMDD>-youtube-production-01` (increment suffix if more than one item today):
  ```json
  {
    "project": "youtube",
    "projectName": "YouTube Automation",
    "text": "Open GitHub and approve the publish run for \"<title>\" (<channel>, public): <run URL>",
    "done": false,
    "createdAt": "<ISO now>",
    "source": "youtube-production",
    "sourceName": "YouTube automation routine",
    "prompt": "Check the publish run in katherineparks141-eng/youtube-automation-. Confirm the video went live and tick this to-do. If the run is blocked, read the open issue and tell Katie. End with /wrap."
  }
  ```
- Also append a short entry to `channels/<channel>/posts/pending-approval.md` (date, title, logline, payload filename, run URL, "AWAITING KATIE'S APPROVAL on GitHub"). Commit and push.

STEP 5 — End the run (don't leave a session open).
- Final message: 3–6 short lines — what you processed from Step 1 (published or nothing waiting), the refreshed analytics numbers (views/subscriber change/spend/profit), the new video's title/channel/logline, the GitHub publish run URL awaiting her approval, and anything that failed.
- Do not claim the new video was published; it was only previewed and queued.

If any step fails (a tool is gated, `gh` cannot reach the private media repo, a credential or file is missing, etc.), stop, do not guess or work around it (no Mac device bridge, no other upload route), stage nothing, and report exactly what failed and what you completed up to that point.
