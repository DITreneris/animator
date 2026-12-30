"""Ruby "In marriage?" without the clip's wobble (Tomas 27 Dec: "nepatinka vingiuojantis judėjimas piršto pakelto").
The clip's Ruby sways as one warped picture. Here her body is ONE clean clip frame (18.0 s: eyes open, mouth shut);
only her face changes: the mouth by viseme from the clip's own open/half frames, a blink from its closed-eye frames,
each registered to the still frame on the face first. A slow push in on her face carries the shot."""
import cv2, numpy as np
import ftm_ruby_v1 as R
import gemini_talk as GT

FPS, SR, W, H = 30, 48000, 1080, 1920
T0 = 17.5 + 5 / 30            # her first frame (Suzan before it)
T_PLATE, T_OPEN, T_HALF = 18.0, 18.0 + 1 / 30, 18.2
T_SQUINT, T_SHUT = 17.5 + 6 / 30, 17.5 + 8 / 30
FACE = (250, 450, 750, 900)
EYES = (250, 555, 760, 685)
MOUTH = (270, 725, 660, 870)
BLINK_AT = 0.9                # seconds into her shot (after the word, before the cut)


def _reg(ref, img):
    x0, y0, x1, y1 = FACE
    a = cv2.cvtColor(ref[y0:y1, x0:x1], cv2.COLOR_BGR2GRAY).astype(np.float32)
    b = cv2.cvtColor(img[y0:y1, x0:x1], cv2.COLOR_BGR2GRAY).astype(np.float32)
    w = np.eye(2, 3, dtype=np.float32)
    try:
        _, w = cv2.findTransformECC(a, b, w, cv2.MOTION_EUCLIDEAN, (3, 200, 1e-6), None, 5)
    except cv2.error:
        return img
    # w maps ref-crop coords to img-crop coords; shift it to full-frame coords
    T = np.float32([[1, 0, -x0], [0, 1, -y0], [0, 0, 1]]); Ti = np.float32([[1, 0, x0], [0, 1, y0], [0, 0, 1]])
    M = (Ti @ np.vstack([w, [0, 0, 1]]) @ T)[:2]
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)


def _paste(base, src, rect, feather=10):
    x0, y0, x1, y1 = rect
    m = np.zeros(base.shape[:2], np.float32); m[y0:y1, x0:x1] = 1
    m = cv2.GaussianBlur(m, (0, 0), feather)[..., None]
    return (src * m + base * (1 - m)).astype(np.uint8)


def frames(n, audio, text="In marriage?", t_line=0.0, push=0.05):
    plate = R.frame_at(T_PLATE)
    src = {k: _reg(plate, R.frame_at(t)) for k, t in
           (("open", T_OPEN), ("half", T_HALF), ("squint", T_SQUINT), ("shut", T_SHUT))}
    mouths = [plate, _paste(plate, src["half"], MOUTH), _paste(plate, src["open"], MOUTH)]
    codes = GT.viseme_codes(np.asarray(audio, np.float64), text, t_line, n)
    out = []
    cx, cy = 500, 700
    for i in range(n):
        c = codes[i]
        im = mouths[2 if c in set("AO") else (1 if c in set("CEU") else 0)]
        b = i - int(BLINK_AT * FPS)
        if b in (0, 3):
            im = _paste(im, src["squint"], EYES)
        elif b in (1, 2):
            im = _paste(im, src["shut"], EYES)
        u = i / max(1, n - 1); u = u * u * (3 - 2 * u); s = 1 + push * u
        M = np.float32([[s, 0, cx * (1 - s)], [0, s, cy * (1 - s)]])
        out.append(cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE))
    return out
