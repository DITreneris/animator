"""Vote for Cain: the lips from the phonemes (E02's e02_lips.Line) -> voices_cain/lips.json, seconds from the trimmed line's start.   KOKORO_DIR=/tmp/kkm python3 wom_cain_lips.py"""
import os, sys, json, soundfile as sf
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, "..", "..", "02-risen"); sys.path[:0] = [D, H]; sys.argv = [sys.argv[0]]
import e02_lips as LP, wom_cain_ad_v2 as V
LP.HERE = "/tmp/cainlips"; os.makedirs(LP.HERE + "/voices", exist_ok=True); out = {}
for k in ("yes1", "yes2", "everyone", "please"):
    sf.write("%s/voices/%s.wav" % (LP.HERE, k), V.load(k), V.SR); LP.SAID[k] = [V.LINES[k][0]]; out[k] = [[round(a, 3), round(b, 3), c] for a, b, c in LP.Line(k, 0.).seq]
json.dump(out, open(os.path.join(H, "voices_cain", "lips.json"), "w")); print({k: "".join(c for _, _, c in v) for k, v in out.items()})
