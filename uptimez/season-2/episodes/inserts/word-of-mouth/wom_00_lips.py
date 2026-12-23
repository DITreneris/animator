"""Word of Mouth #0: the phone call's lips from the phonemes (E02's e02_lips), kept as voices00/lips.json so that the cut needs neither Kokoro nor the E02 branch.
    E02_DIR=... KOKORO_DIR=... python3 wom_00_lips.py"""
import os, sys, json, shutil
H = os.path.dirname(os.path.abspath(__file__)); D = os.environ["E02_DIR"]; sys.argv = [sys.argv[0]]
import wom_00_cut_v4 as C                                                                                              # the lines exactly as the film plays them
sys.path.insert(0, D); sys.argv = [sys.argv[0], "/tmp/e2/sk"]
import e02_lips as LP, soundfile as sf, numpy as np
SAY = {"vale1": "Ruby. Get me this client.", "ruby1": "The bald one?", "vale2": "The one who pays him.", "dinner": "Dinner?", "vale4": "Obviously.", "ruby2": "I'll wear something expensive.", "vale3": "Who's paying?", "ruby3": "He is."}
out = {}
for k, text in SAY.items():
    sf.write(os.path.join(D, "voices", "wl_%s.wav" % k), C.LINES[k], C.SR); LP.SAID["wl_" + k] = ["Ruby.", "Get me this client."] if k == "vale1" else [text]; L = LP.Line("wl_" + k, 0.); out[k] = [[round(a, 3), round(b, 3), c] for a, b, c in L.seq]
json.dump(out, open(os.path.join(H, "voices00", "lips.json"), "w")); print({k: "".join(c for _, _, c in v) for k, v in out.items()})
