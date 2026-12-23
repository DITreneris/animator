"""Approved. (E16): each line's mouth shapes (20 Dec, grill: lip sync as The Offer). Rhubarb Lip Sync 1.13 on the
picked take of every line in rv_timing_v5 (phonetic, the line's text, extended shapes G H X), the same call as
of_voices.visemes -> rv_voices/visemes/<key>.json. The film maps them to the series mouths (iwry_mouths).

  python3 rv_visemes.py
"""
import json
import os
import subprocess

import rv_talkboard2 as T

RB = os.environ.get("RHUBARB", "/home/claude/rhubarb/Rhubarb-Lip-Sync-1.13.0-Linux/rhubarb")
OUT = os.path.join(T.VOX, "visemes")


def texts():
    t = {}
    for f in (os.path.join(T.VOX, "takes", "takes.json"), os.path.join(T.VOX, "takes7", "takes_v7.json")):
        for k, m in json.load(open(f)).items():
            t[k] = m["text"]
    return t


def main():
    os.makedirs(OUT, exist_ok=True)
    tx = texts()
    tim = json.load(open(os.path.join(os.path.dirname(T.VOX), "..", "the-review", "rv_timing_v5.json")))
    for s in tim["shots"]:
        for key, pick in zip(s["takes"], s["picks"]):
            wav = T.wav_of(key, pick)
            open("/tmp/_dlg.txt", "w").write(tx.get(key, ""))
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-ar", "16000", "-ac", "1", "/tmp/_rh.wav"],
                           check=True)
            out = os.path.join(OUT, "%s.json" % key)
            subprocess.run([RB, "-q", "-r", "phonetic", "-f", "json", "-d", "/tmp/_dlg.txt", "--extendedShapes", "GHX",
                            "-o", out, "/tmp/_rh.wav"], check=True)
            print(key, pick, len(json.load(open(out))["mouthCues"]), "cues")


if __name__ == "__main__":
    main()
