# YouTube Automation — operating rules

This file is the standing playbook for Katie's fully-automated YouTube work. Any Claude
session working in this repo (or picking this project back up from `claude.ai`) should
read this first and follow it. It covers two channel concepts currently running
side-by-side as a test: **Forgotten & Found** (history/folklore, zero filming) and
**Sleepy Meadow Stories** (original kids' bedtime stories, zero filming). Full strategy
detail for both lives in the "Business Ideas Playbook" Claude Doc
(https://claude.ai/artifact/fb773ed3-b385-41b6-8489-a1b4d5704920, Ideas 8 and 9) — this
file is the *execution* rules, that doc is the *strategy*. Keep both in sync.

## Hard rules (never break these)

1. **Never publish without Katie's explicit yes on that exact post.** The posting script
   (`~/katie-hq/shared/postiz.py` on her Mac) previews by default and only sends with
   `--yes`. That flag is only ever used after Katie has approved that specific video,
   title, description, and privacy setting — never on a standing "go ahead." Per Katie's
   existing HQ pattern (`~/katie-hq/shared/RUN_CLOSEOUT.md`), that approval is captured as
   a to-do on the Katie HQ dashboard (https://claude.ai/artifact/KPm8DRRk9RrVT9JH3YtcQL,
   `ArtifactData` collection `todos`, project id `youtube`) with `ask: "approve"` — her
   Approve tap there (collection `approvals`, doc id = the to-do id, `byOwner: true`,
   `text` unchanged) is the "yes," not a chat reply. See "Approval flow" below.
2. **Made-for-kids declaration must be accurate per channel, not defaulted.**
   - Forgotten & Found → `selfDeclaredMadeForKids: "no"` (general-audience content).
   - Sleepy Meadow Stories → `selfDeclaredMadeForKids: "yes"` (genuinely children's
     content — misdeclaring this is a real FTC/COPPA compliance risk, not a style choice).
3. **Every video description includes an AI-disclosure line.** Something like "This
   video uses AI narration and AI-generated illustrations." Non-negotiable per both
   channels' identity (set in Idea 8/9) and YouTube's synthetic-media disclosure
   expectations.
4. **No copyrighted or trademarked characters/IP, ever.** Original characters and
   original research only. (This is *why* the channel pivoted away from stitched TV-show
   compilations — see the Playbook doc for the full reasoning.)
5. **No credentialed-advice framing.** Nothing presented as medical, legal, or financial
   advice — this is what makes AI-narrated content eligible for monetization under
   YouTube's policy in the first place.
6. **Every factual/history video cites its sources** in the description (see Bell Witch
   example under `channels/forgotten-and-found/scripts/`).
7. **Never commit secrets to this repo.** The real `POSTIZ_API_KEY` lives only in
   `~/katie-hq/shared/.env` on Katie's Mac and is never duplicated here. This repo's
   `postiz_channels.json` reference only contains channel/project IDs, which are not
   secret.
8. **Posting is channel-scoped.** This project posts only to the channels listed for
   `forgotten-and-found` in `~/katie-hq/shared/postiz_channels.json` (currently the
   "Katie Tuell" YouTube channel, integration id `cmvy6plen09q6nk0750rg2fha`). Don't add
   channels to that file without Katie naming them.

## Automation (2026-11-09)

Publishing moved to GitHub Actions + direct YouTube API. Routine: produce, commit the payload **and its idea card** to `main` (the publisher reads both from there),
commit `video.mp4` **and `thumbnail.jpg`** to `staged/post-<channel>-<NN>/` in the PRIVATE repo `youtube-automation-media` (never a public repo; a long video with no thumbnail is refused), run `gh workflow run publish.yml -f
post=<payload> -f tag=<tag>`. Katie's approval is the `publish-approval` environment
review on GitHub, not a dashboard tap. Never run `--yes` or publish any other way. See
`docs/AUTOMATION.md`. Setup is done (checked 2026-12-30), so the Postiz/dashboard sections below (pipeline
steps 5-6, "Approval flow", the two "Known limitation" sections) are legacy, kept for history.

## Cadence target

**2 new videos a week per channel, public — 4 total across Forgotten & Found and
Sleepy Meadow combined.** Confirmed by Katie on Nov 1, 2026 (originally stated as "3 a
week" and clarified to 2 each). This roughly doubles the per-channel production load
compared to the earlier "3 combined" draft — worth watching that Piper/Canva/ffmpeg
generation time still comfortably supports 2/week per channel before pushing further.

- **Floor:** never drop below 1/week per active channel — research (vidIQ, 10M+ channel
  study) shows under-1/month channels barely grow at all, while ~weekly is the first
  tier with real traction. 2/week is comfortably above this floor for both channels.
- **Timing:** publish weekday afternoons, 2–4 PM Eastern, Wednesday performs best for
  long-form. Publish 1–2 hours before the actual audience peak so YouTube can index
  first. (Matters more once a channel is past ~10K subs — below that, consistency beats
  precision.)
- **Suggested slot pattern at 2/week per channel:** each channel posts afternoons on
  two of Mon / Wed / Fri, staggered so Forgotten & Found and Sleepy Meadow don't both
  land the same day — e.g. Forgotten & Found on Mon/Thu, Sleepy Meadow on Tue/Fri —
  which also spreads production load across the week instead of batching 4 videos into
  2 days.

## Production pipeline (per video)

(Steps 1 to 4 rewritten 2026-12-23 with Katie's yes. Why: `research/2026-12-23-breakout-research.md`.)

**Start at the idea (added 2026-12-31). No tag, no build.**
- Before writing anything, read the channel's sheet: `docs/BUILD-TO-PASS-FF.md`, `-SM.md` or `-SHORT.md`. This file wins if they differ.
- Take the idea from the fix list (`docs/FIX-LIST.md`), then `docs/IDEAS.md`: follow-ups to our best videos first, then
  Katie's ideas, then research. Fill in an idea card (`docs/idea-card.example.json`), save it as
  `channels/<channel>/scripts/<NN>-<slug>-idea.json` and run `python3 pipeline/preflight.py idea <card>`. Fix it or pick
  another idea until it says OK. A video from `ready/` gets a card first too. A Short's card goes in `shorts/`.
- **The publisher refuses any video with no idea card that passes** (Katie, 2026-12-31). The card needs the payload's number,
  the same channel and format, and the exact title being published. If the title changes, update the card and check it again.
  Never fill in a card just to get past the block: no real proof means another idea.
- **First run of each week:** look in the session handoff, `docs/CHECKLIST.md` and `docs/IDEAS.md` for new ideas from
  Katie and give each a next step. Add 2 or more fresh research ideas with numbers to `docs/IDEAS.md`. Read the NEWEST
  file in `research/`, not a fixed name.
- **Check date:** on the first run on or after 2027-01-28, work out the middle 7-day view count of the long videos
  published since 2027-01-04, per channel, from the git history of `data/youtube-analytics.json`. Before: F&F 1, Sleepy
  Meadow 0. It worked if F&F is 25 or more AND Sleepy Meadow is 10 or more. If not, say plainly in the log and in one
  dashboard to-do that the fixes did not work and we change course.

**Reviewer trial (Katie's yes, 2026-12-31; last day 2027-01-28).** One fresh reviewer checks every new video twice.
- **When:** (1) the idea, after `preflight.py idea` says OK and before any narration or picture. (2) The finished video, after
  `preflight.py final` and before the publish dispatch. A finished video from step 0 gets check 2 only.
- **How:** one helper of type `Explore` (it can't edit or write files), model `sonnet`, one at a time, in the
  foreground. Its whole prompt is `docs/REVIEWER-PROMPT.md`, filled in. It is the ONLY helper a run may ever start,
  and only for this. Put what it needs in one new folder outside the repo: the idea card without its `stop` line,
  title, description, script and sources (leave out any status line or our own numbers other than the card's proof);
  for a finished video also the thumbnail, a 168 px wide copy of it, the made-for-kids setting, the `preflight.py
  video` output, and frame sheets of the whole video: `ffmpeg -i video.mp4 -vf "fps=1/10,scale=480:-2,tile=4x4"
  sheet-%02d.jpg`. Tell it only the folder, the stage and which rules file to use (`docs/REVIEWER-FF.md` or
  `docs/REVIEWER-SM.md`). Never tell it view counts, an earlier score, or what you hope for.
- **What decides:** STOP is YES and no automatic fail = go on. The score is only written down.
- **If it fails:** fix what it names, then ONE more check by a new reviewer. Idea fails twice: set it aside and take the next
  idea. Finished video fails twice: don't send it. Stage it, mark its row HELD in `docs/FIX-LIST.md` and add one dashboard
  to-do with the reason, for Katie to decide. A HELD video is not "a finished video" for step 0 until it is fixed or
  Katie says send it.
- **Write down every check** as it came back, one row in `docs/REVIEW-LOG.md`. Never change or drop a row.
- **If the helper can't start,** write "no reviewer" in that log and in your final message, and carry on without it. Don't
  review your own work instead, and don't start a reviewer another way.
- **From 2027-01-29** stop using it unless Katie has said to keep it. The run that does the check date above also compares
  this log with 7-day views, and says in the same to-do whether the tap answer or the score matched what people watched.

0. **Look for finished work first (added 2026-12-30).** In this order, for today's channel only:
   - **Today's video already sent (added 2026-12-31).** Run `gh run list --workflow publish.yml --limit 5`. If a publish run
     for this channel's newest payload was started today (Eastern time), whether waiting for Katie or finished, today's video
     is done: don't make another, don't dispatch again, spend no credits. Do steps 1 and 1.5 and `preflight.py net`, log it, end.
   - **Fix list (Katie, 2026-12-31: "Have the weekly social runs on our schedule fix the content for the following week on
     our list").** If `docs/FIX-LIST.md` exists, read its OPEN rows for this channel. A row for the finished video or ready
     script you are about to use: make that fix first. On the channel's first run of the week, also fix on paper (title,
     description, thumbnail idea, script) the rows for videos due by the end of next week. Later rows wait. Set each row to
     FIXED (date, file), SWAPPED, DROPPED, HELD (why) or OPEN (why); never delete one. Same rules and checks as any video, no extra
     credits. A live video, or one waiting for Katie's approval, is never changed here: put the suggestion in the log.
   - **A finished video.** `posts/` has a payload with no `.result.json`, its video is in the media repo at
     `staged/post-<channel>-<NN>/`, and no publish run was started for it. That is today's video. Don't make another.
     Run `preflight.py video`, `preflight.py thumb` and `python3 -m automation.publish check`, look at frames from
     start to end, then go straight to the publish dispatch (routine step 4).
   - **A ready script.** `channels/<channel>/ready/<NN>-<slug>/` holds a researched script (`vo.txt`), its notes and
     often a shot list. Use the lowest number, follow its `README.md`, and move the folder's script into `scripts/`
     when the video is staged. A topic in `ready/` is taken: don't use it for anything else.
     If the fix list says SWAP for that script, leave it in `ready/` and build what the row names instead.
   - Neither: start at step 1.
   Then run `python3 pipeline/preflight.py net` and put its output in the log. Cloud runs have been refused by
   Hugging Face, Canva and cloudfront.net. If "Higgsfield picture files" is blocked, **don't spend credits**: a picture
   that can't be downloaded is wasted. If it says ok, still make and download ONE picture before making the rest.
1. **Research + script.** History videos (Forgotten & Found) cite every source at the bottom. Kids
   videos (Sleepy Meadow) keep a consistent original-character model described explicitly.
   **Research comes first (Katie, 2026-12-09, HQ-045), before drafting:** look at small, new
   channels in the niche that recently got far more views than their size, not at marketing blogs.
   Use yt-dlp search, not WebSearch:
   `yt-dlp --flat-playlist --no-warnings --playlist-items 1-15 --print "%(view_count)s | %(duration_string)s | %(channel)s | %(title)s" "https://www.youtube.com/results?search_query=<terms>"`.
   Read a winner's transcript with the `watch` / `video-link-watch` skill when it opens. If YouTube
   refuses, don't work around it: use the research file, and say so in the log.
   Copy the pattern, never the words: new hook, own facts, better story. Never invent a view count.
   **Goal and rule check (Katie, 2026-12-31: "our rules need to be able to match what the market research does"),
   on the first run of each week.** Goal: people who keep watching and subscribe. Write one line from
   `data/youtube-analytics.json`: views > watch time > subscribers, this week and last ("no data" where missing).
   Then compare what is working (3 or more videos from 2 or more unrelated channels, each at least 2 times that
   channel's usual views, last 60 days, or 3 or more of our own) with this file's packaging, length and script rules.
   Log each mismatch in `research/RULE-CHECK.md`: date | the rule, quoted | links and numbers | new wording.
   Never change the rule yourself. Strong proof = ONE dashboard to-do for the whole list, project `youtube`, for
   Katie's yes. Facts, sources, AI labels, made-for-kids rules and her approval before publishing never change this way.
   After a long video is made, cut it into Shorts / TikTok / Reels clips that point back to it.
   (Higgsfield is explicitly excluded from this step.)
   - **Forgotten & Found:** follow `docs/FF_SCRIPT_TEMPLATE.md` for every script. 8 to 14 minutes,
     about 1,250 to 2,150 words, only as long as the story keeps opening new questions (Katie, 2026-12-31;
     it replaces the "8 to 9" in the routine prompt). No "By the end of this video" block. One comment question near the middle.
   - **Sleepy Meadow:** 8 to 13 minutes. Don't start every title with "The Bunny Who…": change the
     animal, what they want, and the season. Original characters only.
   - **Sleepy Meadow, once a month:** one long, low-stimulation compilation joined from finished
     stories, 25 to 60 minutes. It takes the place of that channel's video on the first Friday of the
     month, once enough finished stories pass today's picture and sound checks. Leave out stories
     01-03 (old Pip design) and any story made from preview-size pictures. YouTube only takes videos
     over 15 minutes from a phone-verified channel, and the 95 MB staging limit still applies.
     Join the finished files with ffmpeg, then run `preflight.py video` and `preflight.py thumb`.
2. **Narration — free, offline, no API cost.** Piper TTS, installed via
   `pip install piper-tts`. Voice models already set up:
   - Forgotten & Found → `en_US-joe-medium` at `--speed 1.0` (male narrator; Katie picked it 2026-12-31).
     Never `lessac` again: its license is research-only
   - Sleepy Meadow → `en_US-kristin-medium`, usual pace (female narrator, public domain; Katie picked it 2026-12-31).
     Kristin slurs "Oona": pass `--say` with `{"Oona": "Oohna"}` (see `ready/16-first-snow/say.json`).
     Don't use `amy` for new videos: its license can't be confirmed
   Voice models download once from Hugging Face (`rhasspy/piper-voices`) — see
   `pipeline/setup_tts_voices.sh` (cloud runs copy them from the private media repo). Generate with `pipeline/generate_narration.py ... --timings timings.json`.
   **Then measure it before making a single picture:**
   `python3 pipeline/preflight.py length <channel> timings.json`. Too short means add story to the
   script and run it again. Never stretch it with silence or slower speech.
   Joe can blur "ship" into a swear word (heard twice in F&F 18): don't write "ship's" or end a phrase on "ship";
   say "her" or "vessel". Respell foreign names with `--say`.
   (Narration stays on Piper always: Katie decided Nov 1, 2026 not to pay for speech.)
3. **Visuals: at least 1280 px of real picture across the frame.** Smaller ones are allowed only as a
   small inset. `preflight.py shots` checks this.
   - **Don't use Canva `generate-image` as the main source.** Here it only returns 112 to 198 px
     previews, which is why the old videos look blurry.
   - **Forgotten & Found:** real public-domain photos, maps and documents first (Library of Congress,
     Internet Archive book plates, Wikimedia Commons, National Archives). Check the rights line on
     each one and list it in the description. `pipeline/make_map.py` draws maps from free Natural
     Earth data. AI pictures only where no photo exists, always labeled "AI illustration" on screen.
   - **Sleepy Meadow, and gaps in F&F: Higgsfield image models, at 2K** (Katie, 2026-12-30: Higgsfield
     replaces Runway; wherever this file or the routine prompt says Runway for pictures, use Higgsfield).
     This project's share is 150 credits a month (`youtube` in `~/katie-hq/shared/HIGGSFIELD_CREDIT_SPLIT.md`).
     Check the balance and the cost before each batch. One 2K picture can carry two or three shots with
     different crops. On Katie's Mac, run `higgsfield_credits.py can` before and `log` after. In a cloud run,
     write the credits used in the log. When the share or balance can't cover a video, or the Higgsfield
     tools aren't available, stop and tell Katie. Never buy more.
   - For any recurring character (e.g. Pip the bunny), make one reference picture first and pass it on
     every later picture of that character. Look at every AI picture before using it.
   - Higgsfield is not used for narration.
4. **Assembly — local, no cost: a shot list with its own timing.** `pipeline/assemble_shots.py SHOTS.json video.mp4`
   changes each picture on the word it belongs to, adds the on-screen words, and mixes quiet music from
   `pipeline/make_score.py` (made in code, no license needed; new seed for every video). The format is
   explained at the top of `pipeline/shotlist.py`. Needs `pip install pillow numpy` and ffmpeg. A full
   render takes several minutes, so run it in the background.
   `pipeline/assemble_video.sh` (every picture held equally long) is the old way: don't use it.

   | | Forgotten & Found | Sleepy Meadow |
   |---|---|---|
   | New picture | after the first 30 s, every 10 s or less on average; none over 20 s (Katie, 2026-12-31) | every 10 to 15 s, gentle movement (our judgment, not measured) |
   | First 30 seconds | 8 pictures or more | 2 or more |
   | On-screen words | names, dates, numbers; 4 words or fewer | rare and soft; 4 words or fewer |
   | Music | quiet; at the turning point the voice stops and low music or wind carries on. Never silent | `lullaby` mood, very quiet |

   Before staging, run `python3 pipeline/preflight.py final SHOTS.json video.mp4 thumbnail.jpg`, fix
   everything it prints, then watch the finished video from start to end.
5. **Upload + preview — Postiz, via the shared script.**
   ```
   python3 ~/katie-hq/shared/postiz.py upload --project forgotten-and-found FILE.mp4
   python3 ~/katie-hq/shared/postiz.py post --project forgotten-and-found payload.json
   ```
   without `--yes` first — this only previews, nothing is sent.
6. **Publish** — only after Katie's Approve tap on the dashboard to-do for that exact
   video (see "Approval flow" below) — never from a chat "go ahead" and never from a
   standing instruction.

## Approval flow (Katie HQ dashboard)

Katie's existing cross-project pattern (`~/katie-hq/shared/RUN_CLOSEOUT.md`) is how every
automated run gets her yes, and this project uses it instead of a chat-only approval:

1. After producing a preview (step 5 above), add ONE to-do via `ArtifactData` `batch`
   (op `set`) to collection `todos` on the dashboard
   (`https://claude.ai/artifact/KPm8DRRk9RrVT9JH3YtcQL`), doc_id
   `r<YYYYMMDD>-youtube-production-01` (increment the suffix if more than one that day):
   ```json
   {
     "project": "youtube",
     "projectName": "YouTube Automation",
     "text": "Approve posting \"<title>\" (<channel>, public) to the Katie Tuell YouTube channel",
     "ask": "approve",
     "done": false,
     "createdAt": "<ISO now>",
     "source": "youtube-production",
     "sourceName": "YouTube automation routine",
     "prompt": "Work in the youtube-automation- repo (katherineparks141-eng/youtube-automation-). Read channels/<channel>/posts/<NN>-payload.json and the matching script. The preview is already uploaded to Postiz. Run `python3 ~/katie-hq/shared/postiz.py post --project forgotten-and-found payload.json --yes` to publish it, then confirm it posted and update the to-do. End with /wrap."
   }
   ```
   `text` must name the exact title, channel, and "public" — that exact wording is what
   her Approve tap counts as a yes for.
2. **Every new routine firing starts by checking for a pending approval from last time**,
   per `RUN_CLOSEOUT.md` step 3b: `list`/`query` the `todos` collection for open
   (`done: false`) docs with `source: "youtube-production"`, then read the matching
   `approvals/<same doc id>` doc. If `byOwner: true` and `text` matches exactly with no
   `handledAt` yet: that is Katie's yes — run the `--yes` publish now, then `update` the
   approval with `handledAt` + one-line `result`, and tick the to-do `done: true`. If the
   approval doc doesn't exist yet or has no tap, leave it — don't publish, don't nag, just
   move on to producing the next video.
3. Never publish a video whose to-do Katie hasn't tapped Approve on. Never mark a to-do
   done without having actually published (or, if the attempt failed, without saying so
   in `result`).

## Analytics report (views, followers, spend, profit)

Katie asked for this to live on the Katie HQ dashboard (Nov 1, 2026), not in a separate
report. It's read-only reporting — no approval needed to refresh it.

- **Numbers:** `ArtifactData` `get`, collection `dashboard`, doc_id `youtube-analytics`,
  on https://claude.ai/artifact/KPm8DRRk9RrVT9JH3YtcQL. Fields: `views` (sum of per-post
  views), `subscribersNetChange` (gained − lost; Postiz has no absolute subscriber-count
  endpoint — check YouTube Studio for the real total), `spendUsd`, `revenueUsd`,
  `profitUsd`, `monetized`, `perVideo[]` (title/channel/postId/views/likes/comments).
- **Source of the numbers:**
  - Per-video views/likes/comments: `python3 ~/katie-hq/shared/postiz.py analytics --post <postId> --days 30` (one call per published video; postIds are in each channel's `posts/*.json` after publish).
  - Channel-level (minutes watched, subscribers gained/lost, average view %):
    `python3 ~/katie-hq/shared/postiz.py analytics --integration cmvy6plen09q6nk0750rg2fha --days 30`.
  - Spend: $0 extra as long as the pipeline stays on free Piper + ffmpeg + this project's share of the
    Higgsfield plan Katie already pays for (log the credits used). If that ever changes (a paid plan, a
    credit purchase), log the real dollar amount here — never guess.
  - Revenue/profit: $0 until the channel is monetized (YouTube Partner Program: 1,000
    subscribers + 4,000 public watch hours, or the Shorts equivalent, in the trailing 12
    months). Once monetized, pull AdSense revenue the same way other revenue numbers get
    confirmed elsewhere in Katie HQ — never estimate it.
- **Refresh:** every scheduled production run (`STEP 1.5` in the routine) re-pulls these
  numbers and `update`s the `youtube-analytics` doc, then updates the one-line `line`
  field on the `youtube` project card in `dashboard/current`.projects[] (so it shows on
  the main Projects tab without needing a separate report) and mirrors the same two
  writes into `~/katie-hq/shared/dashboard.json`.

## Packaging rules (titles, thumbnails, hashtags, tags, captions)

- **The publisher does NOT set an end screen** (Ada, Ross Sea, the balloon and Flannan got theirs by hand in Studio, 2026-12-31). The description link and the spoken
  pointer have to do the job. Link the best-fitting GOOD video, never one with known errors (Flannan Isles, YT-009).
- **Every long video needs its own thumbnail file** (`thumbnail.jpg`, 1280x720, JPG or PNG, under
  2 MB). It is staged next to `video.mp4`; the publisher uploads it and refuses a long video without it.
- **Thumbnail:** one clear subject, 4 words or fewer, readable at phone size (shrink it to 168 px wide
  and look). It never repeats the title: the thumbnail carries the feeling, the title carries the facts.
  (Sleepy Meadow has its own rule below.)
- **Forgotten & Found titles:** people + a number + an outcome you need explained, with the name
  someone would search for, 100 characters or fewer, the hook inside the first 60 (Katie,
  2026-12-31; it replaces the "70" in the routine prompt). Not the topic
  name first with a colon.
- **Sleepy Meadow titles:** not always "The Bunny Who…". Name the animal, the want or the season.
- **Keep a consistent visual template per channel** (palette, art style, character
  model) so returning viewers recognize the video in-feed before reading anything.
- **Sleepy Meadow thumbnails: one big face with a clear, gentle feeling (worried, sleepy, hopeful), plus the story's name
  in up to 5 words** (Katie, 2026-12-31; it replaces "one calm character" in the routine prompt). The name may repeat
  the title. No terror, no shocked faces, no
  arrows. Research on kids-channel trust signals shows exaggerated/clickbait thumbnails on children's
  content actively *hurt* recommendations — the opposite of adult-niche advice.
- **Hashtags:** 3–5 in the description (one in the first 100 characters), 1–2 max in
  the title if any. Hard ceiling of 15 — YouTube may ignore all hashtags on a video past
  that. Never reuse an identical hashtag set video-to-video (reads as spam); keep 1–2
  branded hashtags constant (e.g. `#ForgottenAndFound`) and vary the rest per topic.
- **Tags box (hidden, 500-char limit):** long-tail and commonly-misspelled variants of
  the visible hashtags/keywords.
- **Captions:** auto-generate and leave on — most watch time is mobile, captions matter
  for accessibility and retention.
- **End screens / series pointer:** every video's closing line and description link should point
  at the next video in its content pillar, to build session-watching. End screens are added by hand in Studio, on
  Forgotten & Found only: YouTube turns them off on made-for-kids videos (already built into
  both channels' narrative structures).
- **Playlists per content pillar** once there are 3+ videos in a pillar (Forgotten &
  Found: UU / LP / FH / SB from Idea 8; Sleepy Meadow: by theme once it has more than one
  story family).

## Promotion

- A/B test thumbnails: if CTR falls below the channel's own rolling average after
  24–48 hours, swap it — YouTube allows thumbnail changes any time.
- Avoid anything that reads as mass-templated — YouTube's "inauthentic content" policy
  specifically targets template-only, no-human-judgment output. Keep genuine variation
  in angle, pacing, and visuals between videos even within the same format.
- Track traffic source breakdown (Studio → Reach tab) per video; tune packaging to
  whichever surface (Browse/Suggested vs. Search) is actually driving each video's views.
- Weekly/monthly review cadence already defined in Idea 7 of the Playbook doc — run it
  against these new videos too, not just as a one-off audit.

## Known limitation: scheduled runs can't actually execute `--yes`

Discovered 2026-11-03. The scheduled task (`trig_01Cqhoxe6NxbohqsMRQrPLgb`,
`permission_mode: "auto"`) already has automatic tool approval — but when a
run tried to execute `postiz.py post ... --yes` for a video Katie had already
approved on the dashboard (via the documented approval flow in this file), it
was blocked by a *separate* environment-level guardrail: "Permission for this
action was denied by the Claude Code auto mode classifier. Reason: [Create
Public Surface]." This is not the same thing as the trigger's own
`permission_mode` — a scheduled task set to `auto` still hits this block, so
raising/changing the trigger's approval setting does not fix it on its own.

Practical effect: STEP 1 of the routine (publishing a prior approval) can
build the to-do, read Katie's Approve tap, and confirm it's genuine — but it
cannot actually run the `--yes` command. It should stop there and report
clearly that a valid approval is waiting but could not be executed, so Katie
can run the `postiz.py post ... --yes` command herself (she can copy it
directly from the to-do's `prompt` field). Do not try to route around this by
using a different tool, a different session type, or a workaround shell
trick — it's a deliberate guardrail against autonomous sessions taking
irreversible public-facing actions unattended, and routing around it defeats
the point of hard rule 1 (never publish without Katie's actual yes being
*executed* by someone who can be held to it).

Open question for Katie: is there a way to configure this specific scheduled
task (or a dedicated "publish-only" task) so that it CAN execute an already
Katie-approved `--yes` publish unattended, without weakening the guardrail
for anything else? This needs investigating with Anthropic's scheduled-task /
Cowork documentation — not guessed at. Until resolved, every publish needs a
human to run the final `--yes` command by hand, even when the Katie HQ
dashboard approval flow already captured a genuine, verifiable yes.

**Research findings (2026-11-03):** This is Claude Code's "auto mode"
classifier — a model that reviews actions that would otherwise prompt for
approval, even when a scheduled task's `permission_mode` is `"auto"` (which
only skips the *human-in-the-loop prompt*, not the classifier itself). The
classifier returns a bracketed rule name on denial (`[Create Public
Surface]` here; official docs mention `[Data Exfiltration]` as another
example) — "Create Public Surface" itself isn't named in the public docs we
could reach, so its exact scope is inferred from the denial message, not
confirmed. What IS documented:
  - An **org admin** can disable auto mode entirely for the organization via
    managed settings (`permissions.disableAutoMode: "disable"`) — this
    would make every action in every scheduled run require a real human
    approval, which is the opposite of what we want here.
  - A **user-level** `~/.claude/settings.json` can set `autoMode.allow` /
    `autoMode.environment` entries to mark specific repos/services as
    trusted, and `permissions.allow` rules can explicitly allow a specific
    command. **Unverified**: whether a `permissions.allow` rule for the
    exact `postiz.py ... --yes` command actually overrides this specific
    classifier category, since "Create Public Surface" looks like a
    content-level judgment (publishing something public) rather than a
    path/command-level permission the usual allow-list mechanism targets.
  - No config was found that targets "Create Public Surface" by name
    specifically, or that would let a *cloud scheduled task* (as opposed to
    a local CLI session) carry a custom settings.json at all — scheduled
    cloud runs may not read `~/.claude/settings.json` on Katie's Mac the
    way a local session would.
  - The honest conclusion: there is no confirmed, documented way to make an
    unattended scheduled run actually execute a real `--yes` publish. The
    safest reading is that this is a deliberate, largely non-configurable
    guardrail against autonomous agents taking irreversible public-facing
    actions unattended — which is actually in line with hard rule 1's
    intent, just enforced one layer deeper (at the harness level) than the
    Katie HQ dashboard approval flow this project built.

**Until/unless this changes:** keep STEP 1 of the routine exactly as
written — verify the approval is genuine, but stop short of running
`--yes`, and report the ready-to-run command so Katie can paste it into her
own terminal (as she's done in practice on 2026-11-03). Don't attempt
workarounds (different tool, different session type, shell tricks) to route
around the classifier; that defeats its purpose.

## Known limitation: `device_commit_files` can fail independently of the publish guardrail

Discovered 2026-11-06. During a scheduled run, after fully producing a Sleepy
Meadow video (script, Canva illustrations, Piper narration, ffmpeg assembly,
thumbnail) in the cloud session, every attempt to stage the finished files onto
Katie's Mac via `device_commit_files` (needed before `postiz.py upload` can run,
since Postiz and its API key only exist on her Mac) failed with `wall-clock
timeout` — 6 attempts over about 5 minutes, including a trivial 1-line test
file written to a folder that already existed. `device_bash` (running shell
commands on the same Mac over the same bridge) worked correctly the entire
time, which rules out the bridge being down generally — this looks like a
narrower fault in the file-commit relay specifically.

This is a different failure from the documented auto-mode classifier block
above: that one stops the `--yes` publish step itself; this one stops *staging
a preview* well before any publish step is reached, so hard rule 1 was never
even in play that run. Practical effect: STEP 3 of the routine can fully
produce a video but cannot always get it onto Katie's Mac for the Postiz
preview, and per the same "don't route around a guardrail/tool failure"
principle as above, a run that hits this should stop, not try an alternate
transfer path (base64 over `device_bash`, re-encoding, etc.), and should
clearly log in the channel's `pending-approval.md` that production finished
but staging failed, with no dashboard to-do created (there's nothing real yet
to approve). The rendered video/images/narration are not committed to the repo
(gitignored by design) and are only reliably recoverable within the session
that made them — if the bridge comes back before that session ends, it's
worth retrying `device_commit_files` on the same files before giving up.

Open question for Katie: was this a one-off (Wi-Fi hiccup, Mac asleep, app
backgrounded) or a sign `device_commit_files` needs a longer timeout / retry
logic for larger files specifically? Worth a quick recheck next time a run
hits this before assuming it's systemic.

## Open items / needs Katie's call

The full list, with IDs and status, is `docs/CHECKLIST.md`.

- **2026-12-30 facts:** the channel is phone-verified (YT-001). The narrator is now `joe`; the old
  `lessac` voice was research-only (YT-002). Sleepy Meadow uses `kristin` since 12/31 (YT-017). Runway is no longer used; pictures come from Higgsfield (YT-003).

- **One YouTube channel is currently carrying both concepts** ("Katie Tuell" channel).
  Posting folklore/history and toddler bedtime stories to the same channel works for
  this early test phase, but before scaling to 3x/week long-term, consider whether
  Sleepy Meadow should move to its own branded channel — mixing audiences can hurt both
  channels' recommendation targeting.
- **Flipping an already-published video's privacy (private → public)** has no
  documented safe API path through Postiz — do it manually in YouTube Studio
  (Content → privacy dropdown). Don't guess at the API here; a wrong call risks
  duplicate-posting to a live channel.
- **Replaced Dec 30, 2026: Katie now pays for Higgsfield, not Runway (see pipeline step 3).** Old note:
  **Higgsfield vs. Runway (decided Nov 1, 2026):** Katie was weighing whether to keep
  paying for Runway vs. Higgsfield and use only one. Neither can generate speech or video
  without a paid-plan upgrade (both checked on free-tier connections), so narration stays
  on Piper regardless. For images, Higgsfield's model is fully plan-gated on the free
  tier (unusable), while Runway's image models work on its free tier right now with
  ~530 leftover credits. **Decision: drop Higgsfield, use Canva (primary) + Runway
  (secondary, spend down the leftover credits) for visuals.** Revisit if Runway's free
  tier changes or the credits run out. **Updated 2026-12-23 (Katie's yes):** Canva is no longer the
  main source because it only returns preview-size pictures here. See pipeline step 3.
- **Custom thumbnails and videos over 15 minutes need a phone-verified channel**
  (youtube.com/verify). "Katie Tuell" was verified on 2026-12-30. If a
  thumbnail still fails, the video goes live anyway and the publish workflow opens a GitHub issue.
