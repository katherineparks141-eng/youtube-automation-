# Forgotten & Found — pending approval log

## 2026-12-31 (scheduled run, afternoon) — today's video already sent, no second one made
- `gh run list --workflow publish.yml --limit 10`: today's F&F payload (17, Andrée's balloon) already
  has a `publish.yml` run started today (`52975793231`, dispatched this morning, completed success,
  published 13:51:29Z, live at https://youtu.be/dvS46MJik5A). Per CLAUDE.md step 0 ("today's video
  already sent"), that means today's video is done — no second F&F video made, no second dispatch,
  no credits spent. No open "Publish blocked" issues (`gh api .../issues?state=open` → `[]`).
- STEP 1.5: dashboard analytics (`dashboard/youtube-analytics` and the `youtube` project card on
  `dashboard/current`) were already refreshed by the same earlier session today (`lastRefreshed`
  2026-12-31T14:05:57Z, subscribers 3, totalViews 4,347, subscribersNetChange +1 vs. 12/30's 2) —
  confirmed current, nothing stale to re-push.
- `python3 pipeline/preflight.py net`: Wikimedia photos, Wikimedia Commons, Library of Congress,
  YouTube (yt-dlp), Higgsfield picture files, and map data all `ok`. Internet Archive `blocked`
  (agent-proxy 403, same known cloud-run limitation CLAUDE.md already notes for Hugging
  Face/Canva/cloudfront.net) — not a blocker today since no video is being produced. Moot either way:
  no new video due today.
- Next due: Sleepy Meadow "First Snow" on Fri 1/1; Forgotten & Found 18 (Carroll A. Deering) on Mon 1/4.

## 2026-12-31 (scheduled run) — "Andrée's balloon" (17) found staged, DISPATCHED for approval
- STEP 1: `gh run list --workflow publish.yml --limit 10` showed the last run (52975793231 is this
  run's own dispatch below) — nothing else waiting, no open "Publish blocked" issues.
- Per CLAUDE.md step 0 ("finished work first"): `posts/17-andree-balloon-payload.json` had no
  `.result.json`, and `staged/post-forgotten-and-found-17/` in the media repo already had both
  `video.mp4` (93 MB) and `thumbnail.jpg` from a prior session. That is today's video — did not
  produce a new one.
- `python3 pipeline/preflight.py net`: blocked (403, agent proxy network settings) for Wikimedia,
  Library of Congress, Internet Archive, yt-dlp/YouTube and Higgsfield picture files — same
  class of limitation as prior runs (YT-027, still open, needs Katie). Not needed today since
  nothing new had to be fetched.
- `python3 -m automation.publish check` on the payload + staged video/thumbnail: no rule
  violations. Approval hash `8e6b26eb1e89984067066494af2cadfbd9b6944763bb0e7e5ef3616921f5673f`.
- Extracted frames every 60s across the full runtime and looked at them start to end, plus the
  thumbnail: real archival photographs, drawn maps, on-screen captions 4 words or fewer, no
  AI-generated images (none needed — real photos only), thumbnail ("HE SAID IT LEAKED") doesn't
  repeat the title. Looks right.
- Dispatched `publish.yml` (`-f post=channels/forgotten-and-found/posts/17-andree-balloon-payload.json
  -f tag=post-forgotten-and-found-17`): run `52975793231`. `prepare` job passed; `publish` job is
  `waiting` on Katie's GitHub `publish-approval` review.
  https://github.com/katherineparks141-eng/youtube-automation-/actions/runs/52975793231
- Dashboard (`youtube-analytics` + `dashboard/current`.projects[] `youtube` line) refreshed; no
  fresher `data/youtube-analytics.json` pull exists yet today (still 12/30 19:13 UTC), so views/
  subscribers unchanged (flat at 2 subscribers, not estimated).
- Today (Thu) is Forgotten & Found's day; next F&F slot is Mon 1/4 (script 18, "Carroll A.
  Deering", is already researched and ready in `channels/forgotten-and-found/ready/18-carroll-deering/`).

## 2026-12-31 — "Andrée's balloon" (17) PUBLISHED
- Katie approved on GitHub within minutes of dispatch. Run 52975793231 succeeded.
  Public: https://youtu.be/dvS46MJik5A, thumbnail set. Per CLAUDE.md's 12/31 "today's video
  already sent" rule, no second F&F video made today. Katie HQ to-do `r20261231-youtube-production-01`
  ticked done.

## 2026-12-30 (evening, HQ-launched session): 17, "3 Men Flew a Leaking Balloon at the North Pole. The 4th Refused." STAGED, publish run not started
- Payload `posts/17-andree-balloon-payload.json`, script and sources `scripts/17-andree-balloon.md`, staged as
  `post-forgotten-and-found-17` (video + thumbnail).
- **2026-12-31 morning: remade with the `joe` voice Katie picked**, restaged under the same name. Now 9:51; chapter times updated.
- **2026-12-31 8:46 AM ET: publish run started** by the reopened 12/28 cloud session, approved by Katie, PUBLIC since 8:51 AM ET:
  https://youtu.be/dvS46MJik5A (run 52975793231). Don't start another run for 17.
- **Production routine: this is the Thu 12/31 video (CLAUDE.md step 0).** Check it, then dispatch `publish.yml`. Don't make another one.
- Also ready: 18 (Carroll A. Deering) in `ready/`, Shorts 03 and 04 in `shorts/` (each needs its own yes), and the Flannan
  correction in `posts/12-flannan-isles-correction.md` (needs one yes).

## 2026-12-30 — catch-up status (from result files, run logs and YouTube Studio)
- 15 (Wrangel Island) published 2026-12-30 19:09 UTC, run 52819724247, https://youtu.be/wW3dt9j3l1Q. Thumbnail failed: "forbidden" (issue #32); Studio shows intermediate features "Eligible", not enabled, so the channel is not phone-verified.
- 01-14 and Shorts 01-02 are live. Nothing else is staged or waiting. Run 50118073578 (13) is marked failed, but its result file shows it went live 2026-12-19.
- Routine runs 12/24 and 12/28 failed at launch (subscription error) and 12/25 has no run: nothing was made those days.

## 2026-12-23 — 15, "5 People Landed on Wrangel Island in 1921. Only She Came Home." HELD FOR MONDAY 12/28 (PUBLISHED 12/30, thumbnail refused)
- Katie said yes in chat to publishing this video, title and thumbnail on Monday 12/28. She still approves the run on GitHub.
- Payload `posts/15-wrangel-island-ada-blackjack-payload.json`, script `scripts/15-wrangel-island-ada-blackjack.md`, staged as
  `post-forgotten-and-found-15` (video + thumbnail).
- **Production routine: don't make, change or dispatch number 15.** Your next Forgotten & Found number is 16.
- Start the publish run on 12/28, not earlier: GitHub runs one publish at a time, so a waiting run would block the videos
  before it. A one-time task Katie OKd (youtube-publish-15-dec28, on her Mac)
  starts it on 12/28 at 12:00 PM ET.

## 2026-12-22 (scheduled run) — STEP 1 check: nothing new waiting
- Re-checked publish status: last run (50862011749, "The Isdal Woman") already confirmed
  success and logged (this file + result.json) by the session that dispatched it on
  12/21. No open "Publish blocked" issues. Today (Tue) is Sleepy Meadow's turn; producing
  story 15 there.

## 2026-12-22 — "The Isdal Woman" PUBLISHED
- Katie approved in chat; run `50862011749` succeeded. Public: https://youtu.be/S_cuj9o-Z6w

## 2026-12-21 (scheduled run) — "The Isdal Woman" PRODUCED, staged, dispatched for approval
- Pillar counts going in: UU 4, FH 4, LP 3, SB 2 (target 35/25/25/15) — UU most underweighted;
  picked a fresh UU topic not yet covered. Competitor research (WebSearch, per CLAUDE.md
  2026-12-09) again found no sourced ranking of this month's 500K+-view faceless mystery
  videos — same gap every prior run has hit. Researched the Isdal Woman case (Norway, 1970)
  directly: the research-gap hook is that her notebook, which most retellings call an
  "unbreakable cipher," was actually solved by Norwegian police within days — it was a plain
  travel log, not a spy code. Original script, not copied from any transcript.
  Script: `scripts/14-isdal-woman.md`.
- Narration via Piper (`en_US-lessac-medium`, `--speed 1.08`). Runtime: 4:46 (286.2s).
- Visuals: 7 scene illustrations + 1 thumbnail via Canva `generate-image`, generated
  sequentially. This session's network policy blocks the Canva full-resolution export host
  (`export-download.canva.com`) from Bash (403, confirmed via the agent-proxy diagnostics) —
  same class of limitation documented for `media.canva.com` in the Sleepy Meadow 14 log. Used
  the inline preview-resolution images (198x112) the MCP tool returns in-chat for assembly, per
  the same accepted workaround; images are soft after ffmpeg's Ken Burns upscale but legible.
  Still tried the full-resolution path first (added 8 pages to the reusable "Blank Documentary
  Carrier" design and exported), confirming the export step itself works — only the download of
  its output is blocked here.
- Payload (`posts/14-isdal-woman-payload.json`): `type: "public"`, `selfDeclaredMadeForKids:
  "no"` (hard rule 2), AI-disclosure line present, 5 hashtags (1 within the first 100
  characters), sources cited per hard rule 6. Validated clean: `python3 -m automation.publish
  check` reported no rule violations.
- Staged `video.mp4` (~12 MB, 4:46) to the private media repo:
  `staged/post-forgotten-and-found-14/video.mp4` (media repo commit `9951f04`). Payload + script
  committed and pushed to this repo (`b288861`).
- Dispatched `publish.yml` (`-f post=channels/forgotten-and-found/posts/14-isdal-woman-payload.json
  -f tag=post-forgotten-and-found-14`): run `50862011749`. `prepare` job passed validation;
  `publish` job is `waiting` on Katie's GitHub `publish-approval` review.
  https://github.com/katherineparks141-eng/youtube-automation-/actions/runs/50862011749
- Katie HQ to-do `r20261221-youtube-production-01` added (not a dashboard-tap approval per the
  legacy flow — her actual yes is the GitHub environment review).

## 2026-12-21 (scheduled run) — STEP 1 check: post 13 and both Shorts confirmed PUBLISHED
- Post 13 "The Flying Dutchman" (run 50118073578, dispatched 12/17): upload succeeded 12/19 but
  the first post-upload read 404'd, so the run itself failed and opened issue #21 before writing
  a result file; `verify()` got an 8-retry fix and the result file was added by hand that day
  (commit `2b7d924`, issue #21 closed). Confirmed live public: https://youtu.be/sgc7lbNNqRw.
- Shorts 01 (Flannan Isles hook test) and 02 (Dutchman teaser) both approved by Katie in chat
  12/19 and published via runs 50575750326 / 50575984165 (both success): https://youtu.be/g29CFkJE6WM,
  https://youtu.be/hM5Ae8C4UEA. Nothing is waiting on approval as of this run.

## 2026-12-17 (scheduled run) — "The Flying Dutchman" PRODUCED, staged, dispatched for approval
- STEP 1: re-checked publish status first. `gh run list --workflow publish.yml --limit 10`: latest
  run (`49605014356`, Sleepy Meadow 13, dispatched 12/15) completed success — already confirmed
  published 2026-12-16 (logged on that channel's own file). No open "Publish blocked" issues
  (`gh api .../issues?state=open` -> 0). Nothing else waiting in the queue.
- STEP 1.5: `data/youtube-analytics.json` already refreshed today (2026-12-17T17:01:41Z) before
  this run started: 4,277 views, 2 subscribers (flat), videoCount 25 (Flannan Isles and Sleepy
  Meadow 13 both now confirmed published and added to perVideo). Dashboard `youtube-analytics` doc
  and the `youtube` project card on `dashboard/current` both updated.
- STEP 2: today is Thursday — F&F's turn. Checked `scripts/`/`posts/` 01-12: Bell Witch, Roanoke,
  Dancing Plague, Pied Piper, Port Royal, Mary Celeste, Dyatlov Pass, Green Children of Woolpit,
  Dunwich, Great Molasses Flood, Thonis-Heracleion, Flannan Isles Lighthouse. Pillar counts before
  this one: UU 5, FH 2, LP 3, SB 2 (target weighting 35/25/25/15) — Folklore with a History (FH)
  most underweighted relative to its target; picked a fresh FH topic (no repeat of Pied Piper/Green
  Children of Woolpit): the Flying Dutchman. Competitor research via WebSearch first per the
  2026-12-09 rule (`watch`/`video-link-watch` skill still unavailable in this environment, same
  substitution every prior run under this gap has used): found no sourced, dated ranking of this
  month's 500K+-view faceless history videos — every result was an unsourced marketing/niche-guide
  blog; used the reliable finding instead (this niche is heavily saturated, established channels
  dominate) to lean into a genuine research-gap hook rather than volume. Researched the legend
  itself and found that the most-repeated "proof" (a future King George V's own 1881 logbook entry)
  doesn't survive a check against the primary Royal Navy archive (per folklorist Dr. David Clarke's
  own research) — used that gap as the hook, same pattern as the Flannan Isles script (12) applied
  to a different legend. Wrote an original script — new structure, not copied from any transcript.
  One search result (a Wikiwand mirror page) contained an embedded prompt-injection attempt — ignored,
  not acted on, flagged here per standing practice. No copyrighted characters — documented folklore/
  history. Script: `scripts/13-flying-dutchman.md`.
- Narration via Piper (`en_US-lessac-medium`, `--speed 1.08`; `piper-tts` installed fresh this
  session, voice model copied from the media repo's `voices/`). Runtime: 6:32 (392.5s).
- Visuals: 6 scene illustrations + 1 thumbnail via Canva `generate-image`, generated strictly
  sequentially (one call, poll to completion, verify content against its intended beat, next call).
  One regeneration needed: the first Fata Morgana attempt rendered as an old diagram plate with a
  fake caption bar (text artifact, inconsistent style) — caught on inspection, regenerated cleanly
  with no text/diagram elements. No `quota_cooldown` hit this run — all 7 produced via Canva, no
  Runway fallback needed. Full-resolution export workaround unchanged from prior runs: reused the
  existing disposable 1920x1080 "Blank Documentary Carrier" design (`DAHcCUwCMOk`, 35 pre-existing
  pages), added 7 fresh pages via `add_page`, inserted each image full-bleed via `add_image`, and
  verified each page's content against its intended beat via thumbnails before extracting frames
  (`export-design`'s `export-download.canva.com` / `media.canva.com` still blocked by egress policy
  this run too, confirmed again when a direct `curl` to `media.canva.com` failed with `CONNECT
  tunnel failed, response 403`) — used the inline 596x336 blob images the Canva tool had already
  saved locally from the verification read as the ffmpeg source frames, since the documented
  egress block makes `media.canva.com` unreachable directly. Thumbnail: a dramatic close-up of the
  glowing red ghost ship emerging from fog — the emotional hook, distinct from the title's
  informational hook.
- Assembled with `pipeline/assemble_video.sh`: 1920x1080, 19.7MB, well under the 95MB staging
  limit. Spot-checked frames at 10s, 230s, and 370s — clean upscale from the 596x336 source
  stills, no artifacts, no text/diagram remnants, visuals matched their intended beats.
- Payload (`posts/13-flying-dutchman-payload.json`): `type: "public"`,
  `selfDeclaredMadeForKids: "no"` (hard rule 2), AI-disclosure line present, 5 hashtags
  (`#ForgottenAndFound` within the first 100 characters), full source list, combination not
  identical to any of posts 01-12's sets. Validated clean via `python3 -m automation.publish check`
  (no RULE VIOLATIONS).
- **Staged**: video committed as `staged/post-forgotten-and-found-13/video.mp4` in the private
  media repo (commit `35599c1`). Script + payload committed to `youtube-automation-` main
  (commits `a6fe4ef`, `f34c604`).
- **Dispatched cleanly, no queue collision**: re-checked the queue immediately before dispatch —
  `gh run list` showed nothing waiting (last run, Sleepy Meadow 13, completed success 2026-12-15).
  `gh workflow run publish.yml --ref main -f
  post=channels/forgotten-and-found/posts/13-flying-dutchman-payload.json -f
  tag=post-forgotten-and-found-13` → run
  https://github.com/katherineparks141-eng/youtube-automation-/actions/runs/50118073578.
  `prepare` job completed success; `publish` job is `waiting` on Katie's `publish-approval`
  environment review. Katie HQ to-do `r20261217-youtube-production-01` created on the
  dashboard. **WAS AWAITING APPROVAL (resolved, see the 2026-12-30 status note).**

## 2026-12-15 (scheduled run) — STEP 1 check: "The Flannan Isles Lighthouse" confirmed PUBLISHED
- `gh run list --workflow publish.yml --limit 10` and `gh api .../actions/runs/49352113001/jobs`:
  the `publish` job (held `waiting` since 12/14) ran today at 15:08:19Z after Katie's GitHub
  approval and completed success. `12-flannan-isles-payload.result.json` confirms it went
  live, public: videoId `P1K-Ja9vN6w`, https://youtu.be/P1K-Ja9vN6w, published
  2026-12-15T15:08:31Z. No open "Publish blocked" issues (`gh api .../issues?state=open` -> 0).
  Nothing else waiting in the publish queue. Today is Tuesday — Sleepy Meadow's turn;
  resuming story 13 (stopped 12/11 on a Canva connector outage) on that channel's own log.

## 2026-12-14 (scheduled run) — "The Flannan Isles Lighthouse: Three Keepers Vanished Without a Trace" PRODUCED, staged, dispatched for approval
- STEP 1: re-checked publish status first. `gh run list --workflow publish.yml --limit 10`
  showed the latest run (`48609441454`, F&F 11 Thonis-Heracleion) completed success, already
  confirmed published on 2026-12-11. No open "Publish blocked" issues
  (`gh api .../issues?state=open` -> 0). Nothing waiting in the queue.
- STEP 1.5: analytics refreshed from `data/youtube-analytics.json` (lastRefreshed
  2026-12-14T02:18:22Z): 4,277 views (was 4,274, +3), 2 subscribers (flat), videoCount 23
  (was 22). `dashboard/youtube-analytics` and the `youtube` card in `dashboard/current`
  both updated on the Katie HQ dashboard.
- STEP 2: today is Monday — F&F's turn. Checked `scripts/`/`posts/` 01-11: Bell Witch,
  Roanoke, Dancing Plague, Pied Piper, Port Royal, Mary Celeste, Dyatlov Pass, Green
  Children of Woolpit, Dunwich, Great Molasses Flood, Thonis-Heracleion. Pillar counts
  before this one: UU 3, FH 3, LP 3, SB 2 (target weighting 35/25/25/15) — UU most
  underweighted relative to its target; picked Unsolved & Unexplained (UU) and a fresh
  topic (no repeat of Bell Witch/Roanoke/Mary Celeste/Dyatlov Pass). Competitor research
  via WebSearch first per the 2026-12-09 rule: current faceless history/mystery niche
  benchmarks were mostly third-party blog listicles without a reliable dated ranking;
  searched the Flannan Isles case itself directly and found that most existing coverage
  leans on an unverified "dramatic logbook" (sea monsters, a frightened keeper) that
  traces back to Wilfrid Wilson Gibson's 1912 poem, not the real investigation record —
  used that gap as the script's actual hook (lead with the documented Muirhead
  investigation, treat the famous logbook as the probably-fictional embellishment it is).
  Wrote an original script — new structure, not copied from any transcript. No
  copyrighted characters — documented history. Script:
  `scripts/12-flannan-isles-lighthouse.md`.
- Narration via Piper (`en_US-lessac-medium`; installed `piper-tts` under system
  `python3` 3.13 this session; voice model copied from the media repo's `voices/`).
  Runtime: 5:01 (301.4s).
- Visuals: 6 scene illustrations + 1 thumbnail via Canva `generate-image`, generated
  strictly sequentially (one call, poll to completion, verify content against its
  intended beat, next call). No `quota_cooldown` hit this run — all 7 produced via
  Canva, no Runway fallback needed. Full-resolution export workaround unchanged from
  prior runs: reused the existing disposable 1920x1080 "Blank Documentary Carrier"
  design (`DAHcCUwCMOk`, 22 pre-existing pages), added 7 fresh pages via `add_page`,
  inserted each image full-bleed via `insert_fill`, and verified each page's content
  against its intended beat from the edit response's own thumbnail before moving to the
  next (`export-design`'s `export-download.canva.com` URL still blocked by egress
  policy this run too) — used the 600x337 page thumbnails captured directly from those
  `insert_fill` responses as the ffmpeg source frames. Thumbnail: the lighthouse door
  standing open onto a dim, lamplit, empty interior against a stormy sky — the
  emotional hook, distinct from the title's informational hook.
- Assembled with `pipeline/assemble_video.sh`: 1920x1080, 16.3MB, well under the 95MB
  staging limit. Spot-checked frames at 10s, 150s, and 290s — clean upscale from the
  600x337 source stills, no artifacts, visuals matched their intended beats.
- Payload (`posts/12-flannan-isles-payload.json`): `type: "public"`,
  `selfDeclaredMadeForKids: "no"` (hard rule 2), AI-disclosure line present, 5
  hashtags (`#ForgottenAndFound` within the first 100 characters), full source list,
  combination not identical to any of posts 01-11's sets. Validated clean via
  `python3 -m automation.publish check` (no RULE VIOLATIONS).
- **Staged**: video committed as `staged/post-forgotten-and-found-12/video.mp4` in the
  private media repo (commit `bdd2202`). Script + payload committed to
  `youtube-automation-` main below.
- **Dispatched cleanly, no queue collision**: re-checked the queue immediately before
  dispatch — `gh run list` showed nothing waiting (last run, F&F 11 Thonis-Heracleion,
  completed success 2026-12-10/11). `gh workflow run publish.yml --ref main -f
  post=channels/forgotten-and-found/posts/12-flannan-isles-payload.json -f
  tag=post-forgotten-and-found-12` → run
  https://github.com/katherineparks141-eng/youtube-automation-/actions/runs/49352113001.
  `prepare` job completed success; `publish` job is `waiting` on Katie's
  `publish-approval` environment review. Katie HQ to-do
  `r20261214-youtube-production-01` created on the dashboard.
  **WAS AWAITING APPROVAL (resolved, see the 2026-12-30 status note).**

## 2026-12-11 (scheduled run) — STEP 1 check: "Thonis-Heracleion" confirmed PUBLISHED
- `gh run list --workflow publish.yml --limit 10`: run `48609441454` (dispatched
  2026-12-10, completed 2026-12-11) succeeded. `11-thonis-heracleion-payload.result.json`
  confirms it went live, public: videoId `ZXYVVmp5qMo`, https://youtu.be/ZXYVVmp5qMo,
  published 2026-12-11T15:57:41Z. No open "Publish blocked" issues
  (`gh api .../issues?state=open` -> 0). Nothing else waiting in the publish queue.
  Today is Friday — Sleepy Meadow's turn; producing the next bedtime story below
  (logged on that channel's own file).

## 2026-12-10 (scheduled run) — "Thonis-Heracleion: The Egyptian City That Sank for 1,200 Years" PRODUCED, staged, dispatched for approval
- STEP 1: re-checked publish status first. Both F&F 10 (Great Molasses Flood, Ebsz35V6O9M)
  and Sleepy Meadow 12 ("Missed Mama", KumlLskyERc) confirmed published via result.json +
  `gh run list`. No open "Publish blocked" issues. Nothing waiting in the queue.
- STEP 2: today is Thursday — F&F's turn. Checked `scripts/`/`posts/` 01-10: Bell Witch,
  Roanoke, Dancing Plague, Pied Piper, Port Royal, Mary Celeste, Dyatlov Pass, Green Children
  of Woolpit, Dunwich, Great Molasses Flood. Pillar counts before this one: UU 3, FH 3, LP 2,
  SB 2 (target weighting 35/25/25/15) — UU and LP both equally underweighted; picked Lost
  Places (LP) and a fresh topic (no repeat of Port Royal or Dunwich). Competitor research via
  WebSearch first per the 2026-12-09 rule: checked current faceless history/mystery channel
  benchmarks (Serious History, Decoding the Unknown, Mystery History) for hook/structure
  patterns, then researched Thonis-Heracleion itself against Franck Goddio/IEASM's official
  findings, Smithsonian Magazine, JSTOR Daily, Ancient Origins, The Past (World Archaeology),
  All That's Interesting, and Big Think. Wrote an original script — new hook (the statue/
  warship cold open), own structure and pacing, not copied from any transcript. No
  copyrighted characters — documented history. Script: `scripts/11-thonis-heracleion.md`.
- Narration via Piper (`en_US-lessac-medium`; installed `piper-tts` under system `python3`,
  3.13 this session; voice model copied from the media repo's `voices/`). Runtime: 5:31
  (330.7s).
- Visuals: 6 scene illustrations + 1 thumbnail via Canva `generate-image`, generated strictly
  sequentially (one call, poll to completion, verify content against its intended beat, next
  call). No `quota_cooldown` hit this run — all 7 produced via Canva, no Runway fallback
  needed. Full-resolution export workaround unchanged from prior runs: reused the existing
  disposable 1920x1080 "Blank Documentary Carrier" design (`DAHcCUwCMOk`, 15 pre-existing
  pages), added 7 fresh pages via `add_page`, inserted each image full-bleed via
  `insert_fill`, and verified each page's content against its intended beat from the edit
  response's own thumbnail before moving to the next (`export-design`'s
  `export-download.canva.com` URL confirmed still blocked by egress policy this run too) —
  used the 600x337 page thumbnails captured directly from those `insert_fill` responses as
  the ffmpeg source frames. Thumbnail: a dramatic hero shot of the colossal statue underwater
  lit by a diver's light — F&F thumbnails aren't held to Sleepy Meadow's calm-only rule, and
  it doesn't repeat the title's informational hook.
- Assembled with `pipeline/assemble_video.sh`: 1920x1080, 19MB, well under the 95MB staging
  limit. Spot-checked frames at 10s, 150s, and 320s — clean upscale from the 600x337 source
  stills, no artifacts, visuals matched their intended beats.
- Payload (`posts/11-thonis-heracleion-payload.json`): `type: "public"`,
  `selfDeclaredMadeForKids: "no"` (hard rule 2), AI-disclosure line present, 5 hashtags
  (`#ForgottenAndFound` within the first 100 characters), full source list, combination not
  identical to any of posts 01-10's sets. Validated clean via `python3 -m automation.publish
  check` (no RULE VIOLATIONS).
- **Staged**: video committed as `staged/post-forgotten-and-found-11/video.mp4` in the private
  media repo (commit `589e734`). Script + payload committed to `youtube-automation-` main
  (commit `8a7dbca`).
- **Dispatched cleanly, no queue collision**: re-checked the queue immediately before dispatch
  — `gh run list` showed nothing waiting (last run, Sleepy Meadow 12, completed success
  2026-12-08). `gh workflow run publish.yml --ref main -f
  post=channels/forgotten-and-found/posts/11-thonis-heracleion-payload.json -f
  tag=post-forgotten-and-found-11` → run
  https://github.com/katherineparks141-eng/youtube-automation-/actions/runs/48609441454.
  `prepare` job passed (validation clean); `publish` job is `waiting` on Katie's GitHub
  `publish-approval` environment review. **WAS AWAITING APPROVAL (resolved, see the 2026-12-30 status note)** — nothing
  will go live until she reviews and approves it.
- Dashboard to-do `r20261210-youtube-production-01` created on
  https://claude.ai/artifact/KPm8DRRk9RrVT9JH3YtcQL pointing at the run URL above.

## 2026-12-08 (scheduled run) — STEP 1 check: "The Great Molasses Flood" confirmed PUBLISHED
- `gh run list --workflow publish.yml --limit 10` / `gh api .../actions/runs/47883918744`: run
  completed success. `channels/forgotten-and-found/posts/10-great-molasses-flood-payload.result.json`
  confirms it went live, public: videoId `Ebsz35V6O9M`, https://youtu.be/Ebsz35V6O9M, published
  2026-12-08T12:27:34Z. Sleepy Meadow story 11 also confirmed published in the same window (run
  `47439623688`) — logged on that channel's own file. No open "Publish blocked" issues
  (`gh api .../issues?state=open` → 0). Today is Tuesday — Sleepy Meadow's turn; no new F&F
  production this run.

## 2026-12-07 (scheduled run, continued) — "The Great Molasses Flood: The Day Boston Drowned in Sugar" PRODUCED, staged, dispatched for approval
- Logline: In 1919 a leaking, never-pressure-tested storage tank in Boston's North End burst,
  sending a 25-foot wave of molasses through the street at an estimated 35 mph and killing 21
  people — then the record-setting lawsuit that followed helped push US engineering toward
  requiring a licensed signature on structural plans.
- Pillar: Strange But True (SB) — the most underweighted pillar out of the 35/25/25/15 target
  (UU 3, FH 3, LP 2, SB 1 of 9 before this one); picked a new SB topic rather than repeating
  the Dancing Plague (03). Verified via WebSearch against Smithsonian Magazine, History.com,
  National Geographic, Boston.com/Boston Globe centennial retrospectives, Stephen Puleo's
  *Dark Tide* (2003), Massachusetts Historical Society background on the Ogden auditor's
  report, and ASCE retrospectives on the case's role in engineering licensure. No copyrighted
  characters — documented history. Script: `scripts/10-great-molasses-flood.md`.
- Narration via Piper (`en_US-lessac-medium`; installed `piper-tts` under system `python3`,
  which is 3.13 this session; voice model copied from the media repo's `voices/`). Runtime:
  5:16 (315.7s) — shorter than the 8-9 min script target, consistent with the normal Piper
  pace seen on every prior F&F video.
- Visuals: 6 scene illustrations + 1 thumbnail. Canva `generate-image` hit `quota_cooldown` on
  the very first retry and stayed down through several more attempts, so after the first image
  (cold open) produced via Canva, the remaining 6 were produced via Runway's free-tier
  secondary source (`seedream-5-pro`, 2K) per CLAUDE.md, all 6 dispatched in parallel since
  F&F has no recurring-character consistency requirement to protect (unlike Sleepy Meadow).
  Runway credits: 153 -> 108 for the 6 images (~530 leftover credits mentioned in CLAUDE.md
  have been spent down well below that by now; still comfortably enough for more videos).
  Full-resolution workaround for the one Canva image only: inserted its media id into the
  reusable 1920x1080 "Blank Documentary Carrier" design (`DAHcCUwCMOk`, 14 pre-existing pages),
  added one new page via `insert_fill`, captured the page's 600x337 thumbnail directly from
  the edit response (`export-download.canva.com` still blocked by egress policy, confirmed
  again this run attempting a raw upload to `www.canva.com` for the Runway images — that path
  doesn't work either, so the 6 Runway images were used directly at their native 1920x1080,
  no Canva round-trip needed). Verified each image's content against its intended beat.
  Thumbnail: a dramatic but non-gory hero shot of the molasses wave bearing down on an old
  Boston street — F&F thumbnails aren't held to Sleepy Meadow's calm-only rule.
- Assembled with `pipeline/assemble_video.sh`: 1920x1080, 33MB, well under the 95MB staging
  limit. Spot-checked frames at 10s, 200s, and 300s — clean upscale from the one 600x337
  source, full native resolution on the other six, no artifacts, visuals matched their
  intended beats.
- Payload (`posts/10-great-molasses-flood-payload.json`): `type: "public"`,
  `selfDeclaredMadeForKids: "no"` (hard rule 2), AI-disclosure line present, 5 hashtags
  (`#ForgottenAndFound` within the first 100 characters), full source list, combination not
  identical to any of posts 01-09's sets. Validated clean via `python3 -m automation.publish
  check` (no RULE VIOLATIONS).
- **Staged**: video committed as `staged/post-forgotten-and-found-10/video.mp4` in the private
  media repo (commit `4c0e64d`). Payload + script committed to `youtube-automation-` main
  (commit `82fe690`).
- **Dispatched cleanly, no queue collision**: re-checked the queue immediately before
  dispatch — only Sleepy Meadow 11 (`47439623688`, dispatched 12/4, still `waiting` on
  Katie's GitHub review, ~67h now) was occupying the concurrency group, with nothing queued
  behind it. Dispatching this run (`gh workflow run publish.yml ... -f
  post=channels/forgotten-and-found/posts/10-great-molasses-flood-payload.json -f
  tag=post-forgotten-and-found-10`) produced run `47883918744`, which came back `pending` /
  correctly queued behind Sleepy Meadow 11 with no cancellation — confirmed via `gh run list`
  right after dispatch. **Katie approving Sleepy Meadow 11 is what unblocks this run.**
- New dashboard to-do: `r20261207-youtube-production-01` (see below).

## 2026-12-07 (scheduled run) — STEP 1 check: Woolpit (08) and Dunwich (09) both confirmed PUBLISHED; today is F&F's production day
- Woolpit (`46478661986`) and Dunwich (`47174176991`) both show `completed success` in
  `gh run list` and both have `.result.json` files: Woolpit live at
  https://youtu.be/h5ygOCdD9a4 (published 2026-12-04T22:16:56Z), Dunwich live at
  https://youtu.be/AxN1m2zYVHs (published 2026-12-04T22:19:06Z). The queue that blocked both
  for days is now clear.
- Sleepy Meadow story 10 also published in the same window (run `47437580930`,
  https://youtu.be/KAw1WqnIygQ) — logged in Sleepy Meadow's own file.
- One run still waiting: Sleepy Meadow story 11 ("The Bunny Who Couldn't Wait", run
  `47439623688`, dispatched 2026-12-04T22:36Z) is still `waiting` on Katie's GitHub review,
  ~3 days now. No open "Publish blocked" issues (`gh api .../issues?state=open` -> 0).
- Today is Monday — F&F's turn. Producing a new video this run; see below once staged.
- Not Forgotten & Found's production day (Friday is Sleepy Meadow's), so this is a status note
  only. Woolpit (`46478661986`, dispatched 11/30) is still `waiting` on Katie's GitHub review,
  now ~4 days. Dunwich (`47174176991`, dispatched 12/3) is still `pending`, correctly queued
  behind it. No open "Publish blocked" issues. Analytics unchanged since the 12/3 pull (no
  fresher `data/youtube-analytics.json` yet today).
- Sleepy Meadow story 11 ("The Bunny Who Couldn't Wait") was produced and staged this run, but
  its `publish.yml` dispatch was deliberately held — with both concurrency-group slots still
  occupied by Woolpit and Dunwich, dispatching it now would very likely repeat the 12/3 queue
  collision and cancel Dunwich's run again. Full detail logged in Sleepy Meadow's own log for
  today. **Katie approving Woolpit is what unblocks the whole queue** (Dunwich, Sleepy Meadow
  10's redispatch, and now Sleepy Meadow 11's first dispatch all wait on it).

## 2026-12-03 (scheduled run) — "Dunwich: The Medieval City England Lost to the Sea" PRODUCED, staged, dispatched for approval
- STEP 1: F&F's "The Green Children of Woolpit" publish run (46478661986, dispatched 11/30) is
  still `waiting` on Katie's GitHub review, now ~3 days. No open "Publish blocked" issues.
  Analytics refreshed from data/youtube-analytics.json (2026-12-03T13:03:39Z pull): 4,268 views
  (+4 since 11/30), subscribers flat at 1, videoCount 16 unchanged.
- STEP 2: today is Thursday — F&F's turn. Checked `scripts/`/`posts/` 01-08: Lost Places (05
  Port Royal) was under-weighted vs. the 35/25/25/15 pillar target, so picked a new Lost
  Places topic: Dunwich, the medieval Suffolk port that the North Sea swallowed between the
  13th and early 20th centuries. Verified via WebSearch against Wikipedia, Historic England
  and Suffolk Heritage Explorer monument records, Public Domain Review, History.co.uk,
  Smithsonian Magazine, British History Online, the Fordham Sourcebook (King John's charter),
  and the University of Southampton's 2008-2013 sonar/diver survey (Professor David Sear). No
  copyrighted characters — documented medieval history. Script:
  `scripts/09-dunwich-lost-city.md`.
- Narration via Piper (`en_US-lessac-medium`; installed `piper-tts` under `python3.13` since
  default `python3` is 3.11, same split as every prior run; voice model copied from the media
  repo's `voices/`). Ran the module directly via `python3.13 -m piper`. Runtime: 5:24 (324.6s).
- Visuals: 6 scene illustrations + 1 thumbnail via Canva `generate-image`, generated strictly
  sequentially (one call, poll to completion, verify content, next call). Canva's
  image-generation credits hit `quota_cooldown` before essentially every single call this
  run — longer and more persistent than most prior runs, closer to the 11/30 and 12/1
  pattern — but recovered each time after roughly 2-3 minutes; all 7 images produced via
  Canva, no Runway fallback needed. Verified each image's actual content against its intended
  beat before building the carrier design. Reused the existing disposable 1920x1080 "Blank
  Documentary Carrier" design (`DAHcCUwCMOk`, 7 pre-existing pages from the Dyatlov Pass run),
  used `add_page` to append 7 fresh pages, confirmed each new page's real locator id with a
  no-op `update_title` touch before inserting that page's image (no wrong-page mistakes this
  run), verified all 7 by content via `read-design` thumbnails, then committed the
  transaction. Page-preview thumbnails (600x337) captured directly from those `read-design`
  calls, per the standing workaround (`export-design`'s `export-download.canva.com` URL
  remains blocked by egress policy).
- Assembled with `pipeline/assemble_video.sh`: 1920x1080, 19MB, well under the 95MB staging
  limit. Spot-checked frames at 10s, 160s, and 300s — clean upscale, no artifacts, visuals
  matched their intended beats.
- Payload (`posts/09-dunwich-lost-city-payload.json`): `type: "public"`,
  `selfDeclaredMadeForKids: "no"` (hard rule 2), AI-disclosure line present, 5 hashtags
  (`#ForgottenAndFound` within the first 100 characters), full source list, combination not
  identical to any of posts 01-08's sets. Validated clean via `python3 -m automation.publish
  check` (no RULE VIOLATIONS).
- **Staged**: video committed as `staged/post-forgotten-and-found-09/video.mp4` in the private
  media repo (commit `102950e`). Payload + script committed to `youtube-automation-` main
  (commit `40b26e4`).
- **Dispatched, with a queue collision along the way**: first dispatch
  (`gh workflow run publish.yml ... -f post=.../09-dunwich-lost-city-payload.json -f
  tag=post-forgotten-and-found-09`) produced run `47173939370`, correctly queued behind the
  still-waiting Woolpit run (46478661986). Separately, that same first dispatch had an
  unintended side effect: it silently cancelled Sleepy Meadow 10's run (`46713617675`,
  queued since 12/1) — the shared `concurrency: publish` group (no `cancel-in-progress`) only
  keeps the currently-active run plus the single most-recently-queued run, not three deep.
  Redispatching Sleepy Meadow 10 to restore it then cancelled this F&F run in turn by the
  same mechanism. Redispatching F&F 09 a second time (run `47174176991`) is the one that's
  now correctly queued behind Woolpit; **Sleepy Meadow 10's publish run is cancelled and
  needs a fresh `gh workflow run publish.yml` dispatch once Woolpit and F&F 09 both clear the
  queue** — logged on today's dashboard to-do and in Sleepy Meadow's own log below. Nothing
  about either video's staged content changed; this was a queueing side effect, not a
  content or approval issue. `prepare` job for F&F 09's run hasn't started yet (queued behind
  Woolpit, 0 jobs so far) — local validation already came back clean.
  **WAS AWAITING APPROVAL (resolved, see the 2026-12-30 status note)** — nothing will go live until she reviews and
  approves Woolpit, then this one.
- Dashboard to-do `r20261203-youtube-production-01` created on
  https://claude.ai/artifact/KPm8DRRk9RrVT9JH3YtcQL pointing at the run URL above.

## 2026-12-01 (scheduled run) — STEP 1 check: "The Green Children of Woolpit" still awaiting approval
- `gh run list --workflow publish.yml --limit 10`: run `46478661986` (Green Children of
  Woolpit, post-forgotten-and-found-08, dispatched 11/30) is still `waiting` on Katie's
  GitHub `publish-approval` review, ~24h now. No open "Publish blocked" issues
  (`gh api repos/.../issues?state=open` → 0). Today is Tuesday — Sleepy Meadow's turn, not
  F&F's; no new Forgotten & Found production this run.

## 2026-11-30 (scheduled run, continued) — "The Green Children of Woolpit" PRODUCED, staged, dispatched for approval
- STEP 2: today is Monday — F&F's turn. Checked `scripts/`/`posts/`: 01 Bell Witch (haunting), 02
  Roanoke (vanished colony), 03 Dancing Plague (mass hysteria), 04 Pied Piper (Folklore with a
  History), 05 Port Royal (Lost Places), 06 Mary Celeste (unsolved maritime mystery), 07 Dyatlov
  Pass (unsolved wilderness mystery) — Folklore with a History and Lost Places are the
  lighter-weighted pillars so far (1 video each vs. 4 for Unsolved & Unexplained). Picked a
  Folklore with a History topic: the Green Children of Woolpit, a 12th-century English chronicle
  mystery. Verified facts via WebSearch against Wikipedia (citing William of Newburgh's *Historia
  rerum Anglicarum*, c. 1189, and Ralph of Coggeshall's *Chronicon Anglicanum*, c. 1220), Historic
  UK, Mental Floss, All That's Interesting, and Snopes before writing. No copyrighted characters —
  public-domain medieval chronicle material. Script: `scripts/08-green-children-of-woolpit.md`.
- Narration via Piper (`en_US-lessac-medium`; installed `piper-tts` under `python3.13` since
  default `python3` is 3.11 — same split as every prior run; voice model copied from the media
  repo's `voices/`). Ran the module directly via `python3.13 -m piper`. Runtime: 6:01.2 (361.2s).
- Visuals: 6 scene illustrations via Canva `generate-image`, generated strictly sequentially (one
  call, poll to completion, verify content, next call) per the standing caution about job/content
  mismatches — no mismatches this run. Canva's image-generation credits then hit `quota_cooldown`
  for the thumbnail and stayed down across roughly a dozen retries over several minutes (a longer,
  more persistent cooldown than prior runs' "a few calls later" recoveries) — generated the
  thumbnail via Runway's free-tier `nano-banana-pro` instead (secondary source per CLAUDE.md),
  1K resolution. Both Canva's raw-asset export (`export-download.canva.com`) and Runway's hosted
  image URL (`*.cloudfront.net`) are blocked by this session's egress policy as documented; the
  Runway thumbnail was imported into Canva via `upload-asset-from-url` (Canva's backend fetches it
  server-side, unaffected by the block) before extraction. Since `create-design` was *also* caught
  in the same credit cooldown (it shares the pool with `generate-image`), reused a leftover
  disposable 1920x1080 carrier design from a prior Sleepy Meadow run (`DAHcIbo4rlY`) instead of
  creating a new one — opened a transaction, used `add_page` (which doesn't draw on the same
  credit pool) to append 7 fresh pages after its existing 7, and confirmed each new page's real
  locator id from the `add_page` response before inserting that page's image, after a first
  attempt inserted an image onto the wrong (pre-existing) page id and had to be caught and
  cancelled before committing — the transaction was cancelled with no changes landing, and redone
  correctly without touching the prior run's pages. All 7 new pages (6 scenes + thumbnail)
  verified by content, then the transaction was committed. Page-preview thumbnails (600x338)
  captured from each insert_fill response, 3x the raw-asset preview size, per the standing
  workaround.
- Assembled with `pipeline/assemble_video.sh`: 1920x1080, 22MB, well under the 95MB staging limit.
  Spot-checked frames at 15s, 180s, and 340s — clean upscale, no artifacts, visuals matched their
  intended beats.
- Payload (`posts/08-green-children-payload.json`): `type: "public"`, `selfDeclaredMadeForKids:
  "no"` (hard rule 2), AI-disclosure line present, 5 hashtags (`#ForgottenAndFound` within the
  first 100 characters), full source list, combination not identical to any of posts 01-07's sets.
  Validated clean via `python3 -m automation.publish check` (no RULE VIOLATIONS).
- **Staged**: video committed as `staged/post-forgotten-and-found-08/video.mp4` in the private
  media repo (commit `04aa2ff`). Payload + script committed to `youtube-automation-` main
  (commit `7f8429f`).
- **Dispatched**: `gh workflow run publish.yml --repo katherineparks141-eng/youtube-automation- --ref main -f post=channels/forgotten-and-found/posts/08-green-children-payload.json -f tag=post-forgotten-and-found-08` →
  run https://github.com/katherineparks141-eng/youtube-automation-/actions/runs/46478661986.
  `prepare` job passed (validation clean); `publish` job is now `waiting` on Katie's GitHub
  `publish-approval` environment review. **WAS AWAITING APPROVAL (resolved, see the 2026-12-30 status note)** — nothing will
  go live until she reviews and approves it.
- Dashboard to-do `r20261130-youtube-production-01` created on
  https://claude.ai/artifact/KPm8DRRk9RrVT9JH3YtcQL pointing at the run URL above.

## 2026-11-30 (scheduled run) — STEP 1 check: "The Dyatlov Pass Incident" confirmed PUBLISHED
- `gh run list --workflow publish.yml --limit 10`: run `45871546158` (Dyatlov Pass,
  post-forgotten-and-found-07) completed successfully 2026-11-27.
  `channels/forgotten-and-found/posts/07-dyatlov-pass-payload.result.json` confirms it went
  live, public: videoId `b_X1qEp0_fI`, https://youtu.be/b_X1qEp0_fI, published
  2026-11-27T18:24:47Z. No open GitHub issues (`gh issue list --state open` → 0). Today is
  Monday — F&F's turn; producing the next video.

## 2026-11-26 (scheduled run, continued) — "The Dyatlov Pass Incident" PRODUCED, staged, dispatched for approval
- STEP 2: today is Thursday — F&F's turn. Checked `scripts/`/`posts/`: 01 Bell Witch (haunting),
  02 Roanoke (vanished colony), 03 Dancing Plague (mass hysteria), 04 Pied Piper (folklore),
  05 Port Royal (natural disaster), 06 Mary Celeste (unsolved maritime mystery) — no prior video
  has covered an unsolved mountain/wilderness-expedition mystery. Picked the Dyatlov Pass
  incident (Unsolved & Unexplained pillar). Verified facts via WebSearch against Smithsonian
  Magazine, History.com, Mental Floss, All That's Interesting, and HowStuffWorks (covering the
  2019–2021 Russian prosecutorial re-investigation and the independent snow-slab modeling
  study) before writing. One search result (a Wikiwand page) contained an embedded prompt-
  injection attempt directed at an AI assistant — ignored, not acted on, flagging here per
  standing practice. Script: `scripts/07-dyatlov-pass.md`. Handled the injury details (missing
  tongue/soft tissue, chest/skull trauma) factually and briefly, attributing the most graphic
  detail to documented decomposition/animal activity per the sources, rather than dwelling on
  it — consistent with the channel's measured, non-sensational tone on a general-audience
  (not-made-for-kids) history video.
- Narration via Piper (`en_US-lessac-medium`; installed `piper-tts` under `python3.13` since
  default `python3` is 3.11 — same split as every prior run; voice model copied from the media
  repo's `voices/`). Ran the module directly via `python3.13 -m piper`. Runtime: 5:32.7 (332.7s)
  — in line with the normal script-length variance seen on prior F&F videos (Mary Celeste ran
  5:12 against the same 8-9 min target).
- Visuals: 6 scene illustrations + 1 thumbnail via Canva `generate-image`. Hit the documented
  parallel-job quirk again (two jobs issued together returned the identical jobId, silently
  dropping the second) — caught immediately by checking the returned content against each
  image's intended scene, and switched to generating every remaining image strictly
  sequentially (one call, poll to completion, verify, next call) for the rest of this run; no
  further drops. Full-resolution export workaround unchanged from prior runs: disposable
  1920x1080 Canva design (`DAHcCUwCMOk`), each image inserted full-bleed on its own page via
  `insert_fill`, 600x338 page-preview thumbnails captured directly from the edit responses (not
  via `export-design`'s `export-download.canva.com` URL, confirmed still blocked by egress
  policy with a direct test this run). Thumbnail: a tasteful, non-gory dramatic shot (slashed
  tent at night under a starry sky) — F&F thumbnails aren't held to Sleepy Meadow's
  calm-only rule, but nothing graphic was used.
- Assembled with `pipeline/assemble_video.sh`: 1920x1080, 15.9MB, well under the 95MB staging
  limit. Spot-checked frames at 15s, 150s, and 300s — clean upscale, no artifacts, visuals
  matched their intended beats.
- Payload (`posts/07-dyatlov-pass-payload.json`): `type: "public"`, `selfDeclaredMadeForKids:
  "no"` (hard rule 2), AI-disclosure line present, 5 hashtags (`#ForgottenAndFound` within the
  first 74 characters), full source list, combination not identical to any of posts 01-06's
  sets. Validated clean via `python3 -m automation.publish check` (no RULE VIOLATIONS).
- **Staged**: video committed as `staged/post-forgotten-and-found-07/video.mp4` in the private
  media repo (commit `7c10e6e`). Payload + script committed to `youtube-automation-` main
  (commit `b2ae03b`).
- **Dispatched**: `gh workflow run publish.yml --ref main -f post=channels/forgotten-and-found/posts/07-dyatlov-pass-payload.json -f tag=post-forgotten-and-found-07` →
  run https://github.com/katherineparks141-eng/youtube-automation-/actions/runs/45871546158.
  `prepare` job passed (validation clean); `publish` job is now `waiting` on Katie's GitHub
  `publish-approval` environment review. **WAS AWAITING APPROVAL (resolved, see the 2026-12-30 status note)** — nothing will
  go live until she reviews and approves it.
- Dashboard to-do `r20261126-youtube-production-01` created on
  https://claude.ai/artifact/KPm8DRRk9RrVT9JH3YtcQL pointing at the run URL above.

## 2026-11-26 (scheduled run) — STEP 1 check: nothing waiting, producing next video
- `gh run list --workflow publish.yml --limit 10`: no F&F runs in flight since Mary
  Celeste (confirmed published 2026-11-20, see note below) — latest two runs are both
  Sleepy Meadow stories 07/08, both `completed success` and confirmed live (see that
  channel's pending-approval.md). No open "Publish blocked" issues (`gh api
  repos/.../issues?state=open` → 0). Today is Thursday — F&F's turn; producing the next
  video.

## 2026-11-23 (scheduled run) — STEP 1 check: Mary Celeste confirmed PUBLISHED
- `gh run list --workflow publish.yml --limit 10`: run `44581764533` completed successfully 2026-11-19
  and `result.json` (committed 2026-11-20) confirms "The Mary Celeste: The Ship Found Empty at Sea" is
  live public — videoId `pK2saSricOg`, https://youtu.be/pK2saSricOg, published 2026-11-20T17:56:04Z.
  No open "Publish blocked" issues (`gh api repos/.../issues?state=open` → 0). Today is Monday — F&F's
  turn; producing the next video.

## 2026-11-20 (scheduled run) — STEP 1 check: Mary Celeste run now actively awaiting Katie's review
- `gh run list --workflow publish.yml --limit 10` / `gh api .../actions/runs/44581764533/jobs`: the
  Sleepy Meadow run (`44142087104`) that was blocking this one on the shared `concurrency: publish`
  group completed successfully 2026-11-19. This run's `prepare` job then ran (success) and its
  `publish` job entered `waiting` on the GitHub `publish-approval` environment review at 18:49:57Z —
  no longer just queued, genuinely awaiting Katie's approval now, ~23h. No open "Publish blocked"
  issues; issue #14 (Peter Rabbit resemblance) remains closed.

## 2026-11-19 (scheduled run, continued) — "The Mary Celeste: The Ship Found Empty at Sea" PRODUCED, staged, dispatched for approval
- STEP 2: picked Unsolved & Unexplained (UU) — the channel's largest-weighted pillar (35%) and, after
  Port Royal, the pillar due for its next video. Checked `scripts/`/`posts/`: 01 Bell Witch (haunting),
  02 Roanoke (vanished colony), 03 Dancing Plague (mass hysteria), 04 Pied Piper (folklore), 05 Port
  Royal (natural disaster) — no prior video has covered an unsolved maritime mystery. Verified facts via
  WebSearch against Smithsonian Magazine, History.com, Encyclopaedia Britannica, and Royal Museums
  Greenwich before writing: the Mary Celeste's 1872 Atlantic crossing, her crew of ten, the Dei Gratia's
  boarding party findings (disassembled pump, missing lifeboat and papers, undisturbed belongings), the
  Gibraltar salvage inquiry that ruled out violence without naming a cause, and the later Arthur Conan
  Doyle short story that many retellings mistake for fact (flagged explicitly in the script as fiction,
  not history). Script: `scripts/06-mary-celeste.md`.
- Narration via Piper (`en_US-lessac-medium`; `pip install piper-tts` landed on `/usr/local/bin/python3.13`
  again, not default `python3` 3.11 — same split as every prior run; voice model copied from the media
  repo's `voices/`). Ran the module directly via `python3.13 -m piper` since the wrapper script hardcodes
  `python3`. Runtime: 5:12 (312.3s) — shorter than the 8-9 min target, in line with the normal
  script-length variance seen on every prior F&F video.
- Visuals: 6 scene illustrations + 1 thumbnail via Canva `generate-image`, all 7 succeeded without
  hitting `quota_cooldown` this run (no Runway fallback needed). Same full-resolution export limitation
  as every prior run (`export-download.canva.com` confirmed still blocked via direct `curl` test, 403)
  — worked around it the same documented way: built a disposable 6912x3456 Canva design (`DAHbYWI5FqY`),
  inserted each image full-bleed on its own page, captured the ~600x300 page-preview thumbnails straight
  from each `insert_fill` edit response (no extra move+read needed this run — the thumbnail came back
  populated on the first edit call for every page). ffmpeg upscales these to 1920x1080 in assembly.
  Minor cosmetic note: the New York harbor scene's background skyline reads slightly too modern for 1872
  (an artifact of the image model) — visual only, doesn't affect any claim in the narration or
  description; not worth a regeneration cycle today. Thumbnail is a dramatic adrift-ghost-ship shot
  (emotional hook); title states the documented mystery (informational hook) — no repeat between them.
- Assembled with `pipeline/assemble_video.sh`: 1920x1080, 17.5 MB, well under the 95 MB staging limit.
  Spot-checked frames at 15s and 300s — clean upscale, no artifacts, narration/visual beats in sync.
- Payload (`posts/06-mary-celeste-payload.json`): `type: "public"`, `selfDeclaredMadeForKids: "no"`
  (hard rule 2 — general-audience history content), AI-disclosure line present, full source citations,
  5 hashtags in the description (one within the first ~140 characters), none identical to stories 1-5's
  sets. Validated clean via `python3 -m automation.publish check`. Approval hash:
  `75ae79734282269e14c2df805bc44cde4d4ca10337e2a4602ecb89ef945d2e65`.
- **Staged**: video committed as `staged/post-forgotten-and-found-06/video.mp4` in the private media repo
  (commit `8bc0e6c`). Payload + script committed to `youtube-automation-` main (commit `5c6c0a8`).
- **Dispatched**: `gh workflow run publish.yml -f post=channels/forgotten-and-found/posts/06-mary-celeste-payload.json -f tag=post-forgotten-and-found-06` →
  run https://github.com/katherineparks141-eng/youtube-automation-/actions/runs/44581764533.
  This run is queued (`pending`, no jobs started after ~1 minute) behind run `44142087104` (Sleepy
  Meadow story 06) because `publish.yml` declares one shared `concurrency: publish` group and that run
  is still `waiting` on Katie's review, now ~2 days — same expected queueing behavior documented on
  every prior run with two runs in flight, not a new fault. It will start its own `prepare` job once
  that run is approved, rejected, or cancelled.
  **WAS AWAITING APPROVAL (resolved, see the 2026-12-30 status note)** (both this run and the still-pending `44142087104`, in order)
  — nothing will go live until she reviews and approves them.
- Dashboard to-do `r20261119-youtube-production-01` created on
  https://claude.ai/artifact/KPm8DRRk9RrVT9JH3YtcQL pointing at the run URL above.
- **Known gap carried over**: `automation/youtube.py` still has no `thumbnails.set` call, so this
  video's dedicated thumbnail won't upload automatically — Katie will need to set it by hand in
  YouTube Studio after this publishes, same as every video published under the new flow so far.

## 2026-11-19 (scheduled run) — STEP 1 check: "Port Royal: The Pirate City the Sea Swallowed in Two Minutes" PUBLISHED
- `gh run list --workflow publish.yml --limit 10`: run `43922804382` (Port Royal, post-forgotten-and-found-05) completed successfully 2026-11-17T23:09:34Z.
  `channels/forgotten-and-found/posts/05-port-royal-payload.result.json` confirms it went live, public: videoId `X_ZmbV1VVg0` (https://youtu.be/X_ZmbV1VVg0). No open "Publish blocked" issues.
  Issue #14 (Peter Rabbit resemblance, Sleepy Meadow) was closed by Katie 2026-11-18 — resolved. One run (`44142087104`, Sleepy Meadow story 06) is still `waiting` on Katie's GitHub approval, now ~2 days — logged on the Sleepy Meadow side.
- Dashboard refreshed (`data/youtube-analytics.json`, 2026-11-18 pull: 1 subscriber, 4,251 views, 10 videos — unchanged subscriber count, +3 views since 11/17's 4,248).
- STEP 2: today is Thursday — Forgotten & Found's turn. Producing next video below.

## 2026-11-16 (scheduled run) — "Port Royal: The Pirate City the Sea Swallowed in Two Minutes" PRODUCED, staged, dispatched for approval
- STEP 1 (read-only): `gh run list --workflow publish.yml --limit 10` shows all 6 runs completed.
  Run `43477718427` (Sleepy Meadow story 05, dispatched 2026-11-13 and still awaiting approval
  as of that run's log) has now completed successfully — see the Sleepy Meadow pending-approval
  log for the confirmed live result. No `publish.yml` run is currently waiting on Katie. Issue
  #14 (possible Peter Rabbit/Beatrix Potter resemblance in Sleepy Meadow stories 01-03, still
  live) remains **open**, 6 days now with no comment from Katie — flagging again; this doesn't
  block Forgotten & Found production but is a standing compliance item.
- STEP 2: today is Monday — Forgotten & Found's turn. Checked `scripts/`/`posts/`: 01 Bell Witch
  (Folklore with a History), 02 Roanoke (Unsolved & Unexplained), 03 Dancing Plague (Strange But
  True), 04 Pied Piper (Folklore with a History) — **Lost Places is the only pillar with zero
  videos so far**, so picked a Lost Places topic: Port Royal, Jamaica, the pirate-era city a
  third of which sank into Kingston Harbour in the 1692 earthquake. Verified against Wikipedia,
  Texas A&M's Nautical Archaeology Program (Dr. Donny Hamilton's published excavation findings),
  UNESCO's 2024 Jamaica Tentative List entry, and Jamaica National Heritage Trust before writing
  — no copyrighted characters, real documented history, named the transatlantic slave trade
  plainly rather than skipping past it.
- Script: `scripts/05-port-royal-jamaica.md`. Narration via Piper (`en_US-lessac-medium`,
  `python3.13 -m piper` — same 3.13/3.11 split as prior runs, voices copied from the media
  repo's `voices/`). Runtime: 6:03 (363.4s) — shorter than the 9-10 min target, consistent with
  the normal script-length variance seen on prior videos (e.g. Pied Piper ran 6:29 vs 8-9 min).
- Visuals: 6 scene illustrations + 1 thumbnail via Canva `generate-image`, all 7 succeeded
  without hitting `quota_cooldown` this run. Same egress-blocked raw-asset export
  (`export-download.canva.com`/`media.canva.com`, confirmed via a direct `curl` test returning
  `CONNECT tunnel failed, response 403`) as every prior run — worked around it the same
  documented way: built a disposable 1920x1080 Canva design (`DAHbGQhhvBU`), inserted each image
  full-bleed on its own page, captured the ~600x338 page-preview thumbnails via `read-design`/
  `edit-design` (not subject to the egress block), then committed the transaction. ffmpeg
  upscales these to 1920x1080 in assembly. Thumbnail is a split above/below-waterline composition
  (emotional hook); title carries the informational hook — no repeat between them.
- Assembled with `pipeline/assemble_video.sh`: 1920x1080, 22 MB, well under the 95 MB staging
  limit. Spot-checked frames at 30s and 200s — clean sync, no text artifacts, no watermarks.
- Payload (`posts/05-port-royal-payload.json`): `type: "public"`, `selfDeclaredMadeForKids: "no"`
  (hard rule 2 — general-audience history content), AI-disclosure line present, full source
  citations, 5 hashtags in the description (one at character ~70, within the first 100), none
  identical to stories 1-4's sets. Validated clean via `python3 -m automation.publish check`.
  Approval hash: `82dda76d604ee657d137374e2767840022b9a11553adf79ffbe0f4072596da05`.
- **Staged**: video committed as `staged/post-forgotten-and-found-05/video.mp4` in the private
  media repo (commit `9f1dd19`). Payload + script committed to `youtube-automation-` main.
- **Dispatched**: `gh workflow run publish.yml -f post=channels/forgotten-and-found/posts/05-port-royal-payload.json -f tag=post-forgotten-and-found-05`.
  **WAS AWAITING APPROVAL (resolved, see the 2026-12-30 status note)** — nothing will go live until she reviews and approves
  the `publish-approval` environment review on that run.
- **Known gap carried over**: `automation/youtube.py` still has no `thumbnails.set` call, so this
  video's dedicated thumbnail won't upload automatically — Katie will need to set it by hand in
  YouTube Studio after this publishes, same as every video published under the new flow so far.

## 2026-11-13 (scheduled run) — STEP 1 check: "The Pied Piper of Hamelin" PUBLISHED
- `gh run list --workflow publish.yml --limit 10`: run `43273789908` (Pied Piper, post-forgotten-and-found-04)
  completed successfully on 2026-11-12. `channels/forgotten-and-found/posts/04-pied-piper-payload.result.json`
  confirms it went live: videoId `4CXYaztUFBA`, https://youtu.be/4CXYaztUFBA, publishedAt
  2026-11-12T18:20:36Z, public. Katie's `publish-approval` GitHub review was the actual gate —
  confirmed genuinely approved and published, nothing more to do for this one.
- Issue #14 (possible Peter Rabbit/Beatrix Potter resemblance in Sleepy Meadow videos 01-03) is
  **still open**, 0 comments — unrelated to this channel directly but noting it per the
  cross-channel flag in the prior entry below.
- No open "Publish blocked" issues for Forgotten & Found.

## 2026-11-12 (scheduled run) — "The Pied Piper of Hamelin" PRODUCED, staged, dispatched for approval
- STEP 1 (read-only): run `42869962397` (Sleepy Meadow story 04b, new Pip design) is **still
  waiting** on Katie's `publish-approval` GitHub review — now ~2 days since dispatch
  (2026-11-10 17:56 UTC). No other `publish.yml` runs waiting; no `*.result.json` files exist
  yet for either channel, so nothing has actually gone live under the new GitHub Actions flow.
  Issue #14 (possible Peter Rabbit/Beatrix Potter resemblance in the live Sleepy Meadow videos
  01-03) is **still open**, 0 comments, 0 action taken — flagging again for Katie.
- STEP 1.5: refreshed the Katie HQ dashboard (`dashboard/youtube-analytics` doc) from
  `data/youtube-analytics.json` (last refreshed 2026-11-11T18:17:28Z upstream; numbers
  unchanged since 11/9: 1 subscriber, 4,247 lifetime views, 6 videos). Reported
  `subscribersNetChange: 0` (flat across all 3 tracked refreshes, not estimated). `perVideo`
  stays empty — no video has published under the new flow yet. Also refreshed the `youtube`
  project card's one-line `line` field on `dashboard/current`.
- STEP 2: today is Thursday — Forgotten & Found's turn. New topic, Folklore with a History
  pillar (the channel's 4th pillar, not yet covered by videos 01-03): "The Pied Piper of
  Hamelin: The Real History Behind the Legend." Verified via web search against Wikipedia and
  Museum Hameln's own site before writing the script, to keep hard rule 6 (cited sources)
  accurate. No copyrighted characters — the Pied Piper of Hamelin is public-domain medieval
  folklore, not a trademarked character.
- Script: `scripts/04-pied-piper-of-hamelin.md`. Narration via Piper (`en_US-lessac-medium`,
  voice copied from the private media repo's `voices/` — `pip install piper-tts` landed on
  Python 3.13 in this environment, not the default `python3` on 3.11, so narration was run via
  `/usr/local/bin/python3.13 -m piper`; worth noting for the next run in case the same split
  recurs). Runtime: 6:29 (389.2s) — shorter than the 8-9 min target, consistent with normal
  script-length variance seen on prior videos (e.g. "The Bunny Who Counted the Stars").
- Visuals: 6 scene illustrations + 1 thumbnail via Canva `generate-image` (one `quota_cooldown`
  on the first thumbnail attempt; retried successfully a few calls later, no video-order
  pipeline change needed). Hit the same full-resolution export limitation logged on the
  2026-11-10 Sleepy Meadow run (`export-download.canva.com` / `media.canva.com` both
  `connect_rejected` under this session's egress policy): worked around it the same documented
  way — built a disposable 1920x1080 Canva design (`DAHauTBZZp0`), inserted each image
  full-bleed on its own page, and captured the ~600x338 page-preview thumbnails the Canva MCP
  tool fetches itself (not subject to the egress block). ffmpeg upscales these to 1920x1080 in
  assembly, consistent with the established pipeline quality.
- Assembled with `pipeline/assemble_video.sh`: 1920x1080, ~21.7 MB, well under the 95 MB
  staging limit. Spot-checked two extracted frames for visual/audio sync — clean.
- Payload (`posts/04-pied-piper-payload.json`): `type: "public"`,
  `selfDeclaredMadeForKids: "no"` (hard rule 2 — general-audience history content), AI-
  disclosure line present, full source citations (Wikipedia, Museum Hameln, the Lüneburg
  manuscript, the Zimmern Chronicle, Jürgen Udolph's emigration research), 5 hashtags in the
  description (first one at character 94, within the first 100), none identical to prior F&F
  videos' sets. Validated clean via `python3 -m automation.publish check`. Approval hash:
  `f40a21fbc31ef3253ab423cbe59504e50003cf9dcc6c56bc6f13f825f6b2a453`.
- **Staged**: video committed as `staged/post-forgotten-and-found-04/video.mp4` in the private
  media repo (commit `1b5c527`). Payload + script committed to `youtube-automation-` main.
- **Dispatched**: `gh workflow run publish.yml -f post=channels/forgotten-and-found/posts/04-pied-piper-payload.json -f tag=post-forgotten-and-found-04` →
  run https://github.com/katherineparks141-eng/youtube-automation-/actions/runs/43273789908.
  Unlike run `42869962397` (which reached the `prepare` job and the `publish-approval` wait
  within seconds on 2026-11-10), this run sat at `pending` with zero jobs for several minutes.
  Checked `publish.yml`: it declares `concurrency: publish` (one shared group, no per-run
  key), and run `42869962397` is still `waiting` on Katie's environment review — so GitHub is
  correctly queuing this run behind it, not failing or stuck. It will start its own `prepare`
  job as soon as run `42869962397` is approved or rejected (or cancelled). This is expected
  behavior given two outstanding approvals queue on the same workflow, not a new fault — ruled
  out the Actions-budget guess I first wrote here. Created the GitHub-approval to-do on the
  Katie HQ dashboard for this video regardless, since the dispatch itself succeeded and will
  run once its turn comes.
  **WAS AWAITING APPROVAL (resolved, see the 2026-12-30 status note)** (both this run and the still-pending `42869962397`)
  — nothing will go live until she reviews and approves them, in order.
- **Known gap carried over from the 11/10 run**: `automation/youtube.py` still has no
  `thumbnails.set` call, so this video's dedicated thumbnail (saved this session; not part of
  the committed payload) won't upload automatically — Katie will need to set it by hand in
  YouTube Studio after this publishes, same as story 04b.

## 2026-11-10 (12:30 ET scheduled run) — STEP 1 only: nothing waiting, no production today (not F&F's day)
- STEP 1 (read-only): no `publish.yml` runs waiting for Katie's approval (only the 3
  `test/private-upload` test dispatches from 2026-11-09 exist). No open GitHub issues
  concerning this channel (issue #14 is Sleepy Meadow/Pip only). No `*.result.json` files.
- Per cadence (Forgotten & Found: Mon/Thu), today is Tuesday — Sleepy Meadow's turn. No new
  F&F production this run; see `sleepy-meadow-stories/posts/pending-approval.md` for today's
  production (story 04, new Pip design, awaiting Katie's approval on GitHub).

## 2026-11-10 (~00:42 UTC) — STEP 1 only: nothing waiting, no production today (not F&F's day)
- STEP 1 (read-only): no `publish.yml` runs waiting for Katie's approval under the new
  flow — the only runs are the 3 `test/private-upload` test dispatches from 2026-11-09.
  No open GitHub issues. No `*.result.json` files yet for either channel.
- Per cadence (Forgotten & Found: Mon/Thu, Sleepy Meadow: Tue/Fri), today is Tuesday —
  Sleepy Meadow Stories' turn, not Forgotten & Found's. No new F&F production this run.

## 2026-11-09 (12:38 PM ET) — First live scheduled run under the new flow: still blocked on media-repo access
- STEP 1 (read-only): no runs waiting for Katie under the new flow. The only `publish.yml`
  runs today are the 3 private end-to-end tests on `test/private-upload`
  (2 succeeded, 1 failed) from this morning's build session, already covered in
  `SESSION_HANDOFF.md`. No open GitHub issues. No `*.result.json` files exist yet for
  either channel.
- STEP 1.5 (read-only): `data/youtube-analytics.json` and the Katie HQ dashboard
  (`youtube-analytics` doc) were already refreshed at 16:06-16:17 UTC this morning and
  had not changed by this run — nothing new to pull (4,247 lifetime channel views, 1
  subscriber, 6 videos, $0 spend/revenue, not monetized).
- STEP 2/3: blocked before any production started. Independently re-confirmed this
  morning's finding, now narrowed down: `gh` itself works fine for the main repo this
  session (`gh run list`, `gh issue list`/`gh api .../issues` all succeeded) — the specific
  problem is that `katherineparks141-eng/youtube-automation-media` is not in this
  session's GitHub repository scope. Both `gh api repos/.../youtube-automation-media`
  and the GitHub MCP tools return: "GitHub access to this repository is not enabled for
  this session. Use add_repo to request access" — but no `add_repo` or `list_repos` tool
  is exposed to this scheduled-task session to grant it (checked via ToolSearch with
  several phrasings; none found).
- Per CLAUDE.md's "don't route around a guardrail/tool failure" principle, did not
  attempt a workaround (no alternate upload route exists — no Mac device bridge is
  connected to this scheduled task either) and did not produce a new video this run,
  since anything produced couldn't be staged regardless of production succeeding — same
  call the 11:18 AM build session made for the same reason. Nothing produced or staged.
- **Needs Katie/engineering**: add `katherineparks141-eng/youtube-automation-media` to
  this scheduled task's GitHub repository access (currently only `youtube-automation-`
  is in scope, per this session's "Repository Scope" list), or give the routine's session
  some other way to create a GitHub Release on that repo. Until this is resolved, every
  scheduled run will hit this same wall at STEP 3, for both channels.

## 2026-11-05 — "The Dancing Plague of 1518: When a City Danced Itself to Death"
- Logline: In July 1518 a woman in Strasbourg began dancing and didn't stop; within
  a month nearly 400 people had joined her. Covers what the six surviving chronicle
  accounts actually document, the city council's two failed remedies, and the three
  competing modern theories (ergot poisoning, religious/supernatural, mass
  psychogenic illness) ranked from weakest to strongest evidence.
- Payload: `posts/03-dancing-plague-payload.json`
- Script: `scripts/03-dancing-plague-of-1518.md`
- Runtime: 7:51 (narration-length)
- Privacy: public (cadence target); `selfDeclaredMadeForKids: "no"` (hard rule 2 —
  general-audience history content)
- Sources cited in description per hard rule 6: Wikipedia; National Geographic;
  John Waller, *A Time to Dance, A Time to Die* (2008) and *The Lancet* (2009);
  Lynneth J. Miller [Renberg], *Dance Research* (2017).
- Pillar: Strange But True (first F&F video in this pillar — prior two were both
  Unsolved & Unexplained).
- **PUBLISHED 2026-11-05.** Katie approved on the HQ dashboard
  (to-do `r20261105-youtube-production-01`) and ran the `--yes` publish herself
  from her Mac terminal (this session's auto-mode safety gate again blocked it
  from running `--yes` itself — "Create Public Surface" — same as 11/3):
  `postId cmw3vnrqv0gkpod07x2z1xcq9` (integration `cmvy6plen09q6nk0750rg2fha`).
  Confirmed live public.

## 2026-11-03 — "The Lost Colony of Roanoke: Every Theory, Ranked"
- Logline: John White returns to Roanoke in 1590 to find all 117 colonists gone
  without a trace, save the single word "CROATOAN" carved into a post. Ranks
  all six leading disappearance theories from weakest to strongest evidence.
- Payload: `posts/02-roanoke-payload.json`
- Script: `scripts/02-roanoke-lost-colony.md`
- Runtime: 7:15 (narration-length)
- Privacy: public (cadence target); `selfDeclaredMadeForKids: "no"` (hard rule 2
  — general-audience history content)
- Sources cited in description per hard rule 6: National Park Service / Fort
  Raleigh National Historic Site, NCpedia, History Hit.
- **PUBLISHED 2026-11-03.** Katie approved on the HQ dashboard
  (to-do `r20261103-youtube-production-03`). This session's auto-mode safety
  gate blocked it from running the `--yes` publish itself ("Create Public
  Surface"), so Katie ran it herself from her Mac terminal:
  `postId cmw11tt9l024rnx06emyi3utv` (integration `cmvy6plen09q6nk0750rg2fha`).
  Confirmed live public.
- Note: this video was originally produced in a 2026-11-02 session but could
  not be uploaded that day because the device bridge to Katie's Mac was
  unreachable; the finished media file from that run was not recoverable in
  a later session, so narration, all 9 images, and video assembly were
  redone from the surviving script on 2026-11-03. No content changes from
  the original plan — same script, same shot list, same settings.

## 2026-12-30 — 16, Ross Sea party (made, not dispatched)

"10 Men Were Stranded in Antarctica for a Man Who Never Came" (public, not made for kids). Replaces the video the 12/24 run should have made. Payload `16-ross-sea-party-payload.json`; video and thumbnail staged as `post-forgotten-and-found-16`. No publish run started. Publishing needs Katie's approval on GitHub.
- 2026-12-31: Katie approved the three Flannan Isles corrections in chat. All three posted and read back; the pin waits on her YouTube verification.
