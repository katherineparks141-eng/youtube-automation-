## 2026-12-31 16:15 · Katie's yes-list from the deep dive, finished
**Done:** F&F titles to 100 characters, length 8 to 14 minutes, a picture every 10 s after the first 30; Sleepy Meadow thumbnails are one big gentle face plus the story's name; gatekeeping hook dropped; reviewer trial on. Publisher refuses a video with no passing idea card. On YouTube: Flannan corrections, Ada's link, four end screens, two playlists, banner, channel description. $0, 0 credits.
**Next:** Fri 1/1 run: First Snow needs its idea card first (proof is in its `docs/FIX-LIST.md` row). Read `docs/REVIEW-LOG.md` after it. Then the entry below.
**Waiting on:** Katie: YouTube's one-time verification to pin the Flannan comment (YT-009), Ada Shorts (YT-010).
**Watch out:** new videos join a playlist and get an end screen only by hand in Studio.

## 2026-12-31 15:05 · Content deep dive
**Done:** Full report in `docs/DEEP-DIVE-2026-12-31.md`. Cause: 29 of 33 videos began with no proof anyone wanted them; 1.4% of people shown our videos click. New: `docs/BUILD-TO-PASS-*.md`, idea card and `preflight.py idea`, `docs/IDEAS.md`, `docs/FIX-LIST.md`, silence check, fresh research file. YT-005 and YT-027 closed; YT-030 to YT-033 added. Proof: 1 of 3 ideas passed a fresh review. $0, 0 credits, nothing published.
**Next:** Fri 1/1 run: First Snow, fixing its row on `docs/FIX-LIST.md` first. Mon 1/4: the Karluk, not Carroll Deering. Tue 1/5: the lost mitten.
**Waiting on:** Katie: channel page (YT-032), plus the older ones below.
**Watch out:** the pre-check alone doesn't catch a weak story; the reviewer trial is on since 12/31 (YT-030). Check `docs/REVIEW-LOG.md` after the 1/1 run for its first rows.
**Branch/uncommitted:** see the PR for this entry · nothing uncommitted

## 2026-12-31 09:15 · Checklist and dashboard audit
**Done:** Every open checklist row checked against GitHub, YouTube, the media repo and the HQ log. Closed: YT-016 and YT-023 (Katie decided on 12/8 and 12/2), YT-026 (17 is live). YT-007 merged into YT-027. Corrected: YT-005, 008, 012, 018, 019, 021, 027. Added YT-029 (vidIQ, HQ-075). All 33 project videos are public. Stats refreshed 9:05 AM: 3 subscribers. Sleepy Meadow `CHANNEL.md` still said Amy; now Kristin. Nothing published, $0, 0 credits.
**Next:** read the 12:30 PM run (YT-005, YT-027): no second video, and what `preflight.py net` says. The "blocked" result at 8:46 AM came from a session opened before Katie's change, so it doesn't count.
**Waiting on:** Katie: Flannan yes (YT-009), Shorts yes (YT-010), Google sign-in (YT-022), the 6/30 number (YT-021), own channel for Sleepy Meadow (YT-014), vidIQ sign-in (YT-029). All are dashboard to-dos.
**Later 12/31:** Runway is cancelled (Katie). All 19 audit fixes are on the dashboard.

## 2026-12-31 09:05 · Sleepy Meadow voice is now Kristin
**Done:** Katie picked `kristin` (YT-017 closed). Docs, `setup_tts_voices.sh`, `make_short.py` notes and the First Snow README use it; its files are in the media repo. First Snow re-measured: 10:40, shot list passes. "Oona" is respelled in `say.json`.
**Next:** First Snow is the next Sleepy Meadow video; it still waits on the picture-site test (YT-027). Then the entry below.
**Waiting on:** see the entry below.

