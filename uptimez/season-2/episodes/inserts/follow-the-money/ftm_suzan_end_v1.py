"""Suzan's last line, new: "Shaking hands. Never mine." (Tomas's pick, 26 Dec), cut from her own voice in the Ruby clip.

"shaking hands" comes from "In shaking hands." (clip 18.845-20.14), "never" and "mine" from "He never shakes mine."
(27.725-28.045 and 28.425-28.97). The shot starts on her sad face (27.23): the smile before it had no cause.
Her mouth: "shaking hands" plays the clip's talking frames 27.60-28.93 resampled to its length; "never" and "mine"
play their own frames. The baked caption is covered by a new box drawn in the clip's own style.
"""
import os
import ftm_alive_v3 as A3, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
import ftm_ruby_v1 as R

FPS, SR = R.FPS, R.SR
W, H = 1080, 1920
HERE = os.path.dirname(os.path.abspath(__file__))
T0 = 27.23                                   # first sad frame
PRE = 0.25                                   # her face before she speaks
WORDS = [("shaking hands", 18.845, 20.14, (27.60, 28.93)),
         ("never", 27.725, 28.045, (27.725, 28.045)),
         ("mine", 28.425, 28.97, (28.425, 28.97))]
GAPS = [0.30, 0.08]                          # after "hands." and between "never" and "mine"
TAIL = (28.97, 29.8)                         # closed mouth, then the clip's own end
FONT = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
LINES = ("SUZAN: Shaking hands.", "Never mine.")
CREAM, DARK, RED = (249, 236, 215), (42, 26, 20), (171, 15, 38)
FADE = int(0.008 * SR)
CLEAN_BED = os.environ.get("FTM_SUZAN_CLEAN", "1") == "1"
BED_PROFILE = (18.62, 18.84)


def plan():
    """(segments of (start s in the shot, clip audio t0, t1, clip frame t0, t1)), shot length."""
    t, segs = PRE, []
    for k, (_, a0, a1, fr) in enumerate(WORDS):
        segs.append((t, a0, a1, fr)); t += a1 - a0
        if k < len(GAPS): t += GAPS[k]
    return segs, t + (TAIL[1] - TAIL[0])


def audio():
    segs, length = plan()
    out = np.zeros(int(round(length * SR)))
    for k, (t, a0, a1, _) in enumerate(segs):
        a = R.clip_audio(a0 - 0.01, a1 + 0.01)
        if k == 0 and CLEAN_BED:                         # 27 Dec: the show's music sits under "shaking hands" only
            import noisereduce as nr                     # (-28.7 dB): take it out with its own profile (18.62-18.84)
            a = nr.reduce_noise(y=a, sr=SR, y_noise=R.clip_audio(*BED_PROFILE), stationary=True, prop_decrease=0.9)
        a[:FADE] *= np.linspace(0, 1, FADE); a[-FADE:] *= np.linspace(1, 0, FADE)
        i = int(round((t - 0.01) * SR)); out[i:i + len(a)] += a[:len(out) - i]
    return out


def caption(img):
    im = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FONT, 52)
    w = max(d.textlength(s, font=f) for s in LINES)
    pad_l, pad_r = 51, 35                    # red bar + gap, as the clip's box (277-293 bar, text at 325)
    bw = int(w + pad_l + pad_r); x0 = 538 - bw // 2; x1 = x0 + bw
    y0, y1 = 1268, 1437
    d.rectangle((min(x0, 274), y0, max(x1, 802), y1), fill=DARK)
    d.rectangle((x0 + 3, y0 + 4, x1 - 3, y1 - 4), fill=CREAM)
    d.rectangle((x0 + 3, y0 + 2, x0 + 19, y1 - 2), fill=RED)
    for k, s in enumerate(LINES):
        d.text((x0 + pad_l, 1290 + k * 68), s, font=f, fill=DARK)
    return cv2.cvtColor(np.asarray(im), cv2.COLOR_RGB2BGR)


FACES = os.environ.get("FTM_SUZAN_FACES", "1") == "1"   # 27 Dec: Tomas's Gemini faces A/B/C (0 = the clip frames)
MOUTH = (370, 1050, 710, 1250)


