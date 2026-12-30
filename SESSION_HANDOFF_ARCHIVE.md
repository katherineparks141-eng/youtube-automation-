
## 2026-11-09 11:40 · Publisher rebuild
**Done:** PRs 1-8 merged. Direct YouTube API publisher (`automation/`), hash-bound approval via `publish-approval` environment (you = required reviewer; repo made public for that), private media repo `youtube-automation-media` read with `MEDIA_TOKEN`, daily `analytics.yml`, `.result.json` written back after publish, routine prompt in `docs/ROUTINE_PROMPT.md` (pasted into routine, live). Google Cloud project `youtube-automation` (app in production). Two private end-to-end tests passed; test artifacts archived.
**Decided by Katie:** Option 1 (chat routine produces, code publishes). Approval = GitHub, not dashboard. Repo public.
**Next:** Watch first routine run (Mon 12:37 PM ET). If it can't reach the media repo or start workflows via `gh`, fix that access. Then stage the stuck Sleepy Meadow video 03 via the new flow (media is on Katie's Mac) or drop it. `MEDIA_TOKEN` expires 2027-02-07.
**Waiting on:** first live routine run. **Watch out:** never publish outside `publish.yml`; media must stay in the private repo; analytics for new videos only from `data/youtube-analytics.json`.
**Branch/uncommitted:** main · 0 uncommitted · 0 unpushed · runs to check: routine run today

## 2026-11-09 19:40 · New routine with media repo access
**Done:** Old routine (`trig_01Cqhoxe6NxbohqsMRQrPLgb`) could not reach the media repo, and its repo list can't be safely edited, so it's paused. New routine `trig_012ew37Hpa53gcRdTRL4TZ3q` has both repos, same schedule and prompt, Canva + Runway connectors, Default cloud environment. Test run attached both repos.
**Blocked:** `huggingface.co` is denied in the Default cloud environment, so Piper voices can't download and no video gets made. Sleepy Meadow script 04 is written; nothing staged.
**Next:** Fix voice access (own copy in the private media repo, or allow the host in the environment). Then re-run. Canva, upload and `publish.yml` dispatch are still unproven in the new routine.
**Branch/uncommitted:** docs/routine-v2 · runs to check: next routine run

