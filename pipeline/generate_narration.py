#!/usr/bin/env python3
"""Generate narration audio from a script text file using free, offline Piper TTS.

Usage:
    python3 generate_narration.py SCRIPT.txt OUTPUT.wav [--voice NAME] [--speed 1.10]
        [--timings timings.json] [--say say.json] [--sentence-silence 0.3]

Voices (see pipeline/setup_tts_voices.sh to download them first):
    lessac -> en_US-lessac-medium  (Forgotten & Found; research-only license, see docs/CHECKLIST.md YT-002)
    amy    -> en_US-amy-medium    (Sleepy Meadow Stories)
    norman, joe, john, kristin -> voices whose license allows commercial use; not switched on until Katie picks

SCRIPT.txt is plain narration, with three optional markers that are never read aloud:
    ## Chapter name     starts a chapter (the start time goes in timings.json)
    [pause 2.0]         on its own line: two seconds of silence
    blank line          a paragraph break (slightly longer pause)

--timings writes the exact start and end of every sentence. pipeline/assemble_shots.py uses it
to change the picture on the right word, and pipeline/preflight.py uses it to check the length
BEFORE any pictures are made. --say is a JSON map of spelling -> how to say it, for names.
--speed is Piper's length-scale: above 1.0 is slower.
"""
import argparse
import json
import re
import sys
import wave
from pathlib import Path

VOICES = {name: f"en_US-{name}-medium.onnx" for name in ("lessac", "amy", "norman", "joe", "john", "kristin")}
SENTENCE_END = re.compile(r"(?<=[.!?])[\"')\]]*\s+(?=[\"'(\[]*[A-Z0-9])")
PAUSE = re.compile(r"^\[pause\s+([0-9.]+)\]$", re.I)


def parse_script(text):
    """Turn a script into a list of events: ('chapter', name), ('pause', s), ('para',), ('say', sentence)."""
    events = []
    for block in re.split(r"\n\s*\n", text.strip()):
        spoken = []

        def flush():
            joined = " ".join(spoken).strip()
            if joined:
                events.extend(("say", s.strip()) for s in SENTENCE_END.split(joined) if s.strip())
            spoken.clear()

        for line in block.splitlines():
            line = line.strip()
            m = PAUSE.match(line)
            if line.startswith("## "):
                flush()
                events.append(("chapter", line[3:].strip()))
            elif m:
                flush()
                events.append(("pause", float(m.group(1))))
            elif line:
                spoken.append(line)
        flush()
        events.append(("para",))
    while events and events[-1][0] == "para":
        events.pop()
    return events


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("script", type=Path)
    ap.add_argument("output", type=Path)
    ap.add_argument("--voice", choices=VOICES, default="lessac")
    ap.add_argument("--speed", type=float, default=1.10,
                    help="Piper length-scale; >1.0 slows the pace (default 1.10)")
    ap.add_argument("--sentence-silence", type=float, default=0.30)
    ap.add_argument("--paragraph-silence", type=float, default=0.45)
    ap.add_argument("--chapter-silence", type=float, default=0.80)
    ap.add_argument("--timings", type=Path, help="write sentence and chapter times here (JSON)")
    ap.add_argument("--say", type=Path, help="JSON map of spelling -> pronunciation")
    ap.add_argument("--voices-dir", type=Path,
                    default=Path(__file__).resolve().parent.parent / "piper_voices")
    args = ap.parse_args()

    model = args.voices_dir / VOICES[args.voice]
    if not model.exists():
        sys.exit(f"Voice model missing: {model}\nRun pipeline/setup_tts_voices.sh first.")

    try:
        from piper_tts import PiperVoice, SynthesisConfig   # the package's newer name
    except ImportError:
        from piper import PiperVoice, SynthesisConfig

    say = json.loads(args.say.read_text()) if args.say else {}
    voice = PiperVoice.load(str(model))
    cfg = SynthesisConfig(length_scale=args.speed)
    rate = voice.config.sample_rate
    pcm, sentences, chapters = bytearray(), [], []

    def now():
        return len(pcm) / 2 / rate

    def silence(seconds):
        pcm.extend(b"\x00\x00" * int(rate * seconds))

    for ev in parse_script(args.script.read_text()):
        if ev[0] == "chapter":
            if pcm:
                silence(args.chapter_silence)
            chapters.append({"title": ev[1], "start": round(now(), 3)})
        elif ev[0] == "pause":
            silence(ev[1])
        elif ev[0] == "para":
            silence(args.paragraph_silence)
        else:
            spoken = ev[1]
            for k, v in say.items():
                spoken = spoken.replace(k, v)
            start = now()
            for chunk in voice.synthesize(spoken, syn_config=cfg):
                pcm.extend(chunk.audio_int16_bytes)
            sentences.append({"text": ev[1], "start": round(start, 3), "end": round(now(), 3),
                              "chapter": chapters[-1]["title"] if chapters else ""})
            silence(args.sentence_silence)

    with wave.open(str(args.output), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(rate)
        wf.writeframes(bytes(pcm))
    total = round(now(), 3)
    if args.timings:
        args.timings.write_text(json.dumps(
            {"total": total, "chapters": chapters, "sentences": sentences}, indent=1, ensure_ascii=False) + "\n")
    print(f"Wrote {args.output} ({int(total // 60)}:{total % 60:04.1f}, {len(sentences)} sentences)")


if __name__ == "__main__":
    main()
