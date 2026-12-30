"""E04, the lines approved 30 Dec 12:31: Benny im_nicola (Tomas's pick C), Don am_onyx, the Client am_fenrir -4 (sound_ob.client_line). Dry; the ASR hears each.
  KOKORO_DIR=... python3 e04_voices_v2.py      -> voices/<key>.wav, voices/takes_v2.json"""
import os, sys, re, json, difflib, numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import e04_voices_v1 as V
L = dict(b_fresh=("Fresh bagels!", "im_nicola", 1.08), b_hello=("Hello?", "im_nicola", 1.0), b_right=("I'm right here!", "im_nicola", 1.0), b_all=("All of them?", "im_nicola", 1.05), b_me=("For me?", "im_nicola", .95), b_long=("The contract is so long!", "im_nicola", 1.0), b_right2=("I'm right here.", "im_nicola", .82),
         d_nothere=("Not here.", "am_onyx", .95), d_online2=("Online.", "am_onyx", .88), d_sign=("Sign here.", "am_onyx", 1.0), d_std=("That's standard.", "am_onyx", .95), d_signed=("He signed.", "am_onyx", .95), c_found=("Is he found?", "client", 1.))
nm = lambda t: re.sub("[^a-z ]", "", t.lower()).strip()
if __name__ == "__main__":
    out = {}; cwd = os.getcwd()
    for k, (t, v, sp) in L.items():
        if sys.argv[1:] and k not in sys.argv[1:]: continue
        best = None
        for g in (t, t.replace("?", "??"), t.replace(".", "!"), t.rstrip(".?!") + ","):
            for f in (1., .93, 1.07):
                if v == "client":
                    if f != 1.: continue
                    os.chdir(os.path.join(HERE, "../../../src")); sys.path.insert(0, os.getcwd()); import sound_ob; a = np.asarray(sound_ob.client_line(g), float); os.chdir(cwd); a = a[::2]
                else: a = V.K.create(g, voice=v, speed=sp * f, lang="en-us")[0]
                a = V.tight(np.asarray(a, float)); h = [V.hear(x) for x in (np.r_[np.zeros(7200), a, np.zeros(7200)], np.r_[np.zeros(12000), a, np.zeros(9000)])]; q = np.mean([difflib.SequenceMatcher(None, nm(t), nm(x)).ratio() for x in h])
                if best is None or q > best[0] + .01: best = (q, a, g, f, h)
                if q == 1: break
            if best[0] == 1: break
        a = best[1]; a = np.clip(a / np.sqrt(np.mean(a ** 2)) * .1, -.95, .95); sf.write(os.path.join(HERE, "voices", k + ".wav"), a.astype(np.float32), V.SR); out[k] = dict(text=t, voice=v, give=best[2], speed=sp * best[3], len=round(len(a) / V.SR, 2), heard=best[4], score=round(float(best[0]), 2)); print(k, out[k], flush=True)
    p = os.path.join(HERE, "voices/takes_v2.json"); o = json.load(open(p)) if os.path.exists(p) else {}; o.update(out); json.dump(o, open(p, "w"), indent=1)
