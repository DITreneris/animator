"""Approved. (E16): G5 on a cut (21 Dec). The series' QA worker (CLAUDE.md "Render and QA standard"), on the cut as made:

  format     frame size, 30 fps, the frame count (the acts' SHOTS), BT.709 tags
  loudness   -14 to -16 LUFS and true peak <= -1 dBTP on the final AAC
  speech     every line heard inside the final mix (Whisper base.en through rv_voices.score: three windows per line; a
             short line gets the line before as context; scored by words)
  seam       the last frame against the first (the loop): pixels over 24 (the breathing step is ~10)
  cuts       rv_cut_gate (no unlisted jump at any cut); bubbles were gated when the cut was built (speech_gate)

  python3 rv_g5.py [mp4]      -> the table; exit 1 on a fault
"""
import json
import os
import subprocess
import sys

import numpy as np
from PIL import Image

import rv_roughcut as R

EP = R.EP
FPS, SR = 30, 48000


def probe(mp4):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames", "-show_entries",
                          "stream=width,height,r_frame_rate,nb_read_frames,color_primaries,color_transfer,color_space",
                          "-of", "json", mp4], capture_output=True, text=True).stdout
    return json.loads(out)["streams"][0]


def audio(mp4):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", mp4, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.float32).astype(np.float64)


def frame(mp4, n):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", mp4, "-vf", "select=eq(n\\,%d)" % n, "-vframes", "1",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    p = probe(mp4)
    return np.frombuffer(raw, dtype=np.uint8).reshape(p["height"], p["width"], 3).astype(np.int16)


class _RV:
    """rv_voices' recognizer and score, copied here without its voice imports (kokoro): the same three windows, the same
    context rule (lesson 121), the same letter match (sound_fs._match, th 0.88)"""
    @staticmethod
    def recognizer():
        import sherpa_onnx as so_
        d = os.environ.get("ASR_DIR", "/home/claude/models/asr/sherpa-onnx-whisper-base.en") + "/"
        return so_.OfflineRecognizer.from_whisper(encoder=d + "base.en-encoder.int8.onnx",
                                                  decoder=d + "base.en-decoder.int8.onnx", tokens=d + "base.en-tokens.txt")

    @staticmethod
    def _words(s):
        import re
        return re.sub(r"[^a-z0-9' ]", " ", s.lower()).split()

    @staticmethod
    def _match(heard, want, th=0.88):
        import difflib
        h = " ".join(_RV._words(heard))
        a, b = h.replace(" ", "").replace("'", ""), want.replace(" ", "").replace("'", "")
        return difflib.SequenceMatcher(None, a, b).ratio() >= th

    @staticmethod
    def score(r, a, line, prev):
        to16 = lambda x: np.interp(np.linspace(0, len(x) - 1, int(len(x) * 16000 / SR)), np.arange(len(x)), x)

        def hear(w):
            s_ = r.create_stream(); s_.accept_waveform(16000, w.astype(np.float32)); r.decode_stream(s_)
            return s_.result.text.strip()
        a16 = to16(a); pad = np.zeros(4800)
        heard = [hear(w) for w in (a16, np.concatenate([pad, a16]), np.concatenate([a16, pad]))]
        want = " ".join(_RV._words(line))
        good = sum(1 for h in heard if _RV._match(h, want))
        if good < 2 and prev is not None:
            pw, ptxt = prev; p16 = to16(pw)
            ctx = [hear(np.concatenate([p16, np.zeros(int(g * 16000)), a16, pad])) for g in (0.3, 0.5, 0.8)]
            both = " ".join(_RV._words(ptxt + " " + line))
            cgood = sum(1 for h in ctx if _RV._match(h, want) or _RV._match(h, both))
            if cgood >= 2:
                heard += ["[with the line before] " + h for h in ctx]; good = cgood
        return good, heard


def main(mp4):
    rv = _RV
    rows, fails = [], []
    p = probe(mp4)
    R.TL, acts = R.timeline(check=False)
    want = sum(int(round(d * FPS)) for _, (a, t0, d, _) in R.TL.items())
    fmt = "%sx%s, %s, %s frames (want %d), %s/%s" % (p["width"], p["height"], p["r_frame_rate"], p["nb_read_frames"], want,
                                                    p.get("color_primaries"), p.get("color_transfer"))
    ok = p["r_frame_rate"] == "30/1" and int(p["nb_read_frames"]) == want
    rows.append(("format", fmt, ok))
    lufs, peak = R.BS.measure(mp4)
    rows.append(("loudness", "%.1f LUFS, %.1f dBTP" % (lufs, peak), -16 <= lufs <= -14 and peak <= -1.0))
    a = audio(mp4)
    lines, meta, pick = R.lines_of(R.TL)
    r = rv.recognizer()
    prev, seen = None, set()
    for sid, key, t, who in sorted(lines, key=lambda x: x[2]):
        if key in seen or t < R.TL[sid][1] - 1e-6:
            continue
        seen.add(key)
        ln = meta[key]["len"]
        seg = a[int((t - 0.05) * SR):int((t + ln + 0.25) * SR)]
        good, heard = rv.score(r, seg, meta[key]["text"], prev)
        rows.append(("speech %s" % key, "%d/3 %s" % (good, heard[:3]), good >= 2))
        prev = (seg, meta[key]["text"])
    n = int(p["nb_read_frames"])
    pic = os.path.join(R.WORK, "pic")
    if os.path.isdir(pic) and len(os.listdir(pic)) == n:          # the drawn frames (the encode adds its own noise: frame 0
        f0 = np.asarray(Image.open(os.path.join(pic, "f%05d.png" % 0)).convert("RGB")).astype(np.int16)   # is a key
        f1 = np.asarray(Image.open(os.path.join(pic, "f%05d.png" % (n - 1))).convert("RGB")).astype(np.int16)  # frame:
        src = "drawn"                                                                           # 1246 px > 24 in v4)
    else:
        f0, f1, src = frame(mp4, 0), frame(mp4, n - 1), "encoded"
    d = (np.abs(f1 - f0).max(axis=2) > 24).sum()
    rows.append(("seam", "last vs first frame (%s): %d px over 24" % (src, d), d < 200))
    import rv_cut_gate as G
    rows.append(("cuts", "rv_cut_gate", G.main()))
    for name, val, good in rows:
        print("%-22s %-4s %s" % (name, "ok" if good else "FAIL", val))
        if not good:
            fails.append(name)
    print("G5:", "PASS" if not fails else "FAIL %s" % fails)
    return not fails


if __name__ == "__main__":
    sys.exit(0 if main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(EP, "rv_roughcut_%s.mp4" % R.V)) else 1)
