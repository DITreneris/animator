"""Dr. Otto, the new lines (Tomas 25 Dec: 3a A, 6c A, 6e A), same voices as before.   KOKORO_DIR=/tmp/kkm python3 wom_01_voices_v2.py [client]"""
import os, sys, numpy as np, soundfile as sf
H = os.path.dirname(os.path.abspath(__file__)); O = os.path.join(H, "voices01")
if sys.argv[1:] == ["client"]:
    sys.argv = sys.argv[:1]; UZ = os.path.abspath(os.path.join(H, "..", "..", "..", "..")); sys.path[:0] = [os.path.join(UZ, "season-2", "episodes", "01-breaking"), os.path.join(UZ, "src")]
    import e01_voices as V
    for n, t in (("client_fix_it", "Fix it by Friday."), ("client_or_i_sue", "Or I sue."), ("client_he_buys_ads", "Don. He buys ads.")): sf.write(os.path.join(O, n + ".wav"), V.voice("client", t), V.SR)
else:
    from kokoro_onnx import Kokoro
    d = os.environ.get("KOKORO_DIR", "/tmp/kkm"); k = Kokoro("/tmp/kk/kokoro-v1.0.onnx", os.path.join(d, "voices-v1.0.bin")); a, sr = k.create("An ad?", voice="am_puck", speed=.92, lang="en-us"); b, _ = sf.read(os.path.join(O, "otto_how_much.wav")); a = a[: np.nonzero(abs(a) > .012)[0][-1] + 600]; b = b[np.nonzero(abs(b) > .012)[0][0]:]; sf.write(os.path.join(O, "otto_an_ad.wav"), np.r_[a, np.zeros(int(.2 * sr)), b], sr)      # a stop between the two; "How much?" is the take he heard
    for n, t, v, q, l in (("ruby_new_idea", "New idea?", "af_sarah", 1.0, "en-us"), ("vale_new_idea", "New idea?", "bm_george", .95, "en-gb")): a, sr = k.create(t, voice=v, speed=q, lang=l); sf.write(os.path.join(O, n + ".wav"), a, sr)      # Tomas 25 Dec 16:11; vale_obviously.wav is the #0 take he approved
