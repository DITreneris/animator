"""E03 v5 audition: Sofia (af_bella) and the Client (am_fenrir, -4 semitones), the canon voices.  python3 e03_voices_v5.py <out dir>"""
import sys, glob, difflib
from e03_voices_v1 import *
L5 = dict(perfect=("Perfect.", "client"), interrupting=("Am I interrupting?", "sofia"), signature=("Just one signature, boss.", "sofia"), dinner=("Or dinner.", "sofia"), busy=("I'm busy.", "client"), oops=("Oops.", "sofia"), anything=("Anything for you.", "client"), bestdate=("Best date ever!", "sofia"))
if __name__ == "__main__":
    o = sys.argv[1]; K = kokoro_onnx.Kokoro(glob.glob(D + "/*.onnx")[0], D + "/voices-v1.0.bin"); R = hear_()
    for n, (t, w) in L5.items():
        best = None
        for s in ((1.0, .94, 1.06) if w == "sofia" else (1.12, 1.2, 1.04)):
            a, _ = K.create(t, voice="af_bella" if w == "sofia" else "am_fenrir", speed=s, lang="en-us")
            if w == "client": a = np.interp(np.arange(0, len(a), 2 ** (-4 / 12)), np.arange(len(a)), a)
            a = tight(a); h = [hear(R, x) for x in (np.r_[np.zeros(7000), a, np.zeros(9000)], np.r_[np.zeros(2400), a, np.zeros(2400)])]; q = sum(difflib.SequenceMatcher(None, norm(t), norm(x)).ratio() for x in h) / 2
            if best is None or q > best[0] + .01: best = (q, a, h, s)
        q, a, h, s = best; print(n, s, round(len(a) / SR, 2), round(q, 2), h, flush=True); sf.write(o + "/%s.wav" % n, np.clip(a / np.sqrt((a ** 2).mean()) * .1, -.95, .95).astype(np.float32), SR)
