"""My Turn: the dry lines. Ruby af_sarah, Vale bm_george, as in Her Version.   KOKORO_DIR=<models> python3 voices_v1.py [names]"""
import os, sys, glob, difflib
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + "/../../03-the-terrace"); from e03_voices_v1 import *
D = os.environ.get("KOKORO_DIR", D)
R_, V_ = ("af_sarah", "en-us"), ("bm_george", "en-gb")
L = dict(vale_turn=("My turn.", V_, (.78, .82, .86)), secret=("What's your secret, Don?", R_, (.98, 1.03, .93)), sing1=("I sing.", ("am_onyx", "en-us"), (.92, .86)), sing2=("People sign and get mentioned.", ("am_onyx", "en-us"), (.98, 1.04, .93)), foryou=("Mr. Vale, this one's for you.", R_, (.98, .94, 1.02)),
         supposed=("That's supposed to be me.", ("af_bella", "en-us"), (.98, .94, 1.03)), expensive=("Stars are expensive, Sofía.", V_, (.92, .88, .96)), tap=("You pay per tap.", V_, (.92, .98, .86)))
DAD = dict(howmuch="How much for Sofía?", said="I said Sofía.")          # father_line, voice B

if __name__ == "__main__":
    K = kokoro_onnx.Kokoro(D + "/kokoro-v1.0.onnx", D + "/voices-v1.0.bin"); R = hear_()
    for n, (t, (v, l), sp) in L.items():
        if sys.argv[1:] and n not in sys.argv[1:]: continue
        best = None
        for s in sp:
            a = tight(K.create(t, voice=v, speed=s, lang=l)[0]); h = [hear(R, x) for x in (np.r_[np.zeros(7000), a, np.zeros(9000)], np.r_[np.zeros(2400), a, np.zeros(2400)])]; q = sum(difflib.SequenceMatcher(None, norm(t), norm(x)).ratio() for x in h) / 2
            if best is None or q > best[0] + .01: best = (q, a, s, h)
        q, a, s, h = best; print(n, s, round(len(a) / SR, 2), round(q, 2), h, flush=True); sf.write(H + "/voices/%s.wav" % n, np.clip(a / np.sqrt((a ** 2).mean()) * .1, -.95, .95).astype(np.float32), SR)
    sys.path.insert(0, H + "/../../../../src"); import dh_voices as dv
    for n, t in DAD.items():
        if sys.argv[1:] and n not in sys.argv[1:]: continue
        a = np.asarray(dv.father_line(t), float); a = tight(np.interp(np.arange(0, len(a), 2), np.arange(len(a)), a)); print(n, round(len(a) / SR, 2), hear(R, np.r_[np.zeros(6000), a, np.zeros(9000)])); sf.write(H + "/voices/%s.wav" % n, np.clip(a / np.sqrt((a ** 2).mean()) * .1, -.95, .95).astype(np.float32), SR)
