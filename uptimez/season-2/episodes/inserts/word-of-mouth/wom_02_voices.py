"""Toothgate: the lines (Tomas 26 Dec 16:19). The picked voices, their melody made wider as in Be My Guest (WORLD, f0 only).
    KOKORO_DIR=/tmp/kkm python3 wom_02_voices.py client; python3 wom_02_voices.py; python3 wom_02_voices.py lips   -> voices02/*.wav, lips.json"""
import os, sys, json, shutil, numpy as np, soundfile as sf, scipy.signal as sg
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, "voices02"); os.makedirs(D, exist_ok=True); MODE = sys.argv[1:2]; sys.argv = sys.argv[:1]
R, B, C = ("af_sarah", "en-us"), ("im_nicola", "en-us"), "client"
#    name, voice, text, what the lips say, speed, melody, semitones, gain
L = [("ruby_whose", R, "Whose tooth is this?", 1.02, 1.35, 0, 1.), ("benny_soft", B, "It was soft yesterday!", .95, 1.5, 1, 1.), ("benny_sorry", B, "Sir, I'm so sorry!", 1.05, 1.5, 1, 1.), ("benny_replace", B, "I'll replace it.", .98, 1.35, 0, 1.),
     ("client_my_tooth", C, "My tooth?", 1., 1.35, 1, 1.), ("benny_bagel", B, "The bagel.", .92, 1.3, 0, 1.), ("ruby_business", R, "And how's business?", .95, 1.35, 0, 1.), ("benny_fantastic", B, "Fantastic! I pay Uptime Zee, for findability!", .95, 1.6, 2, 1.05),
     ("benny_one", B, "There's one!", 1.0, 1.6, 2, 1.05), ("benny_another", B, "And there goes another!", 1.0, 1.6, 2.5, 1.05), ("client_back", C, "I'm coming back!", 1., 1.3, 0, 1.05), ("client_for_tooth", C, "For my tooth!", .9, 1.55, 3, 1.2),
     ("benny_repeat", B, "My first repeat customer!", .95, 1.7, 3, 1.15)]


def done(n, a, sr, mel, semi, g):
    from wom_guest_voices_v2 import act
    a = act(np.r_[np.asarray(a, np.float32), np.zeros(sr // 10, np.float32)], sr, mel, semi); q = np.nonzero(np.abs(a) > .005)[0]; a = a[max(0, q[0] - 200):q[-1] + 900]; a[-400:] *= np.linspace(1, 0, 400); a = a / np.sqrt((a ** 2).mean()) * .11 * g; a = sg.resample_poly(a, 48000, sr).astype(np.float32); a /= max(1, np.abs(a).max() / .9); sf.write("%s/%s.wav" % (D, n), a, 48000); print(n, "%.2f s" % (len(a) / 48000))


if __name__ == "__main__":
    sys.path.insert(0, H)
    if MODE == ["client"]:
        UZ = os.path.abspath(os.path.join(H, "..", "..", "..", "..")); sys.path[:0] = [os.path.join(UZ, "season-2", "episodes", "01-breaking"), os.path.join(UZ, "src")]; import e01_voices as V; S = V.sob; v_, sp, se, _ = S.CANDS[S.CLIENT]
        for n, v, t, s, m, q, g in L:
            if v == C: done(n, S.bc.norm(S.warm(S.so.pitch(S.so.dry(t, v_, sp * s), se))), V.SR, m, q, g)
    elif MODE == ["lips"]:
        os.environ["KOKORO_DIR"] = "/tmp/kkm"; sys.path[:0] = [os.path.join(H, "..", "..", "02-risen")]; import e02_lips as LP
        LP.HERE = "/tmp/toothlips"; shutil.rmtree(LP.HERE, ignore_errors=True); shutil.copytree(D, LP.HERE + "/voices"); out = {}
        for n, v, t, *_ in L: LP.SAID[n] = [x + "!" for x in t.split("! ")] if "! " in t else [t]; q = LP.Line(n, 0.); out[n] = [[round(x, 3), round(y, 3), c] for x, y, c in q.seq]; print(n, "".join(c for _, _, c in q.seq))
        json.dump(out, open(D + "/lips.json", "w"))
    else:
        from kokoro_onnx import Kokoro; k = Kokoro("/tmp/kk/kokoro-v1.0.onnx", "/tmp/kkm/voices-v1.0.bin")
        for n, v, t, s, m, q, g in L:
            if v != C: a, sr = k.create(t, voice=v[0], speed=s, lang=v[1]); done(n, a, sr, m, q, g)