## 2026-12-10 17:30 · Catch-up from the publish logs (11/24 to 12/10)
**Done:** No handoff was written since 11/24; this entry is rebuilt from both `posts/pending-approval.md` logs and the `*.result.json` files, not from a live session. Published since then: Forgotten & Found 07 Dyatlov Pass (11/27), 08 Green Children of Woolpit and 09 Dunwich (12/4), 10 Great Molasses Flood (12/8); Sleepy Meadow 09 Ask for Help (11/28), 10 Wished He Could Glow (12/4), 11 Couldn't Wait (12/8), 12 Missed Mama (12/9).
**Decided by Katie:** each publish above went out on her GitHub `publish-approval` review; no new standing decisions recorded in the logs.
**Next:** Forgotten & Found 11 "Thonis-Heracleion: The Egyptian City That Sank for 1,200 Years" was produced 12/10 (5:31, sources cited, `scripts/11-thonis-heracleion.md`), staged and dispatched; publish run 48609441454 is `waiting` on her approval (checked 12/10 17:52 UTC). Katie HQ to-do r20261210-youtube-production-01.
**Waiting on:** Katie: approve run 48609441454; `lessac` voice license before monetizing; Pip review of Sleepy Meadow 01-03 (issue #14).
**Watch out:** 12/3 showed two publish runs can collide in the queue (story 10 had to be re-dispatched); dispatch one at a time.
**Branch/uncommitted:** claude/project-thread-jl8t57 (docs only) · runs to check: 48609441454

## 2026-11-24 18:15 · Stories 07+08 published
**Done:** Katie approved Sleepy Meadow story 07 (run 44787449303) and story 08 (run 45458685207) in chat; both runs succeeded and both are public: https://youtu.be/5g8uHlEoNdU and https://youtu.be/mU3b2K33XSk (result files in `channels/sleepy-meadow-stories/posts/`). Checked each payload first (public, made-for-kids yes, AI disclosure). Dashboard card updated; to-do `r20261124-youtube-production-01` ticked. Confirmed F&F Mary Celeste public since 11/20.
**Decided by Katie:** "approve story 07", then "Approve 08 now" (same day, her call over the stagger suggestion).
**Next:** nothing is waiting on approval; the routine's next run produces the next video and logs these two publishes in `pending-approval.md`.
**Waiting on:** Katie: `lessac` voice license; unpublished Sleepy Meadow video 3; Pip review of 01-03 (issue #14).
**Watch out:** to-do `r20261117-youtube-production-01` (story 06) is still open though story 06 went public 11/19; tick it when checked. The publisher still has no thumbnail upload. Local clone `main` was 43 commits behind origin; pull before reading. A chat approval = `gh api -X POST repos/<repo>/actions/runs/<id>/pending_deployments` with `state=approved`, only on Katie's yes for that exact video.
**Branch/uncommitted:** wrap/2026-11-24-stories-07-08 -> PR into main · 0 uncommitted · 0 unpushed · runs to check: none

## 2026-11-10 11:05 · Routine fixed, Pip redesigned
**Done:** Routine `trig_012ew37Hpa53gcRdTRL4TZ3q` (old one paused) has both repos, can't start helper agents, and must check git/gh before logging. Voices come from the media repo `voices/` (#11). Videos are committed as `staged/<tag>/video.mp4` and `automation/fetch_video.sh` reads them (#12). Log correction (#15). Pip redesigned in `character-reference.json` (#16).
**Decided by Katie:** redesign Pip (cream, one lop ear, ginger eye patch, mustard scarf, willow hollow; never brown/blue/burrow/round window/lantern/basket). Keep the routine running.
**Next:** check today's 12:30 run: new Pip reference id saved, video staged, `publish.yml` run waiting for approval. The publish dispatch and Actions fetch are still unproven.
**Waiting on:** Katie reviewing live Sleepy Meadow 01-03 (issue #14); `lessac` voice is research-only licensed (to-do added).
**Watch out:** `staged/post-sleepy-meadow-stories-04/` is the old-look video. Never publish it.
**Branch/uncommitted:** main · 0 uncommitted · 0 unpushed · runs to check: routine run 2026-11-10 12:30 ET

## 2026-11-10 09:15 · Routine fixes: voices + video staging
**Done:** Piper voices are now in the private media repo `voices/` (PR #11), and narration works in the cloud. Cloud sessions get HTTP 403 creating GitHub Releases, so the routine now commits `staged/<tag>/video.mp4` to the media repo. `publish.yml` reads it via `automation/fetch_video.sh`, falling back to a release for old tags (PR #12). Routine `trig_012ew37Hpa53gcRdTRL4TZ3q` prompt updated to match.
**Unproven:** the routine pushing the video file, `gh workflow run` from the cloud session, and the Actions fetch with `MEDIA_TOKEN`. First real test is today's 12:30 run.
**Flag for Katie:** the `lessac` voice (Forgotten & Found) is trained on recordings licensed for "Research Purposes only". Check before monetizing.
**Next:** check the 12:30 run (`list_runs` on the routine, then `publish.yml` runs). Sleepy Meadow 04 video from last night was not saved; today's run makes a new one.
**Branch/uncommitted:** main · runs to check: routine run 2026-11-10 12:30 ET

## 2026-12-22 09:00 · F&F 14 published, repo tidied
**Done:** Katie approved in chat; run 50862011749 published "The Isdal Woman" public: https://youtu.be/S_cuj9o-Z6w (oEmbed confirmed). HQ to-do r20261221-youtube-production-01 ticked. Old Shorts drafts and review stamps moved to `~/youtube-automation-archive/2026-12-22/shorts-drafts/`; stale worktree epic-benz-cd8239 removed; `.claude/` and `shorts-drafts/` now gitignored.
**Decided by Katie:** "Clean up everything and approve publishing".
**Next:** pull Short 01 views (48 h pull was due 12/21, no record of it; 7-day pull due 12/26); publish 3 more F&F Shorts with ordinary hooks to compare.
**Waiting on:** Katie: `lessac` voice license before monetizing.
**Branch/uncommitted:** main · 0 uncommitted · 0 unpushed · runs to check: none

## 2026-12-19 22:50 · Shorts published
**Done:** Katie said "yes to both" in chat; both Shorts went out through `publish.yml` (staged in the media repo, each run's approval given on her chat yes). Short 01 hook test (Flannan Isles): https://youtu.be/g29CFkJE6WM. Short 02 Dutchman teaser: https://youtu.be/hM5Ae8C4UEA. Both public, made-for-kids no. Result files in `channels/forgotten-and-found/shorts/`; `publish.yml` now also records `shorts/*.result.json`.
**Next:** hook test clock starts 12/19 (Short 01). Pull views at 48 h and 7 days; publish at least 3 more F&F Shorts with ordinary hooks, then compare (plan in the entry below). Blender (HQ-032) installed on her yes and tested: works, but plain-looking; see `research/blender-python-test.md` and `pipeline/blender_scene_test.py`.
**Watch out:** the old `.result.json` glob only covered `posts/`; fixed.
**Watch out:** the old `.result.json` glob only covered `posts/`; fixed. Both Shorts confirmed live (oEmbed returns the right titles, author Katie Tuell). Script 12 header said "1920s poem"; corrected to 1912.

## 2026-12-19 22:14 · Group E: Shorts drafts (HQ-043, HQ-040), skill review (HQ-057)
**Done:** Two F&F Shorts drafted, **nothing uploaded, scheduled or published.** Short 01 (HQ-043): "Can't believe people are still gatekeeping this" Flannan Isles, 9:16, 43 s, cut from long-form post 12 (stills re-framed, new original script, captions burned in). Short 02 (HQ-040 free path): 12 s Flying Dutchman teaser from 3 Runway stills (21 leftover credits, no paid video). Both built by new `pipeline/make_short.py` (Piper + Pillow + ffmpeg, $0). Files: `channels/forgotten-and-found/shorts/` (script md, spec, payload); videos untracked in `~/youtube-automation/shorts-drafts/` (gitignored). HQ-057: read `Jakeschincariol/youtube-agent-skill` yt-script/yt-package/yt-retention/yt-edit: safe (stdlib only, no network), nothing worth installing now (`research/youtube-agent-skill-review.md`). HQ-032: blocked, Blender not installed (`research/blender-python-test.md`).
**Review stamps:** `tiktok-reviewer` final: both videos and both payloads are **HOLD** (every check passes; only Katie's yes is missing). Stamps sit beside the files in `shorts-drafts/` (untracked). Short 01 first FAILED on an overstated "poem" claim; fixed ("likely inspired by a poem") and re-reviewed. Known soft spots: stills are upscaled/soft; two figures on the west landing look like they hold hands; `scripts/12` header says "1920s poem" but its body (and the Short) say 1912.
**Compare-views plan (HQ-043):** no earlier F&F Shorts exist (all 13 posts are long-form), so there is nothing to compare Short 01 against yet. After Katie approves and Short 01 publishes: (1) log publish time in `shorts/01-...payload.result.json`; (2) at 48 h and 7 days pull views with `postiz.py analytics`/`automation/analytics.py`; (3) publish Short 02 (no hook phrase) and at least 2 more F&F Shorts with ordinary hooks; (4) when 3 other Shorts have 7 days of data, compare Short 01's 7-day views and average view % against the mean of those 3 (hook test = ahead by 25%+ on both); note the result here and in CHANNEL.md. Until 3 other Shorts exist this stays "no data".
**Decided by Katie:** hook test approved 2026-12-09 (CHANNEL.md); YouTube budget $0.
**Next:** Katie approves a Short (or not). To publish: stage `staged/post-forgotten-and-found-short-01/video.mp4` in the private media repo, set payload `date`/`type`, dispatch `publish.yml`, she approves the `publish-approval` review. Titles/descriptions use placeholder dates (12/22, 12/24).
**Waiting on:** Katie: yes to a Short; yes to install Blender (HQ-032); `lessac` voice license before monetizing (Short narration uses it too).
**Watch out:** `make_short.py` needs Python 3.11-3.14 with `piper-tts` + `pillow` (not 3.15). Canva `generate-image` only returns 112 px thumbnails here; use Runway stills. Short titles run 60-71 chars.
**Branch/uncommitted:** claude/yt-ideas-e-dcc014 -> PR (merging cannot publish: `publish.yml` is manual-dispatch only; analytics.yml is a schedule that only reads)

## 2026-12-23 16:00 · Breakout research + Ada Blackjack package drafted
**Done:** Found why strangers don't watch (no real thumbnail, 1.3% click rate; one still held 41-65 s, average view 0:53; topic-style titles). Explained the 4,320 total: 4,242 are one 2017 sorority video. Saved `research/2026-12-23-breakout-research.md`, `docs/FF_SCRIPT_TEMPLATE.md`, and a full unnumbered package in `channels/forgotten-and-found/drafts/wrangel-island-ada-blackjack-package.md` (1,620 words, measured 8:54 with the real narrator; 126 shots). Nothing made, staged, scheduled or published. $0 spent.
**Decided by Katie:** nothing yet. Her brief: publishing stays a separate yes.
**Next:** if she says yes: (1) build thumbnail upload + shot-timed assembly, (2) make the video, (3) apply the 16 rule changes in section 6 of the research file. Then compare with the F&F median (2 views): **check 1 = 48 hours after go-live, check 2 = 7 days after go-live.** If it goes live on the next open F&F slot, Mon 12/28, that is **12/30 and 1/4/2027**; move both if the date moves. One video is a hint, not proof.
**Waiting on:** Katie: one yes to make this video and apply the rule changes; later, a separate yes to publish. `lessac` voice license before monetizing.
**Watch out:** the routine runs Thu 12/24 and will take F&F number 15, so number this one when it's made. It doesn't check `drafts/` yet, so it could pick Wrangel Island by chance. Live Flannan video (P1K-Ja9vN6w) says a ship "radioed" that the light was out; its own script says it was only reported after docking. Changing or commenting on it needs Katie's yes. Short 01 7-day pull is still due 12/26.
**Branch/uncommitted:** research/breakout-formulas-wrangel-package -> PR · docs only, no live change
