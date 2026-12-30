"""When every sound of our lines is spoken: espeak says the same words and gives the time of each phoneme; the two recordings are laid on each other (dynamic time warping, tools/clip_lips.py's features). -> voices04/phones.json {line: [[phoneme, start s, end s], ...]}"""
import ctypes, json, os, sys, glob, subprocess, numpy as np, soundfile as sf, scipy.signal as sg
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "../../../../../tools")); import clip_lips as CL
TEXT = dict(ruby_pol="This politician took the money.", ruby_who="His name? After the break.", cain_notme="That's not me!", cain_clear="Clear my name, Vale!", vale_red="Too red.", vale_blue="Too blue.", cain_hair="Not the hair!", vale_forget="Something forgettable.", vale_nice="Nice wig.", cain_real="It's real!", ruby_name="His name is.", ruby_vale="Mister Vale?", vale_obv="Obviously.")
import espeakng_loader as E
L = ctypes.CDLL(E.get_library_path())
class ID(ctypes.Union): _fields_ = [("number", ctypes.c_int), ("name", ctypes.c_char_p), ("string", ctypes.c_char * 8)]
class EV(ctypes.Structure): _fields_ = [("type", ctypes.c_int), ("uid", ctypes.c_uint), ("text_position", ctypes.c_int), ("length", ctypes.c_int), ("audio_position", ctypes.c_int), ("sample", ctypes.c_int), ("user_data", ctypes.c_void_p), ("id", ID)]
SR = L.espeak_Initialize(2, 0, E.get_data_path().encode(), 1 | 2); CB = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.POINTER(ctypes.c_short), ctypes.c_int, ctypes.POINTER(EV))
def speak(t, lang, rate=130):
    buf, ev = [], []
    def cb(w, n, e):
        if n > 0 and w: buf.append(np.ctypeslib.as_array(w, (n,)).copy())
        i = 0
        while e[i].type != 0:
            if e[i].type == 7: ev.append((e[i].audio_position / 1000., e[i].id.string.decode("utf8", "ignore")))
            i += 1
        return 0
    f = CB(cb); L.espeak_SetSynthCallback(f); L.espeak_SetVoiceByName(lang.encode()); L.espeak_SetParameter(1, int(rate), 0); b = t.encode() + b"\0"; L.espeak_Synth(b, len(b), 0, 1, 0, 1, None, None); L.espeak_Synchronize(); return np.concatenate(buf) / 32768., ev
def trim(x, sr):
    a = np.abs(x) > .02 * np.abs(x).max(); i = np.nonzero(a)[0]; return i[0] / sr, i[-1] / sr
if __name__ == "__main__":
    out = {}
    for n, t in TEXT.items():
        lang = "en-gb" if n[:4] == "vale" else "en-us"; y, r = sf.read(os.path.join(H, "voices04", n + ".wav")); b0, b1 = trim(y, r); rate = 150.
        for _ in range(5): x, ev = speak(t, lang, rate); a0, a1 = trim(x, SR); rate = float(np.clip(rate * (a1 - a0) / (b1 - b0), 80, 400))            # espeak at our speed
        x, ev = speak(t, lang, rate); a0, a1 = trim(x, SR); rs = lambda v, s: sg.resample_poly(v, CL.SR, s); A, B = CL.features(rs(x[int(a0 * SR):int(a1 * SR)], SR)), CL.features(rs(y[int(b0 * r):int(b1 * r)], r)); D = np.sqrt(((A[:, None] - B[None]) ** 2).sum(2)); D = D / D.mean() + 6. * np.maximum(0, np.abs(np.arange(len(A))[:, None] / len(A) - np.arange(len(B))[None] / len(B)) - .06); C = np.full((len(A) + 1, len(B) + 1), 1e9); C[0, 0] = 0; P = np.zeros(C.shape, int)
        for i in range(1, len(A) + 1):
            for j in range(1, len(B) + 1): q = (C[i - 1, j - 1], C[i - 1, j] + .12, C[i, j - 1] + .12); P[i, j] = k = int(np.argmin(q)); C[i, j] = q[k] + D[i - 1, j - 1]
        i, j, m = len(A), len(B), {}
        while i > 0 and j > 0: m.setdefault(i - 1, []).append(j - 1); k = P[i, j]; i, j = (i - 1, j - 1) if k == 0 else (i - 1, j) if k == 1 else (i, j - 1)
        g = sorted(m); at = lambda s: b0 + .01 * float(np.interp((s - a0) / .01, g, [np.mean(m[k]) for k in g])); e = [(at(s), p) for s, p in ev if p and p not in ("_:", "_", "_|")]; out[n] = [[p, round(s, 3), round(e[k + 1][0] if k + 1 < len(e) else b1, 3)] for k, (s, p) in enumerate(e)]; print(n, " ".join("%s@%.1f" % (p, s * 24) for p, s, _ in out[n]), "| end %.1f" % (b1 * 24))
    json.dump(out, open(os.path.join(H, "voices04", "phones.json"), "w"), ensure_ascii=False, indent=0)
