"""Be My Guest: mouth shapes and the start of every word, from the phonemes.   python3 wom_guest_lips.py -> voices_guest/lips.json"""
import os, sys, json, shutil
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, "voices_guest"); os.environ["KOKORO_DIR"] = "/tmp/kkm"; sys.path[:0] = [H, os.path.join(H, "..", "..", "02-risen")]
import e02_lips as LP, wom_guest_voices as G
LP.HERE = "/tmp/guestlips"; shutil.rmtree(LP.HERE, ignore_errors=True); shutil.copytree(D, LP.HERE + "/voices"); out = {}
for n, v, s, t in G.L:
    t = t.replace("UptimeZ", "Uptimes"); LP.SAID[n] = [t]; q = LP.Line(n, 0.); w = [sum(x for _, x in LP.phones(p)) for p in t.split()]; a, b = q.seq[0][0], q.seq[-1][1]; out[n] = {"lips": [[round(x, 3), round(y, 3), c] for x, y, c in q.seq], "words": [round(a + (b - a) * sum(w[:i]) / sum(w), 3) for i in range(len(w))]}; print(n, "".join(c for _, _, c in q.seq), out[n]["words"])
json.dump(out, open(os.path.join(D, "lips.json"), "w"))
