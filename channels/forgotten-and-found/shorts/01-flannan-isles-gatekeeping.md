# Short 01 — "Can't believe people are still gatekeeping this" (Flannan Isles)
Channel: Forgotten & Found | Pillar: Unsolved & Unexplained | 9:16, ~43 s | HQ-043 hook test
Status: **DRAFT. Not uploaded, scheduled or published.** Needs Katie's `publish-approval`.

Cut from: long-form post 12 (Flannan Isles, https://youtu.be/P1K-Ja9vN6w). Visuals are six stills
pulled from that video and re-framed to 9:16 with new pans/zooms; the script below is new and
original (no transcript of any other video was used). Facts match `scripts/12-flannan-isles-lighthouse.md`
and its sources.

## Script (narration, Piper `lessac`, speed 1.05)
1. Can't believe people are still gatekeeping this. The real Flannan Isles report.
2. December, nineteen hundred. Three keepers. One Scottish island.
3. The relief crew lands. The lamp is clean and ready. The dishes are washed. Two oilskin coats are missing, and nobody is home.
4. Here's what the retellings skip. That famous logbook, with the terrified keepers and the storm? It's not in the official report. Researchers think it was likely inspired by a poem, written twelve years later.
5. What the investigator did find: storm damage on the west landing. A box of ropes swept away from sixty-five feet up.
6. His theory? A rogue wave. Three men, just doing their jobs.
7. The full record is on the channel. Link's in the description.

Captions are burned in (3 words at a time, lower third). AI disclosure and sources are in the
payload description (rule 3 and 6); the hook phrase is in the title and the first spoken line.

## Rebuild
```
# stills: one frame per scene of the long-form (t = 3, 51, 99, 159, 207, 255 s)
ffmpeg -ss 3 -i video.mp4 -frames:v 1 stills/s1.png   # repeat for s2..s6 at 51 99 159 207 255
python3 pipeline/make_short.py channels/forgotten-and-found/shorts/01-flannan-isles-gatekeeping.spec.json out.mp4
```
Draft files live (untracked, gitignored) in `~/youtube-automation/shorts-drafts/forgotten-and-found-01/`.
To publish later: stage as `staged/post-forgotten-and-found-short-01/video.mp4` in the private media repo,
then Katie approves the `publish.yml` run. Set the payload `date`/`type` at that time.
