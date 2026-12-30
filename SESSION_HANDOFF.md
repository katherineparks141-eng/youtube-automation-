## 2026-12-30 · Catch-up: Ada Blackjack live, thumbnail live, routine prompt fixed
**Done:** Ada Blackjack (F&F 15) public since 12/30 19:09 UTC: https://youtu.be/wW3dt9j3l1Q, with its approved thumbnail (Katie phone-verified the channel; issue #32 closed). Live routine has the current prompt. `docs/CHECKLIST.md` created. Health score 31/100. Full list: `docs/CATCHUP-2026-12-30.md`. $0 spent.
**Decided by Katie:** approved the Ada Blackjack publish on GitHub.
**Next:**
1. Finish F&F 16 (Ross Sea party): script is merged; video and thumbnail are being made in the "catch-up A" session. Stage as `post-forgotten-and-found-16`, check it, then ask Katie before starting a publish run.
2. Read the Thu 12/31 12:30 PM ET routine run. It should take number 17, use yt-dlp and the 2K render for the first time in the cloud.
3. Ada Blackjack views against the F&F median (2): 48 hours on 1/1, 7 days on 1/6/2027.
**Waiting on:** Katie: Runway credits (YT-003), new F&F voice (YT-002), the 6/30 keep-alive number (YT-021), Flannan fix (YT-009).
**Watch out:** routine runs on 12/24 and 12/28 failed at launch, and none is listed for 12/25 or 12/29. This repo has no STATUS.md; the checklist and this file are the status.

## 2026-12-23 16:50 · Ada Blackjack set for Monday 12/28 (wrap)
**Done:** Ada Blackjack video (F&F 15, 9:31) and thumbnail made, checked and staged in the private media repo as `post-forgotten-and-found-15`. All 16 rule changes merged and the live routine has the new prompt. One-time Mac task `youtube-publish-15-dec28` is set. PRs 27 to 30 merged. $0 spent, about 108 Runway credits left. Nothing published.
**Decided by Katie:** "Publish Monday" (this video, title and thumbnail, public, 12/28) and "Create the Monday task". She still approves on GitHub.
**Next:**
1. Read the log of the Thu 12/24 12:30 PM routine run: it is the first one on the new rules (F&F, should be number 16, needs a thumbnail). It makes everything in the cloud, so check that the render finished and the file is under 95 MB.
2. Sat 12/26: pull the 7-day numbers for F&F Short 01.
3. Mon 12/28: noon ET the task starts the run and adds a to-do; Katie approves around 2 PM. Then confirm the video AND its custom thumbnail are live. If the task didn't run: `gh workflow run publish.yml -f post=channels/forgotten-and-found/posts/15-wrangel-island-ada-blackjack-payload.json -f tag=post-forgotten-and-found-15`, and the hash in the `prepare` log must be `d5355068f5c6cc2aecb7f875385363216953b1d2f9527e7caea80c1a187cb734`.
4. Compare its views with the F&F median (2 views) on **12/30 (48 hours) and 1/4/2027 (7 days)**. One video is a hint, not proof.
**Waiting on:** Katie: approve or reject the 12/24 and 12/25 videos before Monday, then approve this one. `lessac` voice license before monetizing.
**Watch out:** GitHub runs one publish at a time, so a run left waiting blocks the next, and a third can cancel the second. The Monday routine also makes a new F&F video. The thumbnail upload has only run against a fake YouTube; if the channel isn't phone-verified (not checked) YouTube refuses it and an issue opens. Two Shorts for this video are outlined in `scripts/15-wrangel-island-ada-blackjack.md`; each needs its own yes. The live Flannan video says a ship "radioed" the light was out (it was reported after docking); a fix needs Katie's yes.
**Branch/uncommitted:** main · 0 uncommitted · 0 unpushed · runs to check: none today

