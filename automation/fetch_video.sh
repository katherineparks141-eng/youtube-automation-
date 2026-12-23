#!/usr/bin/env bash
# Fetch a staged video (and its thumbnail) from the PRIVATE media repo into media/.
# Usage: automation/fetch_video.sh <tag>   (needs GH_TOKEN with read access to the media repo)
# New flow: the routine commits staged/<tag>/video.mp4 and staged/<tag>/thumbnail.jpg
# (cloud sessions can't create releases).
# Old flow: a release <tag> with asset video.mp4. Tried second so older tags still work.
set -euo pipefail
tag="$1"
repo="katherineparks141-eng/youtube-automation-media"
case "$tag" in *[!A-Za-z0-9._-]*|"") echo "bad tag: $tag" >&2; exit 2;; esac
mkdir -p media
if gh api "repos/$repo/contents/staged/$tag/video.mp4" -H "Accept: application/vnd.github.raw" > media/video.mp4 2>/dev/null; then
  echo "Fetched staged/$tag/video.mp4"
else
  rm -f media/video.mp4
  gh release download "$tag" -p video.mp4 -D media --repo "$repo"
  echo "Fetched release $tag"
fi
test -s media/video.mp4
# No thumbnail is not an error here: automation/publish.py refuses a long video without one.
if gh api "repos/$repo/contents/staged/$tag/thumbnail.jpg" -H "Accept: application/vnd.github.raw" > media/thumbnail.jpg 2>/dev/null \
   && test -s media/thumbnail.jpg; then
  echo "Fetched staged/$tag/thumbnail.jpg"
else
  rm -f media/thumbnail.jpg
  echo "No staged/$tag/thumbnail.jpg"
fi
