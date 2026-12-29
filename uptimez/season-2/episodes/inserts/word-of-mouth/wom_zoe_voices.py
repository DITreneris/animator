"""The Zoe film: the lines. Ruby af_sarah, Cain am_michael as in Vote for Cain; Zoe is a pick (A af_river, B af_nova, C af_kore).
    python3 wom_zoe_voices.py  -> voices_zoe/*.wav;  ... lips -> voices_zoe/lips.json"""
import os, sys, json, shutil, numpy as np, soundfile as sf
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, "voices_zoe"); os.makedirs(D, exist_ok=True); MODE = sys.argv[1:2]; sys.argv = sys.argv[:1]; sys.path.insert(0, H)
import wom_03_voices as V3; V3.D = D
R, M = ("af_sarah", "en-us"), ("am_michael", "en-us"); T = "I... don't know."
L = [("ruby_scandal", R, "Tonight, a scandal!", .95, 1.45, 0, 1.05), ("ruby_sale", R, "A politician... for sale!", .95, 1.45, 0, 1.05), ("ruby_know", R, "I know who he is.", .92, 1.35, 0, 1.), ("ruby_next", R, "And I'll tell you... on the next show!", .98, 1.45, 0, 1.05), ("ruby_witness", R, "Our witness is anonymous.", .98, 1.3, 0, 1.), ("ruby_who", R, "Who is he?", .9, 1.3, 0, 1.), ("ruby_thanks", R, "Thank you, Zoe!", .98, 1.4, 0, 1.05), ("cain_anybody", M, "Anybody know who she is?", 1., 1.3, 0, 1.),
     ("zoe_A", ("af_river", "en-us"), T, .92, 1.1, 0, .9), ("zoe_B", ("af_nova", "en-us"), T, .92, 1.15, 1, .9), ("zoe_C", ("af_kore", "en-us"), T, .92, 1.15, 1.5, .9)]
if __name__ == "__main__":
    if MODE == ["lips"]:
        os.environ["KOKORO_DIR"] = "/tmp/kkm"; sys.path[:0] = [os.path.join(H, "..", "..", "02-risen")]; import e02_lips as LP
        LP.HERE = "/tmp/zoelips"; shutil.rmtree(LP.HERE, ignore_errors=True); shutil.copytree(D, LP.HERE + "/voices"); out = {}
        for n, v, t, *_ in L: LP.SAID[n] = [t.replace("...", "")]; q = LP.Line(n, 0.); out[n] = [[round(x, 3), round(y, 3), c] for x, y, c in q.seq]; print(n, "".join(c for _, _, c in q.seq))
        json.dump(out, open(D + "/lips.json", "w"))
    else:
        from kokoro_onnx import Kokoro; k = Kokoro("/tmp/kk/kokoro-v1.0.onnx", "/tmp/kkm/voices-v1.0.bin")
        for n, v, t, s, m, q, g in L: a, sr = k.create(t, voice=v[0], speed=s, lang=v[1]); V3.done(n, a, sr, m, q, g); print(n, sf.info("%s/%s.wav" % (D, n)).duration)
