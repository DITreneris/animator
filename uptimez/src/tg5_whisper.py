"""Raises for Everyone v5, G5 speech: Whisper on every line inside the final mix (the encoded 1080 film), three windows
per line, a lone word with the previous line as context; scored by words and by letters (CLAUDE.md, G5 Speech).
  python3 tg5_whisper.py ../raises-for-everyone/uptimez_tg_anim_v5_1080.mp4"""
import difflib
import json
import re
import subprocess
import sys

from faster_whisper import WhisperModel


def norm(s):
    return re.sub(r"[^a-z ]", "", s.lower().replace("h.r.", "hr").replace("okay", "ok")).split()


def score(want, got):
    w, g = norm(want), norm(got)
    words = sum(1 for x in w if x in g) / max(1, len(w))
    letters = difflib.SequenceMatcher(None, "".join(w), "".join(g)).ratio()
    return words, letters


def main(film):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", film, "-ac", "1", "-ar", "16000", "/tmp/tg5_speech.wav"], check=True)
    import soundfile as sf
    a, sr = sf.read("/tmp/tg5_speech.wav")
    model = WhisperModel("base.en", device="cpu", compute_type="int8")
    lines = json.load(open("tg_lips_v5.json"))["lines"]
    bad = 0
    for i, (who, txt, t0, t1) in enumerate(lines):
        lone = len(norm(txt)) <= 1
        start0 = lines[i - 1][2] if lone and i else t0
        best = (0, 0, "")
        for a0, a1 in ((start0 - 0.15, t1 + 0.25), (start0 - 0.4, t1 + 0.1), (start0 - 0.05, t1 + 0.5)):
            seg = a[max(0, int(a0 * sr)):int(a1 * sr)].astype("float32")
            got = " ".join(s.text for s in model.transcribe(seg, language="en", beam_size=5)[0])
            if lone and i:
                got_ = got
            else:
                got_ = got
            w, l = score(txt, got_)
            if (w, l) > best[:2]:
                best = (w, l, got.strip())
        ok = best[0] >= 0.75 or best[1] >= 0.8
        bad += not ok
        print("%-4s %-38s %5.2f  words %.2f letters %.2f  %s  | %s" % (who, txt, t0, best[0], best[1], "OK" if ok else "FAIL", best[2]))
    print("lines", len(lines), "fail", bad)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
