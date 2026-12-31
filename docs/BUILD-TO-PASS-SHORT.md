# Build to pass: Forgotten & Found Short

Every video has ONE job: **REACH** (strangers find us), **TRUST** (they come back) or **ACTION** (watch the long one).
Before anything else write: who it's for, why they stop, what they do next. CLAUDE.md wins if this sheet differs.
The patterns come from LONG outside videos in `research/2026-12-31-deep-dive-research.md`. We have no outside
Shorts numbers yet, so treat them as a starting point, not proof for Shorts.

## 1. Idea
- [ ] Fill in an idea card with `"format": "short"`, run `python3 pipeline/preflight.py idea CARD.json`. No OK, no build.
      Save it as `shorts/<NN>-<slug>-idea.json`: the publisher refuses a video without it.
- [ ] Cut from a finished or ready long script (job is usually ACTION or REACH).
- [ ] ONE moment, not the whole story: a being you care about, left or let down, with a number.
- Example shape: 9 cows left on an island and nobody came back. A family left for years.

## 2. Title
- [ ] 100 characters or fewer, hook first, understood in one read. Not "Topic Name: ...".
- [ ] 2 hashtags at most.

## 3. First frame (the Short's thumbnail)
- [ ] One subject you can name on a phone, no cartoons. Colour is best; a real black-and-white photo is fine if the
      face or animal fills the frame and the words are in colour.
- [ ] 2 to 4 heavy words that add something the title doesn't. Put them in the card's `thumbnail`.

## 4. First 2 seconds, then the rest
- [ ] First word is inside the moment. No greeting, no background, no hook line in front ("can't believe people are
      still gatekeeping this" was dropped by Katie 12/31).
- [ ] The question is open by second 3 and answered only near the end.
- [ ] Put the whole opening (100 words or fewer) in the card's `first_30_seconds`.

## 5. Story
- [ ] One turn halfway. One object or number that comes back at the end.
- [ ] Every claim has a source row.

## 6. Pictures and sound
- [ ] `pipeline/make_short.py`, 9:16, captions on, new picture every few seconds.
- [ ] Every AI picture labeled "AI illustration" on screen. No silence: low music or wind if the voice stops.

## 7. What next
- [ ] Point to the matching long video in the spoken last line and the description link.
- [ ] Never point to a video with known errors (Flannan Isles, YT-009).
- [ ] AI-disclosure line, sources, made-for-kids "no". Katie's approval before it goes out.
