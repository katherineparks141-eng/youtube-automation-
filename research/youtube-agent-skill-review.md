# Review: youtube-agent-skill (HQ-057), 2026-12-19
Repo reviewed: https://github.com/Jakeschincariol/youtube-agent-skill (MIT, 11 skills, "10.7k stars",
created 2026-09-16). Read through the GitHub API only. **Nothing downloaded or installed.**
(A similarly named repo, `pedrambuilds/youtube-agent-skill`, 12 skills, 25 stars, was not reviewed.)

Safety, all four skills: each is a SKILL.md (instructions) plus one small stdlib-only Python script.
No network calls, no subprocess/exec/eval, no credentials, no writes to media. The scripts read only
the file path you pass them (plus `hooks.json`, which is plain data). Every skill ends "nothing here
publishes". Verdict: **safe to run.** Not reviewed: the other 7 skills (yt-audit, yt-chapters,
yt-comment, yt-plan, yt-seo, yt-shorts, yt-viral incl. `swipe.py`); installing the whole plugin would
add them, so copy only the four folders if Katie says yes.

| Skill | What it does | Useful here? |
|---|---|---|
| yt-script | `hookscore.py` scores a hook 0-100 on 5 regex-based properties (specificity, "you" address, stakes, curiosity, 9-24 words) against 21 hook formulas. SKILL.md tells Claude to write 5 hooks, keep top 2, and read/create `~/.claude/youtube/voice.md` (writes that one file if missing). | Low. Our scripts are already hook-first. Its own docstring admits it barely separates a creator's hits from misses. Its scoring rewards "you" and numbers, so our hook-test line may score low; judge it by views, not by this tool. |
| yt-package | `title.py` lints a title + thumbnail pairing: 60-char desktop cut, 40-char mobile cut, no repeat between title and thumb, max 3 thumb words, 2 all-caps max, wants a number. | Medium. Matches our packaging rules (title and thumbnail must not repeat). Several of our titles run over 60 chars (e.g. Flannan Isles 68), which it would flag. |
| yt-retention | `retention.py` reads a Studio audience-retention CSV: hook leak (first 30 s), top 5 cliffs, middle slide; with an SRT it prints what was said at each cliff. | Medium-high once a video has retention data. Needs a manual Studio CSV export (our `analytics.py` has no retention curve). Imports `../yt-edit/deadair.py`, so keep the folders together. |
| yt-edit | `deadair.py` turns an SRT/VTT/Whisper transcript into a cut list (dead air, filler, repeated takes). Never touches media. | None. We generate narration, so there is no dead air or retakes to cut. |

Recommendation: nothing to install now. If Katie wants one, `yt-retention` + `yt-package` (copy those
two folders plus `yt-edit/deadair.py`). Stars are very high for a 3-month-old repo; treat popularity as
marketing, not proof. Needs Katie's yes before any download or install.
