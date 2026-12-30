# YouTube Automation checklist

Created 2026-12-30. P1 = blocks publishing or money, P2 = soon, P3 = later. "Needs Katie" = spend, publish, sign-in,
setting or her decision. Add new items at the end with the next ID; never reuse one.

| ID | P | Status | Item | Source |
|---|---|---|---|---|
| YT-001 | P1 | open, needs Katie | Phone-verify the "Katie Tuell" channel at youtube.com/verify. Without it custom thumbnails and videos over 15 minutes are refused. | youtube.com/verify, 12/30 |
| YT-002 | P1 | open, needs Katie | Replace the F&F voice `en_US-lessac-medium`: its training data license is research-only, no commercial use. Pick from the voices below. | Lessac license, HF model card, 12/30 |
| YT-003 | P1 | open, needs Katie | Runway Pro ($35) payment failed 12/26, credits paused notice 12/27. 131 credits show on 12/30 (108 bought, 23 plan); whether pictures still generate is untested. Pay or drop the plan. | Runway email, Runway connector |
| YT-004 | P1 | open | Publish F&F 15 (Ada Blackjack): run 52819724247 waits for approval. Then check the video and thumbnail are live. | GitHub, `SESSION_HANDOFF.md` |
| YT-005 | P1 | open | Routine made nothing on 12/24, 12/25, 12/28, 12/29. 12/24 and 12/28 failed before Claude started; no run exists for the other two (cause: no data). Read the log of the next run (Thu 12/31 12:30 PM ET). | routine run logs |
| YT-006 | P2 | open, needs Katie | Paste the current `docs/ROUTINE_PROMPT.md` into the routine (fixes `gh issue list`, which fails in cloud, and adds `--ref main`). | 12/22 run log |
| YT-007 | P2 | open | Confirm yt-dlp search and the new 2K render work in a cloud run; neither has run there yet. | routine run logs |
| YT-008 | P2 | open | Ada Blackjack views against the F&F median (2 views): 48 hours and 7 days after it goes live (the 12/30 and 1/4 dates no longer apply). | `SESSION_HANDOFF.md` |
| YT-009 | P2 | open, needs Katie | Flannan Isles video says a ship "radioed" the light was out; it was reported after docking. Fix or comment. | `SESSION_HANDOFF.md` |
| YT-010 | P3 | open, needs Katie | Two Shorts for Ada Blackjack are outlined; each needs its own yes. | script 15 |
| YT-011 | P2 | open | Compare views of the hook Short (HQ-043). 12/30: Flannan hook 12 views, Dutchman 10. Only 2 Shorts exist, the plan wanted 3 to compare against. | `data/youtube-analytics.json` |
| YT-012 | P3 | open, needs Katie | Short AI video clips for Shorts (HQ-040). Needs a dollar amount; stills with pans and zooms work now. | `~/katie-hq/CHECKLIST.md` |
| YT-013 | P3 | open, needs Katie | Try the youtube-agent-skill skills (HQ-057). Not installed; needs a yes to download. | `~/katie-hq/CHECKLIST.md` |
| YT-014 | P3 | open, needs Katie | Decide whether Sleepy Meadow gets its own channel. | `CLAUDE.md` open items |
| YT-015 | P3 | open | First monthly Sleepy Meadow compilation, once enough stories have sharp pictures. | `CLAUDE.md` pipeline step 1 |
| YT-016 | P2 | open, needs Katie | Stories 01-03 use the old Pip look (too close to Peter Rabbit) and are leave-out candidates; her review is still noted as pending. | Sleepy Meadow `CHANNEL.md`, issue #14 |
| YT-017 | P2 | open | Amy voice (Sleepy Meadow): the model card gives no license of its own ("See URL"). Confirm or swap when YT-002 is done. | HF model card |
| YT-018 | P3 | open | Private media repo is about 600 MB and grows with each video. Plan an archive step before 1 GB. | `gh api`, 12/30 |
| YT-019 | P3 | open, needs Katie | Dependabot, secret scanning and code scanning are off for the public repo. Turning them on is a settings change. | `gh api`, 12/30 |
| YT-020 | P3 | open | Revisit the quota extension audit only if uploads near 6 a day. | `docs/AUTOMATION.md` |

Done, for the record: HQ-032 (Blender test, 12/19, `research/blender-python-test.md`), HQ-074 (TokScript connector is
connected), 16 breakout rule changes (12/23), approval gate and publisher setup (11/9).

## Licenses (checked 2026-12-30)

| Used | License | Source |
|---|---|---|
| `en_US-lessac-medium` (F&F) | Research only; "any commercial purpose" excluded | https://www.cstr.ed.ac.uk/projects/blizzard/2013/lessac_blizzard2013/license.html |
| `en_US-amy-medium` (Sleepy Meadow) | Card says "See URL" (mimic3-voices repo is CC BY-SA 4.0); current file is fine-tuned from a CC BY 4.0 voice, not lessac | https://huggingface.co/rhasspy/piper-voices/blob/main/en/en_US/amy/medium/MODEL_CARD |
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
Swapping means: change `pipeline/setup_tts_voices.sh`, add the files to the media repo, listen to a sample.
