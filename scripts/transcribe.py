#!/usr/bin/env python3
"""Transcribe a long source video with word timestamps, fast (Parakeet, about 2 min for an hour).

  python3 -I transcribe.py <video> <out_dir>

Writes <out_dir>/words.json ([{text, start, end}] in source seconds), <out_dir>/transcript.txt
("[mm:ss.s] sentence" per sentence, for reading and picking clips) and <out_dir>/audio.wav.
Needs parakeet-mlx (python3 -m pip install parakeet-mlx, Apple Silicon).
"""
import json, os, shutil, subprocess, sys

if len(sys.argv) != 3: sys.exit(__doc__)
video, out = sys.argv[1], sys.argv[2]
if not shutil.which("parakeet-mlx"): sys.exit("parakeet-mlx is required: python3 -m pip install parakeet-mlx")
os.makedirs(out, exist_ok=True)
wav = os.path.join(out, "audio.wav"); pk = os.path.join(out, "parakeet")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-vn", "-ac", "1", "-ar", "16000", wav], check=True)
subprocess.run(["parakeet-mlx", wav, "--model", "mlx-community/parakeet-tdt-0.6b-v3", "--output-format", "json", "--output-dir", pk], check=True)
j = json.load(open(os.path.join(pk, "audio.json")))
words, lines = [], []
for s in j["sentences"]:
    lines.append(f"[{int(s['start'] // 60):02d}:{s['start'] % 60:04.1f}] {s['text'].strip()}")
    first = True
    for t in s["tokens"]:
        if t["text"].startswith(" ") or first:
            words.append({"text": t["text"].strip(), "start": round(t["start"], 2), "end": round(t["end"], 2)})
        else:
            words[-1]["text"] += t["text"]; words[-1]["end"] = round(t["end"], 2)
        first = False
words = [w for w in words if w["text"]]
json.dump(words, open(os.path.join(out, "words.json"), "w"))
open(os.path.join(out, "transcript.txt"), "w").write("\n".join(lines) + "\n")
dur = words[-1]["end"] / 60 if words else 0
print(f"transcribed {dur:.1f} min: {len(words)} words -> {out}/transcript.txt")
