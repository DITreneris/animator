"""The spoon flick: the five lines, voiced dry the series' way with E07's own tool (e07_voices). Sofía is af_bella, Father his picked B.
  KOKORO_DIR=<models> python3 spoon_voices.py [id ...]   -> voices/<id>.wav, takes.json, phones.json"""
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); IDS = sys.argv[1:]; sys.argv = ["x"]; sys.path.insert(0, os.path.join(HERE, "../../07-the-counter"))
import e07_voices as K, numpy as np, soundfile as sf
E, A = K.E, K.A; OUT = os.path.join(HERE, "voices"); os.makedirs(OUT, exist_ok=True); SPEED = {"dress": 1.08, "fake": 1.05, "sorry": 1.0, "perfect": 1.0, "cry": .84}
L = [("dress", "sofia", "Oops! Your dress!", ["Oops!|Your dress!", "Oops! Your dress!"], "dress"), ("fake", "sofia", "Too fake. Again.", ["Too fake.|Again.", "Too fake. Again."], "again"), ("dad", "father", "I'm so sorry.", ["Aym so sorry.", "I'm so sorry!"], "sorry"),
     ("dadfake", "father", "Too fake. Again.", ["Two, fake. Again!"], "fake"),
     ("cry", "sofia", "I'm so sorry!", ["I'm... so sorry...", "I'm so, sorry...", "I'm so sorry..."], "sorry"),
     ("sorry", "sofia", "I'm so sorry!", ["I'm so sorry!", "I'm so, sorry!", "I'm so... sorry!"], "sorry"), ("perfect", "sofia", "Perfect.", ["Perfect.", "Perfect!"], "perfect")]
bella = lambda g, s: E.V.bc.norm(E.rv.tight(E.rv.sx.best_take(g, "af_bella", s, "en-us")))
def tremble(a):
    """a voice about to break: the pitch and the loudness shake, more and more to the end; the top is softer"""
    n = len(a); t = np.arange(n) / E.SR; u = np.clip(t / t[-1], 0, 1); ph = 2 * np.pi * 6.3 * t; pos = np.arange(n) + E.SR * .00085 * (.35 + .65 * u) * np.sin(ph); b = np.interp(pos, np.arange(n), a) * (1 - .30 * (.3 + .7 * u) * (.5 + .5 * np.sin(ph * 1.07 + 1))); from scipy import signal as sg; hi = sg.sosfilt(sg.butter(2, 2600, "high", fs=E.SR, output="sos"), b); air = np.random.default_rng(3).normal(0, 1, n); air = sg.sosfilt(sg.butter(2, (2500, 7000), "band", fs=E.SR, output="sos"), air); e = np.sqrt(np.convolve(b ** 2, np.ones(600) / 600, "same")); return b - .35 * hi + .16 * air * e
def say(lid, who, g):
    if lid == "cry": return tremble(bella(g, SPEED[lid]))
    if who == "father" and "|" in g: q = [say(lid, who, x) for x in g.split("|")]; return np.concatenate([q[0], np.zeros(int(.12 * E.SR)), q[1]])
    if who == "father": import dh_voices as dh; z = dh.FATHER[dh.FATHER_VOICE]; return np.asarray(dh.one((z[0], z[1] * (1.35 if lid == "dadfake" else 1.3), z[2] + 1.5, ""), g))          # quicker than his own pace: he has heard it all morning; a little less deep, at his own depth the words blur
    q = [bella(x, SPEED[lid]) for x in g.split("|")]; return q[0] if len(q) == 1 else np.concatenate([q[0], np.zeros(int(.10 * E.SR)), q[1]])
r = E.rv.recognizer(); k = A.model(); p = [json.load(open(OUT + f)) if os.path.exists(OUT + f) else {} for f in ("/takes.json", "/phones.json")]
for lid, who, text, gives, key in L:
    if IDS and lid not in IDS: continue
    best = None
    for g in gives:
        a = np.asarray(say(lid, who, g)); h = E.rv.heard3(r, a) + E.rv.heard3(r, np.concatenate([np.zeros(int(.25 * E.SR)), a, np.zeros(int(.3 * E.SR))])); ok = sum(key in x.lower() for x in h); print(lid, repr(g), "%.2f s" % (len(a) / E.SR), "%d/6" % ok, "|".join(h))
        if best is None or ok > best[0]: best = (ok, a, g, h)
        if ok == 6: break
    ok, a, g, h = best; sf.write(OUT + "/%s.wav" % lid, a.astype(np.float32), E.SR); p[0][lid] = dict(who=who, text=text, give=g, len=round(len(a) / E.SR, 2), ok=ok, asr=h)
    n = E.SR // 50; e = np.array([np.sqrt(np.mean(a[i:i + n] ** 2)) for i in range(0, len(a) - n, n)]); print("   loud:", "".join("#" if v > .1 else "+" if v > .035 else "." for v in e))
    c, o, s, ph, f = A.fit(k, A.env(a, E.SR), g.replace("|", " "), *(("am_onyx", 1.08) if who == "father" else ("af_bella", SPEED[lid])), 0., len(a) / E.SR); q = [(z, o + x * s, o + y * s) for z, x, y in ph]
    if who == "father" and c < .9: N = np.nonzero(e > .035)[0]; t0, t1 = N[0] / 50, N[-1] / 50 + .02; w = [v for v in q if v[0] not in " .?!"]; q0, q1 = w[0][1], w[-1][2]; q = [(z, t0 + (x - q0) / (q1 - q0) * (t1 - t0), t0 + (y - q0) / (q1 - q0) * (t1 - t0)) for z, x, y in q]
    p[1][lid] = [(z, round(x, 3), round(y, 3)) for z, x, y in q]; print("   fit %.2f" % c, " ".join("%s%.2f" % v[:2] for v in p[1][lid]))
for q, f in zip(p, ("/takes.json", "/phones.json")): json.dump(q, open(OUT + f, "w"), indent=1, ensure_ascii=False)
