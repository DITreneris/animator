"""Be My Guest: the opening's lines, acted: the same picked voices, their own melody made wider (WORLD, f0 only), words leaned on, pauses.   -> voices_guest_v2/*.wav"""
import os, numpy as np, soundfile as sf, scipy.signal as sg, pyworld as pw
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, "voices_guest_v2"); V, O, B = ("bm_george", "en-gb"), ("am_onyx", "en-us"), ("im_nicola", "en-us")
#     name, voice, [(text, speed, melody, semitones, gain, pause after)]
L = [("need", V, [("Benny, you need an ad.", 1.02, 1.35, 0, 1., 0)]),
     ("payhim", B, [("@mˈɪstəɹ vˈAl, ˌI ɔlɹˈɛdi pˈAd dˈɑn!", 1.05, 1.45, 0, 1., 0)]),
     ("podcast", V, [("@dˈɒn, kˈʌm ɒn mI pˈɒdkɑːst.", 1.0, 1.45, 1, 1., 0)]),
     ("free", O, [("For free?!", .92, 1.7, 2.5, 1.1, 0)]),
     ("hello", V, [("@həlˈQ. ðɪs ɪz mˈɪstə vˈAl. wˈɜːd əv mˈWθ.", 1.1, 1.35, 0, 1., 0)]),
     ("today", V, [("@tədˈAz ɡˈɛst, dˈɒn, fɹɒm ˈʌptImz.", 1.1, 1.4, 0, 1., 0)]),
     ("hundred", V, [("@ˌI fˈWnd ɐ ɡˈɛst.", 1.0, 1.4, 0, 1., 0)]),
     ("twelve", V, [("@twˈɛlv ɡɹˈand, ɹˈuːbi.", 1.0, 1.35, 0, 1., 0)]),
     ("mmhm", ("af_sarah", "en-us"), [("@ˈO, bˈY!", .85, 1.4, 0, 1., 0)]),
     ("paying", O, [("@ˌI æm nˈɑt pˈAɪŋ!", .88, 1.4, 1, 1.1, 0)]),
     ("guest", V, [("Be... my guest.", .84, 1.3, -1, .95, 0)])]
def act(y, sr, mel, semi):
    y = y.astype(np.float64); f, t = pw.harvest(y, sr); s = pw.cheaptrick(y, f, t, sr); a = pw.d4c(y, f, t, sr); v = f > 0
    if v.any(): m = np.exp(np.log(f[v]).mean()); f[v] = np.clip(m * (f[v] / m) ** mel * 2 ** (semi / 12.), 55, 420)
    return pw.synthesize(f, s, a, sr).astype(np.float32)


if __name__ == "__main__":
    from kokoro_onnx import Kokoro
    k = Kokoro("/tmp/kk/kokoro-v1.0.onnx", "/tmp/kkm/voices-v1.0.bin"); os.makedirs(D, exist_ok=True)
    for n, (v, l), P in L:
        o = []
        for t, s, mel, semi, g, p in P:
            a, sr = k.create(t.lstrip("@"), voice=v, speed=s, lang=l, is_phonemes=t[0] == "@");   # "@": Kokoro's own letters, espeak's "oy" comes out as "bye"
            a = act(a, sr, mel, semi); q = np.nonzero(np.abs(a) > .012)[0]; a = a[max(0, q[0] - 200):q[-1] + 700]; a[-300:] *= np.linspace(1, 0, 300); o += [a / np.sqrt((a ** 2).mean()) * .11 * g, np.zeros(int(p * sr), np.float32)]
        a = sg.resample_poly(np.concatenate(o), 2, 1).astype(np.float32); a = a / max(1, np.abs(a).max() / .9); sf.write("%s/%s.wav" % (D, n), a, 48000); print(n, "%.2f s" % (len(a) / 48000))
