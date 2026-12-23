"""WoM #1: the dry lines (Ruby af_sarah, Vale bm_george, Otto am_puck = A, Tomas's pick by ear, 23 Dec 14:54; the Client by e01_voices).   KOKORO_DIR=/tmp/kkm python3 wom_01_voices.py [client]"""
import os, sys, numpy as np, soundfile as sf
H = os.path.dirname(os.path.abspath(__file__)); O = os.path.join(H, "voices01"); os.makedirs(O, exist_ok=True)
if sys.argv[1:] == ["client"]:
    sys.argv = sys.argv[:1]; UZ = os.path.abspath(os.path.join(H, "..", "..", "..", "..")); sys.path[:0] = [os.path.join(UZ, "season-2", "episodes", "01-breaking"), os.path.join(UZ, "src")]
    import e01_voices as V
    for n, t in (("client_need_that", "I need that."), ("client_sell_him", "Sell him.")):
        sf.write(os.path.join(O, n + ".wav"), V.voice("client", t), V.SR)
else:
    from kokoro_onnx import Kokoro
    d = os.environ.get("KOKORO_DIR", "/tmp/kkm"); k = Kokoro(os.path.join(d, "kokoro-v1.0.int8.onnx") if os.path.exists(os.path.join(d, "kokoro-v1.0.int8.onnx")) else "/tmp/kk/kokoro-v1.0.onnx", os.path.join(d, "voices-v1.0.bin"))
    import shutil; shutil.copy(os.path.join(H, "voices00", "otto_how_much_am_puck.wav"), os.path.join(O, "otto_how_much.wav"))      # the very take he heard
    for n, t, v, s, l in (("ruby_teeth", "Everyone's asking about my teeth.", "af_sarah", 1.05, "en-us"), ("ruby_changed", "This man changed my life!", "af_sarah", 1.05, "en-us"), ("vale_empty_chair", "Less than an empty chair.", "bm_george", .92, "en-gb")):
        a, sr = k.create(t, voice=v, speed=s, lang=l); sf.write(os.path.join(O, n + ".wav"), a, sr)