## 2026-12-31 08:45 · Forgotten & Found voice is now Joe
**Done:** Katie picked `joe` (YT-002 closed). It is the default in `generate_narration.py`, `make_short.py` and `setup_tts_voices.sh`, and its files are in the media repo. F&F 17 remade and restaged under the same name (9:51, new chapter times). Shorts 03 and 04 remade. F&F 18 re-measured, 8:33.6, two lines reworded. Nothing published, $0, 0 credits.
**Decided by Katie:** Forgotten & Found uses Joe.
**Next:** F&F 17 is live since 8:51 AM ET, approved by Katie: https://youtu.be/dvS46MJik5A (title, thumbnail and chapters checked). The 12:30 PM run should make no second video (CLAUDE.md step 0) and log `preflight.py net` (YT-027). Then the entry below from step 2.
**Waiting on:** Katie: Flannan yes (YT-009), Shorts yes (YT-010), Google sign-in (YT-022), the 6/30 number (YT-021).
**Watch out:** Joe can blur "ship" and foreign names (CLAUDE.md step 2). First Snow uses the bedtime voice, so this doesn't affect it. Old-voice copies: `finished/andree-balloon/old-voice/` and `finished/shorts/old-voice/`.
**Branch/uncommitted:** see the PR for this entry · nothing uncommitted

## 2026-12-30 23:00 · Three episodes ready, one waiting on the 12/31 run
**Done:** F&F 17 (Andrée's balloon) made, checked and staged as `post-forgotten-and-found-17`; publish run NOT started. F&F 18 (Carroll A. Deering) script and Sleepy Meadow 16 (First Snow) script plus shot list are in `channels/*/ready/`. Two Ada Blackjack Shorts made. Flannan correction written (five facts wrong, not one). Voice samples made. Pipeline: CLAUDE.md step 0 "finished work first", `preflight.py net`, 6 voices, watch time in stats (off until sign-in), square pictures with AI labels in `make_short.py`. $0 and 0 credits spent, nothing published.
**Decided by Katie:** nothing new. (Higgsfield replaced Runway earlier on 12/30.)
**Next:**
1. Thu 12/31 12:30 PM ET run: it should find 17 staged, check it and start the publish run. Katie approves on GitHub; approving makes it public. If the run did nothing: `gh workflow run publish.yml --ref main -f post=channels/forgotten-and-found/posts/17-andree-balloon-payload.json -f tag=post-forgotten-and-found-17`.
2. Read that run's `preflight.py net` lines (YT-007). Blocked sites = Katie does YT-027.
3. Fri 1/1 run: First Snow (YT-025), only if picture files are reachable. Mon 1/4: F&F 18 (YT-028).
4. Views of 15 and 16: 48 hours on 1/1, 7 days on 1/6/2027 (YT-008).
**Waiting on:** Katie: network list (YT-027), voice pick (YT-002, YT-017), Flannan yes (YT-009), Shorts yes (YT-010), Google sign-in for watch time (YT-022), the 6/30 number (YT-021).
**Watch out:** the cloud has blocked Hugging Face, Canva and cloudfront before; other sites are not tested from there. Don't spend Higgsfield credits until one picture downloads. If the voice changes, re-measure 18 and First Snow before making pictures. F&F 17 source files are in `~/youtube-automation/finished/andree-balloon/` (gitignored).
**Branch/uncommitted:** see the PR for this entry · nothing uncommitted

## 2026-12-30 16:35 · Catch-up wrapped, two videos live
**Done:** F&F 15 Ada Blackjack (https://youtu.be/wW3dt9j3l1Q) and F&F 16 Ross Sea party (https://youtu.be/et7BeKl5rh8) approved by Katie and public 12/30, both with thumbnails. Channel phone-verified, issue #32 closed. Live routine has the current prompt. Checklist created; full list in `docs/CATCHUP-2026-12-30.md`. Health 41/100. Dashboard card, YouTube numbers and to-dos updated. $0 spent.
**Decided by Katie:** publish both videos. Runway: not decided.
**Next:**
1. Read the Thu 12/31 12:30 PM ET routine run (YT-005, YT-007). It should make number 17, with the first cloud use of yt-dlp and the 2K render. If it is waiting, Katie approves it; approving makes it public right away.
2. Views of 15 and 16 against the F&F median (2): 48 hours on 1/1, 7 days on 1/6/2027 (YT-008).
3. Sleepy Meadow is due Fri 1/1 and has no video; its pictures need Runway credits (YT-003, YT-025).
**Waiting on:** Katie: Runway pay or drop (YT-003), new F&F voice (YT-002), the 6/30 keep-alive number (YT-021), Flannan fix (YT-009).
**Watch out:** routine runs on 12/24 and 12/28 failed at launch; none is listed for 12/25 or 12/29. Two Ada Blackjack Shorts are outlined in her script file; each needs its own yes. This repo has no STATUS.md: the checklist and this file are the status.
**Branch/uncommitted:** main · 0 uncommitted · 0 unpushed · runs to check: none today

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
