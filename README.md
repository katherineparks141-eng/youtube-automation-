# YouTube Automation

Fully-automated, zero-filming YouTube production for Katie's two test channels:
**Forgotten & Found** (history/folklore) and **Sleepy Meadow Stories** (kids' bedtime
stories).

**Start here → [CLAUDE.md](./CLAUDE.md)** — the operating rules every session follows:
hard rules (approval gating, compliance, no copyrighted IP), cadence target, the full
production pipeline (script → free narration → public-domain and Higgsfield pictures → ffmpeg shot list →
approval-gated publish on GitHub), and packaging/promotion guidance.

Full strategy and research lives in the "Business Ideas Playbook" Claude Doc (Ideas 8
and 9): https://claude.ai/artifact/fb773ed3-b385-41b6-8489-a1b4d5704920

## Layout

- `CLAUDE.md` — operating rules (read this first)
- `pipeline/` — reusable scripts (TTS voice setup, narration, shot list, music, maps, preflight checks)
- `automation/` — publisher and analytics, run by GitHub Actions
- `docs/` — how publishing runs ([AUTOMATION.md](./docs/AUTOMATION.md)), routine prompt, [CHECKLIST.md](./docs/CHECKLIST.md)
- `tests/` — `python3 -m unittest discover -s tests -t .`
- `channels/forgotten-and-found/` — scripts, posted payloads, channel identity notes
- `channels/sleepy-meadow-stories/` — same, for the kids channel
- `research/` — dated research notes (cadence, CTR, hashtags, trends, promotion)

Publishing runs through `.github/workflows/publish.yml`, which waits for Katie's approval on GitHub.
See [docs/AUTOMATION.md](./docs/AUTOMATION.md).
