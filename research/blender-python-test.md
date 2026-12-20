# Blender + Python short animated scene: free test (HQ-032), 2026-12-19
**Result: works.** Katie said yes to the install (2026-12-19); `brew install --cask blender` gave
Blender 5.3.1 (free, GPL). `blender -b -P pipeline/blender_scene_test.py -- OUT 48 540 960` built a
lighthouse + island + sea + night sky in Python and rendered 48 frames (540x960, EEVEE) in about
21 s; `ffmpeg -framerate 24 -i frame_%04d.png -c:v libx264 -pix_fmt yuv420p out.mp4` made a 2 s 9:16 clip
with a real camera push-in/orbit that stills + pans cannot fake. Sample (untracked):
`~/youtube-automation/shorts-drafts/blender-lighthouse-test.mp4`.

Not good enough to publish: flat grey primitives, the sea is almost invisible in the dark, and the
spot-light beam does not show (needs a volume-scatter material). Wave displacement is set up but
unseen at this lighting.

Verdict: Python driving Blender is cheap and reliable, but every new scene needs hand-built assets and
lighting work, far more effort per video than `pipeline/make_short.py` (AI stills + pans/zooms). Use it
only for a recurring set (e.g. a reusable lighthouse/ship scene for several Shorts). Next steps if wanted:
add a volume cube for the beam, a brighter moon, an ocean shader, and import a free CC0 ship model.
No cost; no paid asset or render service was used.
