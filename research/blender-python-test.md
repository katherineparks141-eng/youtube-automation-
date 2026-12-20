# Blender + Python short animated scene: free test plan (HQ-032), 2026-12-19
**Status: blocked on an install (needs Katie's yes). Nothing was installed or run.**
Checked this Mac: no Blender app (`/Applications`, Spotlight, Homebrew casks) and `import bpy` fails.

What the test needs (both free):
1. Blender, one of: `brew install --cask blender` (about 300 MB app, GPL) or a Python venv with
   `pip install bpy` (about 350 MB wheel; Blender's own module, Python 3.11 builds are the safe pick
   and the Mac's default python is 3.15, so Homebrew python3.11 would be needed).
2. Then a headless run: `blender -b -P pipeline/blender_scene_test.py` (or `python scene_test.py` with bpy).

What the test would do (script not written yet because it cannot be run to check it): build a
lighthouse (cylinder + cone + emissive lamp), a wave plane with a Noise displace modifier, keyframe a
slow camera orbit over 120 frames at 24 fps, render with EEVEE to a 1080x1920 PNG sequence, and
stitch with `ffmpeg -framerate 24 -i %04d.png -c:v libx264 -pix_fmt yuv420p out.mp4`. Success =
a 5 s 9:16 clip with motion that stills + pans cannot fake (waves, light sweep). Cost $0. Risk:
Blender scenes need hand-made assets, so each new video topic costs far more effort than the
free still-image path in `pipeline/make_short.py`.

To unblock: Katie says yes to installing Blender (cask or bpy), then run this test in a session.
