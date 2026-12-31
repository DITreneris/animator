"""Vote for Her: the twelve takes (version B, Tomas 30 Dec 16:46: from the voices alone the drama was not understood), dry, each in the voice Tomas has already picked for it. Father am_onyx + bm_george, three semitones down with WORLD (rubberband made him rasp: Tomas heard it, harmonics to noise 9.1 dB, now 11.2); Vale bm_george; Zoe B af_nova (Anonymous); Sofia af_bella; Pam A bf_emma.
Every line is made in several readings; the one Whisper hears whole wins (it checks the words, not the acting). "@": Kokoro's own letters; spelled out, Father's "her" was heard as "him" and "one" as "ones".
  KOKORO_DIR=/tmp/kkm python3 wom_vote_voices.py  -> voices_vote/*.wav, takes.json;  ... lips  -> voices_vote/lips.json (a mouth letter per 1/12 s, from the phonemes)"""
import os, sys, re, json, numpy as np, soundfile as sf, scipy.signal as sg
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, "voices_vote"); MODE = sys.argv[1:2]; sys.argv = sys.argv[:1]; sys.path.insert(0, H); SR = 48000
from wom_guest_voices_v2 import act
#     name, who, the words, readings, speeds, melody, semitones, gain
L = [("dad_star", "dad", "Make her a star.", ("Make her a star.", "Make her, a star."), (.92, .84, 1.), 1., -3, 1.),
     ("vale_sofia", "vale", "Sofía? Obviously.", ("@soʊfˈiːɐ?|Obviously.", "Sofia?|Obviously."), (.88, .95), 1.15, 0, .95),
     ("sofia_coffee", "sofia", "Just a coffee. Like normal people.", ("Just a coffee.|Like normal people.",), (1., 1.06), 1.25, 0, 1.),
     ("zoe_selfie", "zoe", "Selfie! For the show!", ("Selfie!|For the show!",), (1.02, .95), 1.25, 1, 1.),
     ("vale_vote", "vale", "Two faces. One star. Vote!", ("Two faces.|One star.|Vote!", "Two faces.|One star.|Vote."), (1., .93), 1.3, 0, 1.05),
     ("dad_vote", "dad", "Vote for her.", ("@vˈoʊt fɔːɹ hˈɜː.",), (.92, .84), 1., -3, 1.),
     ("pam_which", "pam", "Which one?", ("Which one?",), (1., .92), 1.35, 0, .9),
     ("dad_free", "dad", "It's a free vote.", ("It's a free vote.", "It's a free, vote."), (.92, .84, 1.), 1., -3, 1.),
     ("vale_and", "vale", "And the star is", ("And the star is...", "And the star is"), (.95, .88), 1.25, 0, 1.),
     ("vale_zoe", "vale", "Zoe.", ("Zoe.", "Zoey.", "@zˈoʊi."), (.9, .82), 1.1, 0, 1.),
     ("zoe_coffee", "zoe", "Your coffee.", ("Your coffee.",), (.95, 1.02), .9, 1, .95),
     ("dad_other", "dad", "Not her. The other one.", ("@nˌɑːt hˈɜː.|@ðɪ ˈʌðɚ wˈʌn.", "Not her.|@ðɪ ˈʌðɚ wˈʌn."), (.96, 1.), 1., -3, 1.)]
def model():
    from kokoro_onnx import Kokoro
    d = os.environ.get("KOKORO_DIR", "/tmp/kkm"); k = Kokoro(d + "/kokoro-v1.0.onnx", d + "/voices-v1.0.bin"); g = k.get_voice_style; return k, dict(dad=(g("am_onyx") * .55 + g("bm_george") * .45, "en-us"), vale=("bm_george", "en-gb"), zoe=("af_nova", "en-us"), sofia=("af_bella", "en-us"), pam=("bf_emma", "en-gb"))
def tight(a, sr): e = np.convolve(np.abs(a), np.ones(240) / 240, "same"); q = np.nonzero(e > e.max() * .03)[0]; return a[max(0, q[0] - 300):q[-1] + 1000]
def one(k, V, who, text, sp, mel, semi):
    o = []
    for i, p in enumerate(text.split("|")):
        a, sr = k.create(p.lstrip("@"), voice=V[who][0], speed=sp, lang=V[who][1], is_phonemes=p[0] == "@"); a = tight(a, sr)
        a = sg.resample_poly(act(a, sr, mel, semi), 2, 1)
        n = 600; a = np.asarray(a, np.float64).copy(); a[-n:] *= np.linspace(1, 0, n); o += [a] if i == 0 else [np.zeros(int(.16 * SR)), a]
    a = np.concatenate(o); return a / np.sqrt((a ** 2).mean()) * .11
def ear():
    import sherpa_onnx as so; w = "/tmp/kk/sherpa-onnx-whisper-base.en/base.en-"; r = so.OfflineRecognizer.from_whisper(encoder=w + "encoder.int8.onnx", decoder=w + "decoder.int8.onnx", tokens=w + "tokens.txt", num_threads=4)
    def hear(a, pad): s = r.create_stream(); b = sg.resample_poly(a, 1, 3).astype(np.float32); z = np.zeros(int(pad * 16000), np.float32); s.accept_waveform(16000, np.concatenate([z, b, z])); r.decode_stream(s); return s.result.text.strip()
    return hear
def lips():
    os.environ.setdefault("KOKORO_DIR", "/tmp/kkm"); import shutil; sys.path[:0] = [os.path.join(H, "..", "..", "02-risen")]; import e02_lips as LP
    LP.HERE = "/tmp/votelips"; os.makedirs(LP.HERE + "/voices", exist_ok=True); out = {}
    for n, who, said, reads, *_ in L:
        shutil.copy("%s/%s.wav" % (D, n), LP.HERE + "/voices/"); q = [x for x in re.split(r"(?<=[.!?])\s+", said)]; LP.SAID[n] = q if len(q) == reads[0].count("|") + 1 else [said]; out[n] = [[round(x, 3), round(y, 3), c] for x, y, c in LP.Line(n, 0.).seq]; print(n, "".join(c for _, _, c in out[n]))
    json.dump(out, open(D + "/lips.json", "w"))
if __name__ == "__main__" and MODE == ["lips"]: lips()
elif __name__ == "__main__":
    os.makedirs(D, exist_ok=True); k, V = model(); hear = ear(); w = lambda t: re.sub(r"[^a-z ]", "", t.lower().replace("í", "i").replace("zoey", "zoe").replace("sophia", "sofia").replace("2", "two").replace("1", "one")).split(); T = {}
    for n, who, said, reads, speeds, mel, semi, g in L:
        best = None
        for t in reads:
            for sp in speeds:
                a = one(k, V, who, t, sp, mel, semi); h = [hear(a, p) for p in (0., .3, .6)]; ok = sum(w(x) == w(said) for x in h)
                if best is None or ok > best[0]: best = (ok, a, t, sp, h)
                if best[0] == 3: break
            if best[0] == 3: break
        ok, a, t, sp, h = best; a = a * g; a = a / max(1, np.abs(a).max() / .9); sf.write("%s/%s.wav" % (D, n), a, SR); T[n] = dict(who=who, said=said, read=t, speed=sp, heard="%d/3" % ok, s=round(len(a) / SR, 2)); print(n, T[n]["s"], T[n]["heard"], t, sp, h if ok < 3 else "")
    json.dump(T, open(D + "/takes.json", "w"), indent=1); print("total", round(sum(x["s"] for x in T.values()), 2))
