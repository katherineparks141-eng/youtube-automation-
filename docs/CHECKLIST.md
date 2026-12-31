# YouTube Automation checklist

Created 2026-12-30. P1 = blocks publishing or money, P2 = soon, P3 = later. "Needs Katie" = spend, publish, sign-in,
setting or her decision. Add new items at the end with the next ID; never reuse one.

| ID | P | Status | Item | Source |
|---|---|---|---|---|
| YT-001 | P1 | done 12/30 | Channel phone-verified by Katie. The approved Ada Blackjack thumbnail is live on https://youtu.be/wW3dt9j3l1Q (set in Studio, not republished). Issue #32 closed. | youtube.com/verify, public thumbnail |
| YT-002 | P1 | done 12/31 | Katie picked `joe` (CC0). It is the default for F&F, at normal speed, and its files are in the media repo. F&F 18, Shorts 03 and 04 were re-measured or remade with it. Videos already live keep the old voice. | Katie in chat 12/31, model card |
| YT-003 | P1 | closed 12/30 | Runway credits no longer matter: Katie replaced Runway with Higgsfield (150 credits a month for this project; 1,210 on the account 12/30). Repo docs updated. Whether to cancel Runway is her billing choice. | CLAUDE.md step 3, Higgsfield balance |
| YT-004 | P1 | done 12/30 | F&F 15 (Ada Blackjack) approved by Katie and live: https://youtu.be/wW3dt9j3l1Q (run 52819724247). Thumbnail live too (YT-001). | GitHub |
| YT-005 | P1 | waiting: Thu 12/31 | Routine made nothing on 12/24, 12/25, 12/28, 12/29. 12/28 was a Claude billing refusal, since fixed. Read the log of the 12/31 12:30 PM ET run. F&F 17 is already made and staged, so that run only has to check it and start the publish run. | routine run logs |
| YT-006 | P2 | done 12/30 | Current `docs/ROUTINE_PROMPT.md` loaded into the routine (`gh api` for issues, `--ref main`). | trig_012ew37Hpa53gcRdTRL4TZ3q |
| YT-007 | P1 | waiting: Thu 12/31 | Cloud runs are blocked from most sites (seen: Hugging Face, Canva, cloudfront.net), so yt-dlp, public-domain photos and Higgsfield picture files likely fail there. `preflight.py net` now logs which ones. The fix is YT-027. | routine run logs 12/18 to 12/22 |
| YT-008 | P2 | waiting: 1/1 and 1/6 | Ada Blackjack (F&F 15) and Ross Sea party (F&F 16) views against the F&F median (2 views): 48 hours on 1/1, 7 days on 1/6/2027. | both went live 12/30 |
| YT-009 | P2 | ready, needs Katie | Flannan Isles video: five facts are wrong, not only "radioed". A pinned comment, a description note and a comment for the Short are written. One yes covers all three. | `channels/forgotten-and-found/posts/12-flannan-isles-correction.md` |
| YT-010 | P3 | ready, needs Katie | Two Ada Blackjack Shorts are made and checked: "Big Circles" (36 s) and "Ten Past Nine" (35 s), both in the new `joe` voice. Each needs its own yes, then staging. | `channels/forgotten-and-found/shorts/03-*`, `04-*` |
| YT-011 | P2 | done 12/30 | Hook Short read (HQ-043). About 7 days (12/26 snapshot): Flannan hook 12 views, Dutchman 9. 12/30: 12 and 10; 60% and 37.5% stayed. Too few views to call a winner; the plan wanted 3 Shorts to compare against and only 2 exist. | `data/youtube-analytics.json`, Studio |
| YT-012 | P3 | open, needs Katie | Short AI video clips for Shorts (HQ-040). Needs a dollar amount; stills with pans and zooms work now. | `~/katie-hq/CHECKLIST.md` |
| YT-013 | P3 | open, needs Katie | Try the youtube-agent-skill skills (HQ-057). Not installed; needs a yes to download. | `~/katie-hq/CHECKLIST.md` |
| YT-014 | P3 | open, needs Katie | Decide whether Sleepy Meadow gets its own channel. | `CLAUDE.md` open items |
| YT-015 | P3 | waiting | First monthly Sleepy Meadow compilation. 1/1/2027 is a first Friday, but every finished story uses preview-size pictures, so none qualify. Needs about 3 new sharp stories (25+ minutes). | `CLAUDE.md` pipeline step 1 |
| YT-016 | P2 | open, needs Katie | Stories 01-03 use the old Pip look (too close to Peter Rabbit) and are leave-out candidates; her review is still noted as pending. | Sleepy Meadow `CHANNEL.md`, issue #14 |
| YT-017 | P2 | checked 12/30, needs Katie | Amy voice (Sleepy Meadow): its card says "License: See URL", and that repo has no entry named amy, so its license can't be confirmed. Safe swap: `kristin` (female, public domain recordings, trained from scratch). A bedtime sample of both was made. | HF model card, MycroftAI/mimic3-voices |
| YT-018 | P3 | planned, waiting | Private media repo is about 740 MB, about 93 MB more with each F&F video. 1 GB is GitHub's advice, not a limit; under 5 GB is the strong advice. Plan: `docs/AUTOMATION.md`, "Media repo size". Needs Katie's yes when it is time. | `git ls-tree`, 12/30 |
| YT-019 | P3 | open, needs Katie | Dependabot, secret scanning and code scanning are off for the public repo. Turning them on is a settings change. | `gh api`, 12/30 |
| YT-020 | P3 | open | Revisit the quota extension audit only if uploads near 6 a day. | `docs/AUTOMATION.md` |
| YT-021 | P2 | open, needs Katie | Pick the number that keeps the channel alive on 6/30/2027. Now: 2 subscribers, 1 watch hour, 69 views in 30 days. | project-health profile |
| YT-022 | P3 | code done, needs Katie | Watch time and average percent are now in the daily stats code and stay `null` until she enables the YouTube Analytics API and signs in once more (`python3 -m automation.get_refresh_token`). Click rate isn't in that API: read it in Studio. | `automation/analytics.py` |
| YT-023 | P3 | open, needs Katie | Sleepy Meadow 03 never uploaded (quota, 11/7) and uses the old Pip design. Drop it for good or remake it. | session A, 12/30 |
| YT-024 | P1 | done 12/30 | F&F 16 (Ross Sea party) approved by Katie and live with its thumbnail: https://youtu.be/et7BeKl5rh8 (run 52841345086). | GitHub |
| YT-025 | P2 | script ready, waits on YT-027 | Sleepy Meadow story missed on 12/25: "First Snow" is written, narrated as a test (12:20), with 28 picture prompts and a shot list. About 21 to 30 Higgsfield credits. | `channels/sleepy-meadow-stories/ready/16-first-snow/` |
| YT-026 | P2 | staged, waiting: Thu 12/31 | F&F 17 (Andrée's balloon) replaces the video missed on 12/28. Made, checked and staged 12/30; the 12/31 run starts the publish run and Katie approves it on GitHub. | `channels/forgotten-and-found/posts/17-andree-balloon-payload.json` |
| YT-027 | P1 | Katie says done 12/31, waiting for proof from a new run | Let the cloud routine reach the picture and voice sites. In the routine's environment settings, Network access, add: `*.wikimedia.org`, `*.wikipedia.org`, `*.loc.gov`, `*.archive.org`, `*.youtube.com`, `*.googlevideo.com`, `*.cloudfront.net`, `*.canva.com`, `naciscdn.org`. A session that started 12/31 8:44 AM ET was still blocked, but it began around when she changed it; the next new run's `preflight.py net` lines decide. Without it no new video with new pictures can be made in the cloud. | routine run logs 12/18 to 12/22 |
| YT-028 | P2 | script ready | F&F 18, the ghost ship Carroll A. Deering: script (8:34 measured with `joe`), sources and picture plan are done. Next: pictures (about 15 Higgsfield credits plus free newspaper pages), shot list, render. The cloud run on Mon 1/4 can do it once YT-027 is in place. | `channels/forgotten-and-found/ready/18-carroll-deering/` |

Done, for the record: HQ-032 (Blender test, 12/19, `research/blender-python-test.md`), HQ-074 (TokScript connector is
connected), 16 breakout rule changes (12/23), approval gate and publisher setup (11/9).

## Licenses (checked 2026-12-30)

| Used | License | Source |
|---|---|---|
| `en_US-joe-medium` (F&F, since 12/31) | CC0 | https://huggingface.co/rhasspy/piper-voices/blob/main/en/en_US/joe/medium/MODEL_CARD |
| `en_US-lessac-medium` (F&F videos live before 12/31) | Research only; "any commercial purpose" excluded | https://www.cstr.ed.ac.uk/projects/blizzard/2013/lessac_blizzard2013/license.html |
| `en_US-amy-medium` (Sleepy Meadow) | Not confirmed: card says "See URL" (repo is CC BY-SA 4.0 but lists no voice named amy); fine-tuned from a CC BY 4.0 voice, not lessac | https://huggingface.co/rhasspy/piper-voices/blob/main/en/en_US/amy/medium/MODEL_CARD |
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
