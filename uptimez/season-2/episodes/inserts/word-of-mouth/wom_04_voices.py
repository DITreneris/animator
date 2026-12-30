"""The Official Photo: the lines in the picked voices (Ruby af_sarah C, Vale bm_george, Mike am_michael) -> voices04/*.wav, 48 kHz. Speeds fit the clips' own lines, so that their lips can stay."""
import os, sys, numpy as np, soundfile as sf
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, "voices04"); os.makedirs(D, exist_ok=True); V, M = ("bm_george", "en-gb"), ("am_michael", "en-us")
RUBY = [("ruby_pol", "This politician took the money."), ("ruby_who", "His name? After the break."), ("ruby_name", "His name is..."), ("ruby_vale", "Mr. Vale?!")]
L = [("cain_notme", M, "That's not me!", .95, 1.45, 1., 1.), ("vale_obv", V, "Obviously.", .92, 1.05, 0, 1.), ("cain_clear", M, "Clear my name, Vale!", 1., 1.45, 1., 1.), ("vale_ok", V, "OK.", .9, 1.05, 0, 1.), ("vale_red", V, "Too red.", 1., 1.05, 0, 1.), ("vale_blue", V, "Too blue.", 1., 1.05, 0, 1.), ("cain_hair", M, "Not the hair!", .82, 1.5, 1.5, 1.05), ("vale_forget", V, "Something forgettable.", .95, 1.05, 0, 1.), ("vale_nice", V, "Nice wig.", .95, 1.05, 0, 1.), ("cain_real", M, "It's REAL!", .8, 1.45, 1., 1.05)]
if __name__ == "__main__":
    sys.argv = sys.argv[:1]; os.environ["KOKORO_DIR"] = "/tmp/kkm"; sys.path[:0] = [H, os.path.join(H, "../../../ruby-tv")]
    import wom_03_voices as W3; W3.D = D; from kokoro_onnx import Kokoro; k = Kokoro("/tmp/kkm/kokoro-v1.0.onnx", "/tmp/kkm/voices-v1.0.bin")
    for n, v, t, s, m, q, g in L: a, sr = k.create(t, voice=v[0], speed=s, lang=v[1]); W3.done(n, a, sr, m, q, g)
    import ruby_tv_voices as R
    for n, t in RUBY: a = np.float32(R.ruby_give(t)); import scipy.signal as sg; a = sg.resample_poly(a, 48000, R.SR); a = a / np.sqrt((a ** 2).mean()) * .11; sf.write("%s/%s.wav" % (D, n), a / max(1, np.abs(a).max() / .97), 48000)
    for f in sorted(os.listdir(D)): x, _ = sf.read(D + "/" + f); print(f, round(len(x) / 48000, 2), "peak", round(float(np.abs(x).max()), 2))
