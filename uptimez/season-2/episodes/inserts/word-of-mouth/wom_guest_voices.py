"""Be My Guest: the dry lines. Vale bm_george, Don am_onyx, Father voice B (dh_voices), Ruby af_sarah, Benny im_nicola (C, Tomas 24 Dec 09:46).   python3 wom_guest_voices.py -> voices_guest/*.wav, /tmp/Be_My_Guest_balsai.mp3"""
import os, sys, subprocess, numpy as np, soundfile as sf, scipy.signal as sg
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, "voices_guest"); V, O, F, G = ("bm_george", "en-gb"), ("am_onyx", "en-us"), ("father", "en-us"), "vale"
L = [("need", V, .98, "You need an ad."), ("found", ("im_nicola", "en-us"), 1.0, "He already found me."), ("guest", V, .92, "Be my guest."), ("ruby", V, .95, "Ruby."), ("hundred", V, .98, "A hundred a word?"), ("mmhm", ("af_sarah", "en-us"), .95, "Mm-hmm."), ("tell", V, .92, "Tell me everything."), ("finds", O, 1.08, "UptimeZ finds everyone!"),
     ("twelve", V, .92, "Twelve, six."), ("paying", O, .90, "I'm paying?!"), ("who", V, .88, "Who is?"), ("dad", O, 1.0, "My dad!"), ("what", F, .84, "What am I paying for?"), ("another", O, 1.1, "And another thing!"), ("silence", F, .84, "How much for silence?"), ("double", V, .85, "Double.")]
if __name__ == "__main__":
    from kokoro_onnx import Kokoro
    os.environ["KOKORO_DIR"] = "/tmp/kkm"; sys.path.insert(0, os.path.join(H, "..", "..", "..", "..", "src")); cwd = os.getcwd(); os.chdir(sys.path[0]); import dh_voices as DH
    k = Kokoro("/tmp/kk/kokoro-v1.0.onnx", "/tmp/kkm/voices-v1.0.bin"); os.makedirs(D, exist_ok=True); reel = []
    for n, (v, l), s, t in L:
        if v == "father":                                          # his picked voice, by its own chain
            a, sr = np.asarray(DH.father_line(t), np.float32), 48000
        else: a, sr = k.create(t.replace("UptimeZ", "Uptimes"), voice=v, speed=s, lang=l)
        q = np.nonzero(np.abs(a) > .012)[0]; a = a[max(0, q[0] - 400):q[-1] + 1500]; a = (sg.resample_poly(a, 2, 1) if sr == 24000 else a).astype(np.float32); a[-700:] *= np.linspace(1, 0, 700); a = a / np.sqrt((a ** 2).mean()) * .11; a = a / max(1, np.abs(a).max() / .89); sf.write(os.path.join(D, n + ".wav"), a, 48000); reel += [a, np.zeros(int(48000 * .55), np.float32)]; print(n, round(len(a) / 48000, 2))
    sf.write("/tmp/_r.wav", np.concatenate(reel), 48000); subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "/tmp/_r.wav", "-b:a", "192k", "/tmp/Be_My_Guest_balsai.mp3"], check=True)
