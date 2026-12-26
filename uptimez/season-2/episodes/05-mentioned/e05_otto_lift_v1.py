"""E05 7 s: Dr. Otto's "You are Don?! From TV!" with a rising melody (Tomas, 25 Dec: "gal daugiau emocijos reikia YOU ARE DON?"). Kokoro's own take falls on "Don" (125 to 80 Hz, a list being read);
here the pitch climbs into the name (pyworld), the voice stays his.   KOKORO_DIR=... python3 e05_otto_lift_v1.py"""
import os, numpy as np, soundfile as sf, pyworld as pw
import e05_voices as E
SR = E.SR; H = os.path.dirname(os.path.abspath(__file__))


def lift(text, pts, st=1.0, up=1.0):
    a = E.voice("otto", text).astype(float); f, t = pw.harvest(a, SR, f0_floor=70, f0_ceil=400); sp = pw.cheaptrick(a, f, t, SR); ap = pw.d4c(a, f, t, SR); n = len(f)
    f2 = np.where(f > 0, np.interp(np.linspace(0, 1, n), *zip(*pts)) * (1 + .012 * np.sin(2 * np.pi * 5.5 * t)), 0); i = np.concatenate([np.arange(0, up * n), np.arange(up * n, n - 1, 1 / st)]).astype(int); i = i[i < n]
    return E.bc.norm(pw.synthesize(f2[i], np.ascontiguousarray(sp[i]), np.ascontiguousarray(ap[i]), SR))


if __name__ == "__main__":
    a = lift("You are... Don?!", [(0, 140), (.4, 165), (.55, 210), (.78, 275), (1, 240)], 1.10, .6); b = lift("From TV!", [(0, 170), (.4, 200), (.7, 265), (1, 225)]); g = np.zeros(int(.07 * SR))
    sf.write(H + "/voices/2_otto.wav", np.concatenate([a, g, b]).astype(np.float32), SR); print("you are don %.2f  from tv at %.2f  all %.2f" % (len(a) / SR, (len(a) + len(g)) / SR, (len(a) + len(g) + len(b)) / SR))
