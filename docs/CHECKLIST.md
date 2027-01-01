# YouTube Automation checklist

Created 2026-12-30. P1 = blocks publishing or money, P2 = soon, P3 = later. "Needs Katie" = spend, publish, sign-in,
setting or her decision. Add new items at the end with the next ID; never reuse one.

| ID | P | Status | Item | Source |
|---|---|---|---|---|
| YT-001 | P1 | done 12/30 | Channel phone-verified by Katie. The approved Ada Blackjack thumbnail is live on https://youtu.be/wW3dt9j3l1Q (set in Studio, not republished). Issue #32 closed. | youtube.com/verify, public thumbnail |
| YT-002 | P1 | done 12/31 | Katie picked `joe` (CC0). It is the default for F&F, at normal speed, and its files are in the media repo. F&F 18, Shorts 03 and 04 were re-measured or remade with it. Videos already live keep the old voice. | Katie in chat 12/31, model card |
| YT-003 | P1 | closed 12/30 | Runway credits no longer matter: Katie replaced Runway with Higgsfield (150 credits a month for this project; 1,210 on the account 12/30). Repo docs updated. Katie said on 12/31 that Runway is cancelled. | CLAUDE.md step 3, Higgsfield balance |
| YT-004 | P1 | done 12/30 | F&F 15 (Ada Blackjack) approved by Katie and live: https://youtu.be/wW3dt9j3l1Q (run 52819724247). Thumbnail live too (YT-001). | GitHub |
| YT-005 | P1 | done 12/31 | The automatic run works again. The 12/31 12:30 PM run saw today's video was out, made no second one, spent nothing and logged its site check (commit 3803d70). It made nothing on 12/24, 12/25, 12/28 and 12/29. | `channels/forgotten-and-found/posts/pending-approval.md` |
| YT-006 | P2 | done 12/30 | Current `docs/ROUTINE_PROMPT.md` loaded into the routine (`gh api` for issues, `--ref main`). | trig_012ew37Hpa53gcRdTRL4TZ3q |
| YT-007 | P1 | merged into YT-027, 12/31 | Cloud runs blocked from the picture and voice sites. Same problem and same proof as YT-027; follow it there. | YT-027 |
| YT-008 | P2 | waiting: 1/1, 1/2, 1/6, 1/7 | Views against the F&F median (2 views). F&F 15 and 16 (live 12/30): 48 hours on 1/1, 7 days on 1/6/2027. F&F 17 (live 12/31): 1/2 and 1/7. First look 12/31 9:05 AM: 28, 4 and 0 views. | `data/youtube-analytics.json` |
| YT-009 | P3 | done 12/31 | Flannan Isles corrections are live: comment and description note on the video, comment on the Short. Comment pinned 12/31 after Katie verified the channel (advanced features). The spoken errors are still in the video, so don't link to it. | `channels/forgotten-and-found/posts/12-flannan-isles-correction.md` |
| YT-010 | P3 | dropped 12/31 | Both Ada Blackjack Shorts are dropped. Katie 12/31: "i agree with your recs" (the pick was drop). They were reworked twice at $0 and failed the fresh reviewer both times (STOP: NO). Nothing was staged or published; the long video https://youtu.be/wW3dt9j3l1Q stays up. Files kept: `finished/shorts/`. Don't ask again. | `channels/forgotten-and-found/shorts/03-*`, `04-*`, `docs/REVIEW-LOG.md` |
| YT-011 | P2 | done 12/30 | Hook Short read (HQ-043). About 7 days (12/26 snapshot): Flannan hook 12 views, Dutchman 9. 12/30: 12 and 10; 60% and 37.5% stayed. Too few views to call a winner; the plan wanted 3 Shorts to compare against and only 2 exist. | `data/youtube-analytics.json`, Studio |
| YT-012 | P3 | parked, needs a dollar amount | Short AI video clips for Shorts. The free version (stills with pans and zooms) is what Shorts use now. Tracked as HQ-040; Katie said free path only on 12/19. | `~/katie-hq/CHECKLIST.md` HQ-040 |
| YT-013 | P3 | open, needs Katie | Try the youtube-agent-skill skills (HQ-057). Not installed; needs a yes to download. | `~/katie-hq/CHECKLIST.md` |
| YT-014 | P3 | done 12/31 | Sleepy Meadow stays on Katie Tuell: no channel of its own. Katie said no in the HQ chat 12/31. Don't ask again unless she brings it up. | Katie in the HQ chat, 12/31 |
| YT-015 | P3 | waiting | First monthly Sleepy Meadow compilation. 1/1/2027 is a first Friday, but every finished story uses preview-size pictures, so none qualify. Needs about 3 new sharp stories (25+ minutes). | `CLAUDE.md` pipeline step 1 |
| YT-016 | P2 | done 12/8 | Old Pip look in stories 01-03: Katie decided on 12/8 to keep 01 and 02 public. 03 was never uploaded (YT-023). All three still stay out of the monthly compilation. Issue #14 closed 11/18. | HQ `CHECKLIST-DONE.md`, ref `s1205-youtube-needsyou` |
| YT-017 | P2 | done 12/31 | Katie picked `kristin` (public domain) for Sleepy Meadow. It is in the docs, the setup script and the media repo; First Snow re-measured with it (10:40, shot list still passes, "Oona" respelled). Amy's license could not be confirmed: don't use it for new videos. | Katie in the HQ chat, 12/31 |
| YT-018 | P3 | planned, waiting | Private media repo is about 960 MB (12/31), about 93 MB more with each F&F video, so it passes GitHub's 1 GB advice with the next one. That is advice, not a limit; under 5 GB is the strong advice. Plan: `docs/AUTOMATION.md`, "Media repo size", starts near 3 GB and needs Katie's yes then. | `gh api` file list, 12/31 |
| YT-019 | P3 | mostly done 12/30 | Dependency alerts and secret scanning are on since 12/30 (Katie's yes); 0 alerts open. Still off: code scanning and push protection. Turning them on is a settings change that needs her yes. | `gh api`, 12/31 |
| YT-020 | P3 | open | Revisit the quota extension audit only if uploads near 6 a day. | `docs/AUTOMATION.md` |
| YT-021 | P2 | open, needs Katie | Pick the number that keeps the channel alive on 6/30/2027. Now: 3 subscribers (12/31), 1 watch hour and 69 views in 30 days (both 12/30). | `data/youtube-analytics.json`, project-health profile |
| YT-022 | P3 | done 12/31 | Watch time and average percent are in the daily stats. Katie turned on the YouTube Analytics API 12/31; the 6:55 PM run filled 18 of 33 videos (the rest have no watch time from YouTube yet). No new sign-in was needed. Click rate isn't in that API: read it in Studio. | `data/youtube-analytics.json`, run 53058512524 |
| YT-023 | P3 | closed 12/2 | Sleepy Meadow 03 ("Didn't Want to Miss Anything") never uploaded; Katie said yes to archiving it on 12/2. Nothing was posted. Don't remake it without a new yes. | HQ `CHECKLIST-DONE.md`, ref `r20261107-youtube-production-01` |
| YT-024 | P1 | done 12/30 | F&F 16 (Ross Sea party) approved by Katie and live with its thumbnail: https://youtu.be/et7BeKl5rh8 (run 52841345086). | GitHub |
| YT-025 | P2 | done 1/1 | Sleepy Meadow 16, "Little Hedgehog Waits for the First Snow", made and staged: https://github.com/katherineparks141-eng/youtube-automation-/actions/runs/53189605102 (waiting on Katie's GitHub approval). ~42 Higgsfield credits used. | `channels/sleepy-meadow-stories/posts/pending-approval.md` |
| YT-026 | P2 | done 12/31 | F&F 17 (Andrée's balloon) approved by Katie and live with its thumbnail: https://youtu.be/dvS46MJik5A (run 52975793231). Replaces the video missed on 12/28. | GitHub, public page |
| YT-027 | P1 | done 12/31, one small gap | The cloud run reaches Wikimedia, Library of Congress, YouTube, Higgsfield picture files and map data (12:30 PM run). Internet Archive still says no (403), so use the others for old book pictures. | commit 3803d70 |
| YT-028 | P3 | set aside 12/31 (weak idea) | F&F 18, the ghost ship Carroll A. Deering: script (8:34 measured with `joe`), sources and picture plan are done. Mon 1/4 goes to the Karluk instead; what it needs before it can come back is on `docs/FIX-LIST.md`. | `channels/forgotten-and-found/ready/18-carroll-deering/` |
| YT-029 | P3 | open, needs Katie | vidIQ connector, to see what works on similar channels before picking topics. Katie said yes 12/20; the connector exists but needs her sign-in (she ticked the to-do 12/31; it is still not connected to Claude). Tracked as HQ-075; the yt-dlp search in CLAUDE.md step 1 does this for free meanwhile. | `~/katie-hq/CHECKLIST.md` HQ-075 |
| YT-030 | P1 | proof in, trial continues to 1/28/2027 | Reviewer trial worked on its first real try: the Fri 1/1 run got a working `Explore` reviewer both times (idea 93/100 PASS, finished video 79.5/100 PASS) — no "no reviewer" gap. | `docs/REVIEW-LOG.md`, `CLAUDE.md` "Reviewer trial" |
| YT-031 | P2 | done 12/31 | Four rules changed with Katie's yes: F&F titles up to 100 characters (hook in 60), F&F length 8 to 14 minutes, F&F pictures every 10 seconds after the first 30, Sleepy Meadow thumbnails one big gentle face plus the story's name. | `CLAUDE.md`, `docs/DEEP-DIVE-2026-12-31.md` |
| YT-032 | P2 | done 12/31 | Channel page: banner, description, two public playlists, end screens on the 4 videos, Ada's "Watch next" goes to Ross Sea. All with Katie's yes and read back. No trailer (not asked for). New videos must be added to their playlist and given an end screen by hand. | `docs/channel-page/README.md` |
| YT-033 | P1 | waiting: first run on or after 1/28/2027 | Did the deep dive work? Middle 7-day views of long videos published since 1/4: F&F 25 or more (was 1), Sleepy Meadow 10 or more (was 0). If not, change course. | `CLAUDE.md` pipeline, "Check date" |
| YT-034 | P3 | waiting: after the 1/28/2027 check (YT-033) | New names for both shows. Both stay on Katie Tuell (YT-014); this is only the names. @ForgottenAndFound is another history channel (2,560 subscribers, a 299K-view video); three other channels are called Sleepy Meadow Stories. | Katie in chat 12/31; YouTube, 12/31 |
| YT-035 | P2 | done 12/31 | Katie's yes 12/31. Live and read back on all 29: Flying Dutchman thumbnail A and description, the gatekeeping Short's line, one link line on 27 older videos. The Short's Related video is Ada, seen on the live Short. | `docs/drafts/2026-12-31-dutchman-and-links/README.md` |
| YT-036 | P1 | open, needs watching | Higgsfield picture risk, found 1/1 on Sleepy Meadow 16: asked for plain empty scenes ("a calm snowy pond, no animals") or a nest tucked under a hedge, and got back, more than once, an unrequested bear or child plus a hanging lantern inside an underground burrow cutaway — the exact look `character-reference.json`'s `doNot` list bans as reading like Peter Rabbit. Caught only because every picture actually used in the shot list was opened and looked at one by one before assembly, not just a sample. Fixed this once by adding explicit "no animals, no lantern, above ground, not a burrow" lines to the prompt and regenerating. Every future picture run should still look at each picture against its own prompt, not trust the text prompt alone to keep unwanted things out. | `channels/sleepy-meadow-stories/posts/pending-approval.md`, 1/1 entry |

Done, for the record: HQ-032 (Blender test, 12/19, `research/blender-python-test.md`), HQ-074 (TokScript connector is
connected), 16 breakout rule changes (12/23), approval gate and publisher setup (11/9).

## Licenses (checked 2026-12-30)

| Used | License | Source |
|---|---|---|
| `en_US-joe-medium` (F&F, since 12/31) | CC0 | https://huggingface.co/rhasspy/piper-voices/blob/main/en/en_US/joe/medium/MODEL_CARD |
| `en_US-lessac-medium` (F&F videos live before 12/31) | Research only; "any commercial purpose" excluded | https://www.cstr.ed.ac.uk/projects/blizzard/2013/lessac_blizzard2013/license.html |
| `en_US-kristin-medium` (Sleepy Meadow, since 12/31) | Public domain (LibriVox) | https://huggingface.co/rhasspy/piper-voices/blob/main/en/en_US/kristin/medium/MODEL_CARD |
| `en_US-amy-medium` (Sleepy Meadow videos live before 12/31) | Not confirmed: card says "See URL" (repo is CC BY-SA 4.0 but lists no voice named amy); fine-tuned from a CC BY 4.0 voice, not lessac | https://huggingface.co/rhasspy/piper-voices/blob/main/en/en_US/amy/medium/MODEL_CARD |
| piper-tts program | GPL-3.0-or-later (the program, not the audio it makes) | https://pypi.org/project/piper-tts/ |
| Music (`make_score.py`) | Made in code, no samples | `pipeline/make_score.py` |
| Maps (`make_map.py`) | Natural Earth, no permission needed | https://www.naturalearthdata.com/about/terms-of-use/ |
| Fonts | Cloud: Liberation / DejaVu (free). Mac: Avenir Next Condensed, under the macOS license (not reviewed) | `pipeline/assemble_shots.py` |

### Voices that can replace lessac (commercial use allowed)

| Voice | Sound | License | Built on | Source (model card) |
|---|---|---|---|---|
| `en_US-norman-medium` | male | public domain (LibriVox) | trained from scratch | https://huggingface.co/rhasspy/piper-voices/blob/main/en/en_US/norman/medium/MODEL_CARD |
| `en_US-joe-medium` (needs Piper 1.5+) | male | CC0 | another CC0 voice | https://huggingface.co/rhasspy/piper-voices/blob/main/en/en_US/joe/medium/MODEL_CARD |
| `en_US-john-medium` | male | public domain (LibriVox) | the public domain kristin voice | https://huggingface.co/rhasspy/piper-voices/blob/main/en/en_US/john/medium/MODEL_CARD |
| `en_US-kristin-medium` | female | public domain (LibriVox) | trained from scratch | https://huggingface.co/rhasspy/piper-voices/blob/main/en/en_US/kristin/medium/MODEL_CARD |

Avoid: `libritts_r` (fine-tuned from lessac), `ryan`, `hfc_female`, `hfc_male` (non-commercial).
Swapping means: add the two model files to the media repo's `voices/` and use `--voice <name>` (update CLAUDE.md step 2).

### How the samples came out (12/30)

The same 40 seconds in each voice, then written back down by a speech-to-text program (`base.en`):

| Voice | Result |
|---|---|
| joe | Every word came back right. **Picked by Katie 12/31.** In full scripts it can blur "ship" and Swedish names (CLAUDE.md step 2) |
| kristin | Three small slips in 100 words; also works for bedtime |
| john | Dropped or blurred a few words ("on an island near" became "on it and near") |
| norman | Blurred the most ("a balloon as" became "Beluna's") |

This measures clear speech only, not whether the voice sounds right for the channel. Katie decides by ear.
