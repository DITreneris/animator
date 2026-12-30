"""Her Version: the dry lines. Ruby af_sarah, Vale bm_george (both as in Word of Mouth); oops.wav and forgive.wav are E03's own.   python3 voices_v1.py"""
import os, sys, glob, difflib
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + "/../../03-the-terrace"); from e03_voices_v1 import *
R_, V_ = ("af_sarah", "en-us"), ("bm_george", "en-gb")
L = dict(there=("I was just sitting there!", R_, (1.0, .95, 1.05)), talking=("She's talking.", V_, (.88, .92, .84)), attacked=("She attacked me!", R_, (1.0, .95, 1.05)), true=("Is that true?", V_, (.88, .84, .92)), said=("She said, oops.", R_, (.88, .84, .92)), calm=("I stayed calm.", R_, (.92, .88, .96)), back=("I got her back.", R_, (.90, .86, .94)), saved=("He saved me.", R_, (.88, .84, .92)),
         signing=("He was signing papers.", R_, (.96, .92, 1.0)), love=("Do you love him?", V_, (.88, .84, .92)), camera=("The camera does.", R_, (.84, .88, .80)), her=("And her?", V_, (.86, .90, .82)), aim=("Good aim.", R_, (.84, .88, .80)), again=("Again.", R_, (.88, .84, .92)))
if __name__ == "__main__":
    K = kokoro_onnx.Kokoro(glob.glob(D + "/*.onnx")[0], D + "/voices-v1.0.bin"); R = hear_()
    for n, (t, (v, l), sp) in L.items():
        if sys.argv[1:] and n not in sys.argv[1:]: continue
        best = None
        for s in sp:
            a = tight(K.create(t, voice=v, speed=s, lang=l)[0]); h = [hear(R, x) for x in (np.r_[np.zeros(7000), a, np.zeros(9000)], np.r_[np.zeros(2400), a, np.zeros(2400)])]; q = sum(difflib.SequenceMatcher(None, norm(t), norm(x)).ratio() for x in h) / 2
            if best is None or q > best[0] + .01: best = (q, a, s, h)
        q, a, s, h = best; print(n, s, round(len(a) / SR, 2), round(q, 2), h, flush=True); sf.write(H + "/voices/%s.wav" % n, np.clip(a / np.sqrt((a ** 2).mean()) * .1, -.95, .95).astype(np.float32), SR)
    # "Shh": the voice spells it as letters (S, H, H), so it is made of breath, half a second, then a short rest and the line
    a, _ = sf.read(H + "/voices/talking.wav"); n = int(.62 * SR); z = np.random.default_rng(4).standard_normal(n); f = np.fft.rfft(z); q = np.fft.rfftfreq(n, 1 / SR); f *= np.exp(-((q - 3300) / 1500) ** 2) + .45 * np.exp(-((q - 6200) / 1800) ** 2); z = np.fft.irfft(f, n); t = np.arange(n) / SR; z *= np.clip(t / .05, 0, 1) * np.clip((.62 - t) / .22, 0, 1); sf.write(H + "/voices/shh.wav", np.r_[z / z.std() * .055, np.zeros(int(.18 * SR)), a].astype(np.float32), SR)