def _var(name):
    return cv2.resize(cv2.imread(os.path.join(HERE, "suzan", name)), (W, H), interpolation=cv2.INTER_AREA)


def _reg_to(base, img):
    a = cv2.cvtColor(base, cv2.COLOR_BGR2GRAY).astype(np.float32); g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32)
    m = np.zeros_like(a, np.uint8); m[400:650, 200:900] = 1; m[1000:1250, 150:950] = 1
    w = np.eye(2, 3, dtype=np.float32)
    try:
        _, w = cv2.findTransformECC(a, g, w, cv2.MOTION_AFFINE, (3, 200, 1e-6), m, 5)
    except cv2.error:
        return img
    return cv2.warpAffine(img, w, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)


def _paste(base, src, rect, feather=8):
    x0, y0, x1, y1 = rect
    m = np.zeros(base.shape[:2], np.float32); m[y0:y1, x0:x1] = 1
    m = cv2.GaussianBlur(m, (0, 0), feather)[..., None]
    return (src * m + base * (1 - m)).astype(np.uint8)


def frames_faces(push=0.06):
    """A (eyes aside) over "Shaking hands.", B (eyes shut) in the pause, C (eyes to us, a tear) on "Never mine."
    and after; the mouth on the words is the clip's own, registered onto the painted face; a slow push in."""
    segs, length = plan()
    A, Bf, C = _var("sz_A_look_aside.jpg"), _var("sz_B_eyes_closed.jpg"), _var("sz_C_tear.jpg")
    base = R.frame_at(27.23)
    C = _paste(C, base, (0, 230, 360, 500), 2)          # C's LIVE dot came back red: the clip's grey badge
    src = R.clip_frames(T0, R.T_END); cache = {}
    def mouth_at(ct):
        k = min(len(src) - 1, max(0, int(round((ct - T0) * FPS))))
        if k not in cache:
            cache[k] = _reg_to(base, src[k])
        return cache[k]
    s_never = segs[1][0]; e_shake = segs[0][0] + segs[0][2] - segs[0][1]
    out, n = [], int(round(length * FPS))
    for i in range(n):
        t = i / FPS
        face = A if t < e_shake + 0.06 else (Bf if t < s_never - 0.03 else C)
        fr = face
        for s0, a0, a1, (f0, f1) in segs:
            if s0 <= t <= s0 + (a1 - a0):
                ct = f0 + (t - s0) / (a1 - a0) * (f1 - f0)
                fr = _paste(face, mouth_at(ct), MOUTH)
        fr = A3.alive(fr, "suzan", t)                     # 27 Dec: she breathes, her head is never dead still
        u = i / max(1, n - 1); u = u * u * (3 - 2 * u); sc = 1 + push * u
        M = np.float32([[sc, 0, 540 * (1 - sc)], [0, sc, 950 * (1 - sc)]])
        fr = cv2.warpAffine(fr, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        out.append(caption(fr) if t >= PRE - 0.1 else fr.copy())
    return out


def frames():
    if FACES:
        return frames_faces()
    segs, length = plan()
    src = R.clip_frames(T0, R.T_END)
    def at(t): return src[min(len(src) - 1, max(0, int(round((t - T0) * FPS))))]
    out = []
    n = int(round(length * FPS))
    tail0 = length - (TAIL[1] - TAIL[0])
    for i in range(n):
        t = i / FPS; ct = T0 + min(t, PRE)
        for s, a0, a1, (f0, f1) in segs:
            if t >= s:
                u = min(1.0, (t - s) / (a1 - a0)); ct = f0 + u * (f1 - f0)
                if t > s + (a1 - a0): ct = TAIL[0]        # the gap: mouth closed
        if t >= tail0: ct = TAIL[0] + (t - tail0)
        fr = at(ct)
        out.append(caption(fr) if t >= PRE - 0.1 else fr.copy())
    return out


if __name__ == "__main__":
    import sys, soundfile as sf
    sf.write(sys.argv[1] + ".wav", audio() * 0.9, SR)
    fr = frames(); segs, length = plan()
    print("shot %.2f s, %d frames" % (length, len(fr)), [(round(s, 2)) for s, *_ in segs])
    cv2.imwrite(sys.argv[1] + ".png", fr[int((PRE + 0.6) * FPS)])
