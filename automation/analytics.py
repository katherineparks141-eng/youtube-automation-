#!/usr/bin/env python3
"""Pull real stats for every published video into data/youtube-analytics.json. Never estimates."""
import json
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

from automation import youtube

ROOT = Path(__file__).resolve().parent.parent


def published(root=ROOT):
    """Every video we know is live: long videos, Shorts, and the few from before result files."""
    out, seen = [], set()
    older = root / "data" / "older-videos.json"
    rows = [(r, "long") for r in json.loads(older.read_text())["videos"]] if older.exists() else []
    for folder, kind in (("posts", "long"), ("shorts", "short")):
        rows += [(json.loads(f.read_text()), kind) for f in sorted(root.glob(f"channels/*/{folder}/*.result.json"))]
    for r, kind in rows:
        if r.get("videoId") and r["videoId"] not in seen:
            seen.add(r["videoId"])
            out.append({**r, "format": kind})
    return out


def _get(path, params, token):
    req = urllib.request.Request(f"https://www.googleapis.com/youtube/v3/{path}?{urllib.parse.urlencode(params)}",
                                 headers={"Authorization": f"Bearer {token}"})
    _, _, body = youtube._call(req)
    return json.loads(body)


def watch_time(ids, token, call=youtube._call):
    """{videoId: minutes, average seconds, average percent watched}. {} until the sign-in includes yt-analytics.readonly."""
    out = {}
    for i in range(0, len(ids), 200):
        params = {"ids": "channel==MINE", "startDate": "2026-10-01",
                  "endDate": datetime.now(timezone.utc).date().isoformat(), "dimensions": "video",
                  "metrics": "estimatedMinutesWatched,averageViewDuration,averageViewPercentage",
                  "filters": "video==" + ",".join(ids[i:i + 200]), "sort": "-estimatedMinutesWatched", "maxResults": 200}
        req = urllib.request.Request("https://youtubeanalytics.googleapis.com/v2/reports?" + urllib.parse.urlencode(params),
                                     headers={"Authorization": f"Bearer {token}"})
        try:
            body = json.loads(call(req)[2])
        except youtube.YouTubeError as e:
            print(f"no watch time: {e}")
            return {}
        cols = [c["name"] for c in body["columnHeaders"]]
        out.update({row[0]: dict(zip(cols[1:], row[1:])) for row in body.get("rows", [])})
    return out


def build(videos, video_stats, channel, watched=None):
    per = []
    for v in videos:
        s, w = video_stats.get(v["videoId"]), (watched or {}).get(v["videoId"], {})
        per.append({"title": v["title"], "channel": v["channel"], "videoId": v["videoId"],
                    "privacy": v["privacy"], "format": v.get("format", "long"),
                    "views": int(s["viewCount"]) if s else None,
                    "likes": int(s["likeCount"]) if s and "likeCount" in s else None,
                    "comments": int(s["commentCount"]) if s and "commentCount" in s else None,
                    "minutesWatched": w.get("estimatedMinutesWatched"),
                    "avgViewSeconds": w.get("averageViewDuration"),
                    "avgViewPercent": w.get("averageViewPercentage")})
    cs = channel or {}
    return {"lastRefreshed": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "channel": {"subscribers": None if cs.get("hiddenSubscriberCount") or "subscriberCount" not in cs else int(cs["subscriberCount"]),
                        "totalViews": int(cs["viewCount"]) if "viewCount" in cs else None,
                        "videoCount": int(cs["videoCount"]) if "videoCount" in cs else None},
            "perVideo": per,
            "spendUsd": 0, "revenueUsd": 0, "monetized": False,
            "note": "null = no data. Spend/revenue are not measured here."}


def main():
    vids = published()
    token = youtube.access_token()
    stats = {}
    for i in range(0, len(vids), 50):
        chunk = [v["videoId"] for v in vids[i:i + 50]]
        for it in _get("videos", {"part": "statistics", "id": ",".join(chunk)}, token).get("items", []):
            stats[it["id"]] = it["statistics"]
    ch = _get("channels", {"part": "statistics", "mine": "true"}, token).get("items", [])
    data = build(vids, stats, ch[0]["statistics"] if ch else None,
                 watch_time([v["videoId"] for v in vids], token))
    out = ROOT / "data" / "youtube-analytics.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(data, indent=2) + "\n")
    print(f"wrote {out} ({len(vids)} videos)")


if __name__ == "__main__":
    sys.exit(main())
