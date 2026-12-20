# Short 02 — Flying Dutchman teaser (HQ-040 free path test)
Channel: Forgotten & Found | 9:16, ~11 s | **DRAFT, not uploaded/scheduled/published.** Budget $0.
Teaser for long-form post 13 (https://youtu.be/sgc7lbNNqRw). Facts from `scripts/13-flying-dutchman.md`.

## Free path used
Per-shot prompts (below) -> 3 free stills (Runway `nano-banana-2`, 9:16, 7 credits each from the
leftover purchased balance CLAUDE.md says to spend down; Canva `generate-image` also works but only
returns 112 px thumbnails here, so it was not usable for full-res) -> `pipeline/make_short.py`
(Pillow pans/zooms + Piper `lessac` narration + burned captions, encoded with ffmpeg).
No paid AI video (Seedance, Kling, Runway video, Higgsfield) was used. **Paid AI video would need a
dollar amount from Katie; none was asked for.**

## Per-shot prompts (shared style: dark moody oil painting, no text/logos)
1. (0-4 s, slow push-in) "Vertical cinematic illustration, dark moody oil-painting style: a lone tall wooden sailing ship far out on a black stormy sea at night, its sails and rigging glowing faint ghostly red from within, thick fog around it, no people visible, no text, no logos."
2. (4-6.5 s, push toward the red ghost ship) "...the deck of a Victorian-era Royal Navy sailing warship at night seen from behind the helm, a dim lantern, rough dark sea ahead, and on the horizon a small red-glowing ghostly ship in the mist; no recognizable faces, no text, no logos."
3. (6.5-11 s, pull-back) "...close-up of an old leather-bound ship's logbook open on a wooden desk, candlelight, blank aged pages with faint handwriting lines (no readable words), a brass compass beside it, shadowy cabin with a porthole showing a stormy sea; no people, no text, no logos."

## Narration
1. In 1881, a future king is said to have logged a ghost ship that glowed red.
2. Thirteen people said they saw it.
3. But a folklorist who checked the archive logbooks found no mention.

Rebuild: `python3 pipeline/make_short.py 02-dutchman-teaser.spec.json out.mp4` with stills `s1..s3.png` beside the spec.
Files (untracked): `~/youtube-automation/shorts-drafts/forgotten-and-found-02-dutchman/`.