## 2026-12-23 16:38 · Ada Blackjack video made, 16 rule changes applied
**Done:** (1) Finished video, 9:31, 144 shots, average 4.0 s a picture, and a 1280x720 thumbnail: `finished/wrangel-island-ada-blackjack/` on Katie's Mac (gitignored; `source/` has everything needed to re-render). Checked: a transcript of the finished file matches the script (only spellings of names and numbers differ), frame sheets of the whole video, -14 LUFS, words 4 or fewer, every AI picture labeled, `preflight.py final` = OK. Notes and draft payload are in `channels/forgotten-and-found/drafts/`. (2) All 16 rule changes: thumbnail upload and "no thumbnail = refused" in `automation/`, new `pipeline/` tools (shot list, music, map, preflight), CLAUDE.md steps 1 to 4 and packaging, ROUTINE_PROMPT.md, both CHANNEL.md files, analytics now counts Shorts and 5 older videos. The live routine (trig_012ew37Hpa53gcRdTRL4TZ3q) gets the new ROUTINE_PROMPT.md text right after this merges; if its prompt still calls Canva the main picture source, that swap did not happen. Tests: 32 pass. $0 spent; 28 leftover Runway credits used, about 108 left.
**Decided by Katie:** "Yes, do both. Make the video and apply all 16 rule changes; nothing gets published."
**Next:** done; it became number 15. See the entry above.
**Waiting on:** see the entry above.
**Watch out:** nobody has checked whether the channel is phone-verified; if not, the video goes live, the thumbnail is refused and an issue opens. The thumbnail upload has only been tested against a fake YouTube, so the first real publish is its first real test. First routine run on the new rules: Thu 12/24 12:30 PM ET; read its log. Sleepy Meadow now needs 2K Runway pictures, so credits limit how many can be made. The monthly compilation needs enough stories made with sharp pictures, so not yet. Sleepy Meadow 03 isn't on the public video list, so analytics leaves it out. Live Flannan video still says a ship "radioed" the light was out (it was reported after docking); changing it needs Katie's yes. Short 01 7-day pull is due 12/26.
**Branch/uncommitted:** feat/thumbnails-shot-assembly-wrangel-video -> PR · nothing staged, uploaded, scheduled or published

## 2026-12-23 16:00 · Breakout research + Ada Blackjack package drafted
**Done:** Found why strangers don't watch (no real thumbnail, 1.3% click rate; one still held 41-65 s, average view 0:53; topic-style titles). Explained the 4,320 total: 4,242 are one 2017 sorority video. Saved `research/2026-12-23-breakout-research.md`, `docs/FF_SCRIPT_TEMPLATE.md`, and a full unnumbered package in `channels/forgotten-and-found/drafts/wrangel-island-ada-blackjack-package.md` (1,620 words, measured 8:54 with the real narrator; 126 shots). Nothing made, staged, scheduled or published. $0 spent.
**Decided by Katie:** nothing yet. Her brief: publishing stays a separate yes.
**Next:** if she says yes: (1) build thumbnail upload + shot-timed assembly, (2) make the video, (3) apply the 16 rule changes in section 6 of the research file. Then compare with the F&F median (2 views): **check 1 = 48 hours after go-live, check 2 = 7 days after go-live.** If it goes live on the next open F&F slot, Mon 12/28, that is **12/30 and 1/4/2027**; move both if the date moves. One video is a hint, not proof.
**Waiting on:** Katie: one yes to make this video and apply the rule changes; later, a separate yes to publish. `lessac` voice license before monetizing.
**Watch out:** the routine runs Thu 12/24 and will take F&F number 15, so number this one when it's made. It doesn't check `drafts/` yet, so it could pick Wrangel Island by chance. Live Flannan video (P1K-Ja9vN6w) says a ship "radioed" that the light was out; its own script says it was only reported after docking. Changing or commenting on it needs Katie's yes. Short 01 7-day pull is still due 12/26.
**Branch/uncommitted:** research/breakout-formulas-wrangel-package -> PR · docs only, no live change
