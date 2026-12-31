# Automation: how it runs now

Implements `REBUILD_SPEC.md` on GitHub Actions + the direct YouTube Data API (no Postiz,
no Mac bridge, no auto-mode classifier at publish time).

**Split of work**
- **Produce** (script, Piper, public-domain photos and Higgsfield images, shot list, ffmpeg): the scheduled Claude routine, per
  `CLAUDE.md`. Higgsfield is an MCP tool, so this step stays in Claude. Output: payload JSON
  committed to `channels/<ch>/posts/`; video and thumbnail committed to the private media repo as
  `staged/post-<channel>-<NN>/video.mp4` and `thumbnail.jpg`.
- **Approve + publish**: `.github/workflows/publish.yml`. Routine dispatches it
  (`gh workflow run publish.yml --ref main -f post=<payload> -f tag=<tag>`; `--ref` is required in cloud sessions). Job 1 prints exactly what
  would go live. Job 2 waits on the `publish-approval` environment (Katie approves in
  GitHub web or mobile), re-checks the content hash, uploads, then re-reads the live video
  to verify title/privacy/made-for-kids.

**Enforced in code** (`automation/rules.py`, tested): made-for-kids per channel, AI
disclosure, sources for history, no credentialed-advice wording, hashtag limits, destination
allow-list. The API call also sets `containsSyntheticMedia`.

**Thumbnails (2026-12-23):** a long video with no `thumbnail.jpg` (1280x720, JPG or PNG, under 2 MB) is
refused in job 1, before Katie is asked. Shorts may skip it. The approval hash covers the picture,
so swapping it after review stops the publish. After the upload the publisher sets it on YouTube. If
YouTube refuses the picture, the video stays live, `<payload>.result.json` says `"thumbnail": "failed: …"`,
and an issue opens. "forbidden" most likely means the channel isn't phone-verified (youtube.com/verify).
Fix it by hand in Studio; never publish the video twice.

**Failure handling** (`automation/youtube.py`): `quotaExceeded` -> exit 75, issue opened, retry
after midnight Pacific. `uploadLimitExceeded` -> human. Rate throttles -> backoff retry.

## One-time setup (done 2026-11-09, kept for reference)
1. Google Cloud: new project, enable YouTube Data API v3, OAuth client, authorize the
   channel once to get a refresh token. File the quota extension audit if usage nears 6
   uploads/day.
2. Run `python3 -m automation.get_refresh_token` (needs YT_CLIENT_ID/YT_CLIENT_SECRET exported); it sets all three repo secrets.
   Watch time (12/30): the daily stats also ask for minutes watched and average percent. That stays `null` until Katie
   enables the YouTube Analytics API in the Google Cloud project and runs this command once more (YT-022).
3. Repo Settings > Environments > new `publish-approval` > Required reviewers = you.
4. Tell the routine to dispatch instead of calling `postiz.py --yes`.

Tests: `python3 -m unittest discover -s tests -t .`

## Approval gate (important)
Required reviewers on environments are not available for private repos on GitHub Free.
Until the `publish-approval` environment really has you as a required reviewer, the publish job
refuses to run (fails closed). Status, checked 2026-12-30: the repo is public, `publish-approval` has
Katie as required reviewer, and repo variable `APPROVAL_GATE_CONFIRMED=true`. If the repo is ever made
private on GitHub Free, required reviewers stop working: set that variable to `false` first.

## Private media
Videos live in the private repo `katherineparks141-eng/youtube-automation-media`
(never this public repo). The publisher reads them with secret `MEDIA_TOKEN`: a fine-grained
personal access token limited to that one repo, permission Contents: read-only. Create it at
github.com/settings/personal-access-tokens/new, then run (it prompts, hidden):
`gh secret set MEDIA_TOKEN --repo katherineparks141-eng/youtube-automation-`
Routine upload: commit `staged/post-<ch>-<NN>/video.mp4` and `thumbnail.jpg` to that repo and push (under 95 MB; GitHub's hard limit is 100 MB).
Cloud routine sessions get HTTP 403 on creating releases, so releases are no longer used for new
videos. `automation/fetch_video.sh` reads the staged file and falls back to a release for old tags.

## How the routine and the code talk
- Routine -> code: commits the payload, uploads `video.mp4` and `thumbnail.jpg` to the private media repo, starts `publish.yml`.
- Code -> routine: `publish.yml` commits `<payload>.result.json` (video id, URL, time) after a verified upload; `analytics.yml` commits `data/youtube-analytics.json` daily (long videos, Shorts, and the older ones listed in `data/older-videos.json`). The routine reads both from the repo. Failures open a GitHub issue.

## Media repo size (plan, 2026-12-30)
`youtube-automation-media` holds about 960 MB (2026-12-31); each F&F video adds up to 95 MB. GitHub advises under 1 GB and strongly advises
under 5 GB. Nothing breaks at 1 GB. Deleting old videos in a commit does not make the repo smaller, because git keeps history.
When it nears 3 GB, or cloning slows the routine down:
1. Copy every `staged/` video to the Mac (`finished/`) and check each file opens. Nothing is deleted.
2. Make a new private repo with only `voices/`, and point `automation/fetch_video.sh`, the media token and the routine at it.
3. Archive the old repo (read-only) instead of deleting it.
Steps 2 and 3 need Katie: a new repo, a token and a routine setting.
