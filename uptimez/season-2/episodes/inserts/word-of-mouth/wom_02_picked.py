"""Tomas 27 Dec 08:33: the Client take B, Benny take A. Puts them in voices02/ (the Client's two sentences cut apart at the pause) and rewrites lips.json."""
import os, sys, json, shutil, numpy as np, soundfile as sf
sys.argv = sys.argv[:1]; H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, "voices02"); SR = 48000
a, _ = sf.read(D + "/takes/client_B.wav"); q = np.abs(a) > .004; r = np.nonzero(q)[0]; g = np.diff(r); k = int(np.argmax(g)); sf.write(D + "/client_back.wav", a[:r[k] + 600].astype(np.float32), SR); sf.write(D + "/client_for_tooth.wav", a[r[k + 1] - 200:].astype(np.float32), SR)
b, _ = sf.read(D + "/takes/benny_A.wav"); r = np.nonzero(np.abs(b) > .004)[0]; k = int(np.argmax(np.diff(r))); second = r[k + 1] / SR; sf.write(D + "/benny_repeat.wav", b.astype(np.float32), SR)
os.environ["KOKORO_DIR"] = "/tmp/kkm"; sys.path[:0] = [os.path.join(H, "..", "..", "02-risen")]; import e02_lips as LP
LP.HERE = "/tmp/toothlips"; shutil.rmtree(LP.HERE, ignore_errors=True); shutil.copytree(D, LP.HERE + "/voices"); L = json.load(open(D + "/lips.json"))
for n, t in (("client_back", ["I'm coming back!"]), ("client_for_tooth", ["For my tooth!"]), ("benny_repeat", ["My first!", "Repeat customer!"])): LP.SAID[n] = t; L[n] = [[round(x, 3), round(y, 3), c] for x, y, c in LP.Line(n, 0.).seq]; print(n, round(sf.info(D + "/%s.wav" % n).duration, 2), "".join(c for _, _, c in L[n]))
L["_second"] = round(float(second), 3); print("second", second); json.dump(L, open(D + "/lips.json", "w"))
