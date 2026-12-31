# Ready: First Snow (Sleepy Meadow 16)

Written 2026-12-30. Script and shot list are finished; pictures are not made (they cost Higgsfield credits). Replaces the story
missed on 12/25 (YT-025). Made for kids: **yes**.

- **Title:** Little Hedgehog Waits for the First Snow | A Calm Winter Bedtime Story
- **First:** make the fixes in this story's row on `docs/FIX-LIST.md` (new opening, idea card, link to story 15).
- **Thumbnail:** Thistle's face big, worried and sleepy, one snowflake on her nose, warm light on blue night. Words: "First Snow".
- **Why this one:** research 12/23, idea 2. "Goodnight" seasonal stories had a median of 66,792 views, 9 of 20 above 100K.
  The repeated "Goodnight... And they walked on" is on purpose: low stimulation. New lead animal, new want, no "The Bunny Who".
- **Original:** Thistle comes from story 15, Oona from stories 1 and 2. No outside characters.
- **Measured narration:** 10:40 with `kristin` (Katie picked it 12/31; limit is 13:00). With the new opening and its extra shot it is 10:55 and
  the shot list still passes (tested 12/31). Use exactly this, or the shot cues will shift:

```
python3 pipeline/generate_narration.py channels/sleepy-meadow-stories/ready/16-first-snow/vo.txt narration.wav --voice kristin --say channels/sleepy-meadow-stories/ready/16-first-snow/say.json --sentence-silence 0.45 --timings timings.json
```

## Pictures (28, in `pictures.json`)

1. Run `preflight.py net`. If the picture files are blocked, stop here and report. Don't spend credits.
2. Make `ref_thistle` and `ref_pip` first and check them: Pip is cream, one ear down, mustard scarf only (see `character-reference.json`,
   `doNot`). Pass them as reference pictures on every later picture that shows that character.
3. Prompt = the picture's text + `style`. 16:9, 2K. Save as `pic/<name>.png` next to a copy of `shots.json`.
4. Cost: a free quote on 12/30 gave 0.75 credit per 2K picture, so 21 credits for 28, or about 30 with some redone. Ask for a fresh
   quote first and stay inside this project's 150 a month. Look at every picture before using it.

## Then

`make_score.py` with mood `lullaby` (new seed), `assemble_shots.py shots.json video.mp4`, thumbnail, `preflight.py final`.
The shot list passed the pace and length checks with the narration above (60 pictures, about 12.5 seconds each).

Description needs: "This video uses AI narration and AI-generated illustrations." plus 3 to 5 hashtags, one of them #SleepyMeadowStories.
