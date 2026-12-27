"""E07 The Counter: the lines voiced dry the series' way (E05's e05_voices.py), and when each sound is said (e05_align.py).
  KOKORO_DIR=<models> python3 e07_voices.py [id ...]   -> voices/<id>.wav, takes.json, phones.json"""
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); E05 = os.path.join(HERE, "../05-mentioned"); IDS = sys.argv[1:]; sys.path.insert(0, E05); sys.argv = ["x"]
import e05_voices as E, e05_align as A, numpy as np, soundfile as sf
OUT = os.path.join(HERE, "voices")
LINES = [("1_ruby", "ruby", "A thousand people mentioned UptimeZ!", ["A thousand people mentioned Uptime Z!", "A thousand people mentioned Uptime Zee!"], "people"),
         ("2_don", "don", "You're welcome.", ["You're welcome.", "You're, welcome.", "You are welcome."], "welcome"),
         ("6a_don", "don", "A thousand people love me!", ["A thousand people love me!", "A thousand people, love me!", "A thousand people love me."], "love me"),
         ("6b_don", "don", "Can you do ten thousand?", ["Can you do ten thousand?", "Can you do, ten thousand?"], "10,000"),
         ("4_laptop", "laptop", "Mentioned.", ["Mentioned.", "Mentioned!"], "mentioned"),
         ("5a_father", "father", "Who are all these people?", ["Who are, all these people?", "Hoo are all these people?"], "people"),
         ("5b_robot", "robot", "Pam.", ["Pam.", "Pam!"], "pam"),
         ("7_father", "father", "Move over.", ["Move over.", "Move, over."], "move over")]


def voice(who, g):
    """the picked voices: Father B (dh_voices), the office laptop af_nicole out of a small speaker (sound_pt_loop), the rest as in E05"""
    if who == "father": import dh_voices as dh; return np.asarray(dh.father_line(g))
    if who == "laptop": from scipy import signal as sg; a = E.V.bc.norm(E.rv.tight(E.rv.sx.best_take(g, "af_nicole", 1.0, "en-us"))); return sg.sosfilt(sg.butter(2, (380, 5200), "band", fs=E.SR, output="sos"), a) * 1.25
    return E.voice(who, g)
if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); r = E.rv.recognizer(); k = A.model(); p = [json.load(open(OUT + f)) if os.path.exists(OUT + f) else {} for f in ("/takes.json", "/phones.json")]
    for lid, who, text, gives, key in LINES:
        if IDS and lid not in IDS: continue
        best = None
        for g in gives:
            a = voice(who, g); h = E.rv.heard3(r, a) + E.rv.heard3(r, np.concatenate([a, np.zeros(int(.6 * E.SR))])); want = " ".join(E.V.sfs._words(text)); ok = sum(key in x.lower() for x in h); print(lid, g, "%.2f s" % (len(a) / E.SR), "%d/6" % ok, "|".join(h))
            if best is None or ok > best[0]: best = (ok, a, g, h)
            if ok == 6: break
        ok, a, g, h = best; sf.write(OUT + "/%s.wav" % lid, a.astype(np.float32), E.SR); p[0][lid] = dict(who=who, text=text, give=g, len=round(len(a) / E.SR, 2), ok=ok, asr=h)
        c, o, s, ph, f = A.fit(k, A.env(a, E.SR), g, *(dict(father=("am_onyx", .84), laptop=("af_nicole", 1.0), robot=(E.bc.si.ROBOTS["B"][0], E.bc.si.ROBOTS["B"][1] * 1.12)).get(who) or A.V[who]), 0., len(a) / E.SR); p[1][lid] = [(q, round(o + x * s, 3), round(o + y * s, 3)) for q, x, y in ph]
        if who == "father" and c < .9:                                      # his voice is pitched down and slower: the fit slips late, so the sounds are laid from the first loud moment to the last
            n = E.SR // 50; e = np.array([np.sqrt(np.mean(a[i:i + n] ** 2)) for i in range(0, len(a) - n, n)]); L = np.nonzero(e > .035)[0]; t0, t1 = L[0] / 50, L[-1] / 50 + .02; q0, q1 = p[1][lid][0][1], [v for v in p[1][lid] if v[0] not in ".?!"][-1][2]; m = lambda v: round(t0 + (v - q0) / (q1 - q0) * (t1 - t0), 3); p[1][lid] = [(q, m(x), m(y)) for q, x, y in p[1][lid]]
        print("  laid", end=""); print("  fit %.2f" % c, " ".join("%s%.2f" % (q, x) for q, x, y in p[1][lid]))
    for q, f in zip(p, ("/takes.json", "/phones.json")): json.dump(q, open(OUT + f, "w"), indent=1, ensure_ascii=False)
