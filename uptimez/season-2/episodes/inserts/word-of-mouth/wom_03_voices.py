"""Crisis Management: the lines (Tomas 27 Dec 14:54: "1 A 2 A"). Vale bm_george, Benny im_nicola, Cain am_michael; melody as in Toothgate (WORLD, f0 only). Vale stays flat: his calm is the joke.
    python3 wom_03_voices.py        -> voices03/*.wav
    python3 wom_03_voices.py lips   -> voices03/lips.json
    python3 wom_03_voices.py track  -> /tmp/crisis_balsai.wav, the lines at the film's times (TIMES), no effects"""
import os, sys, json, shutil, numpy as np, soundfile as sf, scipy.signal as sg
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, "voices03"); os.makedirs(D, exist_ok=True); MODE = sys.argv[1:2]; sys.argv = sys.argv[:1]
V, B, M = ("bm_george", "en-gb"), ("im_nicola", "en-us"), ("am_michael", "en-us")
#    name, voice, text, speed, melody, semitones, gain
L = [("vale_benny", V, "Benny.", .95, 1.05, 0, 1.), ("vale_crisis", V, "You have a crisis.", .95, 1.05, 0, 1.), ("vale_invite", V, "Be on my show tonight.", 1.02, 1.05, 0, 1.), ("vale_evening", V, "Good evening.", 1., 1.08, 0, 1.), ("vale_tonight", V, "Three tips for any business in crisis.", 1.02, 1.08, 0, 1.), ("vale_hello", V, "Say hello, Benny.", 1., 1.1, 0, 1.), ("benny_hello", B, "Hello everybody!", .9, 1.9, 2.5, 1.05), ("vale_help", V, "How did you help your client?", 1., 1.1, 0, 1.), ("benny_another", B, "I gave him another bagel!", 1.02, 1.8, 2, 1.), ("vale_one", V, "And what do we say, Benny?", 1.0, 1., 0, 1.), ("benny_so_sorry", B, "I'm so sorry!", .95, 1.6, 1.5, 1.1),
     ("benny_ceiling", B, "Your ceiling...", 1., 1.4, 1, .95), ("vale_two", V, "It's only a ceiling, Benny.", 1.0, 1., 0, 1.), ("vale_tip3", V, "And remember...", 1., 1., 0, 1.), ("vale_three", V, "The crisis of today...", 1., 1., 0, 1.), ("vale_opportunity", V, "is the joke of tomorrow.", .96, 1., 0, 1.),
     ("benny_still", B, "Still sorry!", 1., 1.5, 1.5, .9), ("vale_next", V, "Next caller.", 1., 1.05, 0, 1.), ("cain_friend", M, "I'm asking for a friend.", 1., 1.25, 0, 1.), ("cain_bag", M, "He took a bag.", .95, 1.15, 0, 1.), ("vale_is_he", V, "Is he sorry?", 1.05, 1.1, 0, 1.), ("cain_no", M, "No!", .95, 1.25, 0, 1.05),
     ("vale_know", V, "Does anyone know?", 1., 1.1, 0, 1.), ("cain_no2", M, "No!", 1.05, 1.5, 1., 1.05), ("vale_air", V, "You're on air.", .95, 1., 0, 1.), ("vale_now", V, "Now he's sorry.", .98, 1.05, 0, 1.05)]
#    when each line starts, in seconds, and the pictures between them (the board's numbers)
sys.path.insert(0, H); from wom_03_times import TIMES, AT


def done(n, a, sr, mel, semi, g):
    from wom_guest_voices_v2 import act
    a = act(np.r_[np.asarray(a, np.float32), np.zeros(sr // 10, np.float32)], sr, mel, semi); q = np.nonzero(np.abs(a) > .005)[0]; a = a[max(0, q[0] - 200):q[-1] + 900]; a[-400:] *= np.linspace(1, 0, 400); a = a / np.sqrt((a ** 2).mean()) * .11 * g; a = sg.resample_poly(a, 48000, sr).astype(np.float32); a /= max(1, np.abs(a).max() / .9); sf.write("%s/%s.wav" % (D, n), a, 48000)


if __name__ == "__main__":
    sys.path.insert(0, H)
    if MODE == ["lips"]:
        os.environ["KOKORO_DIR"] = "/tmp/kkm"; sys.path[:0] = [os.path.join(H, "..", "..", "02-risen")]; import e02_lips as LP
        LP.HERE = "/tmp/crisislips"; shutil.rmtree(LP.HERE, ignore_errors=True); shutil.copytree(D, LP.HERE + "/voices"); out = {}
        for n, v, t, *_ in L: LP.SAID[n] = [x.strip() for x in t.replace("? ", "?|").replace(". ", ".|").split("|")]; q = LP.Line(n, 0.); out[n] = [[round(x, 3), round(y, 3), c] for x, y, c in q.seq]; print(n, "".join(c for _, _, c in q.seq))
        json.dump(out, open(D + "/lips.json", "w"))
    elif MODE == ["track"]:
        a = np.zeros(int(AT["12b"] * 48000), np.float32); end = 0
        for n, t in sorted(TIMES.items(), key=lambda q: q[1]): x, _ = sf.read("%s/%s.wav" % (D, n), dtype="float32"); i = int(t * 48000); a[i:i + len(x)] += x; print("%5.2f-%5.2f  gap %.2f  %s" % (t, t + len(x) / 48000, t - end, n)); end = t + len(x) / 48000
        sf.write("/tmp/crisis_balsai.wav", a * 1.4, 48000)
    else:
        from kokoro_onnx import Kokoro; k = Kokoro("/tmp/kk/kokoro-v1.0.onnx", "/tmp/kkm/voices-v1.0.bin")
        for n, v, t, s, m, q, g in [z for z in L if not MODE or z[0] in MODE[0].split(",")]: a, sr = k.create(t, voice=v[0], speed=s, lang=v[1]); done(n, a, sr, m, q, g)
