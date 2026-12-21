"""THE BIG BANG (episode 17): board v6 helpers (21 Dec, Tomas "tvarkom" after two outside audits of v5).

- unmug(): the yellow coffee mug on the counter sat exactly behind Don's headset in every shot of that room and read
  as a ceramic ear-cup ("mug-on-head tangent"). It is taken off the counter: its pixels (the yellow body and handle,
  their outline, the coffee inside) are filled row by row from the counter/wall just left of it (the room behind it
  is horizontal bands: blinds, wall, counter edge). Found by colour and shape: a yellow blob 12-70 px wide and
  18-80 px tall, 250-700 px down, at 540; the tape (long and thin) and the throne (large) never match.
- punch(): a closer frame on a repeated camera (same camera, same size cut after cut read as repetition):
  crop around a point and scale back to 540x960.
- clip(): a clip file run through both, written next to it as <name>_v6.mp4 (the source untouched).
"""
import os
import subprocess

import cv2
import numpy as np

YEL = ((175, 255), (115, 215), (0, 110))          # RGB ranges of the mug's yellow (and the gold light on it)


def _mug_mask(rgb):
    r, g, b = rgb[..., 0].astype(int), rgb[..., 1].astype(int), rgb[..., 2].astype(int)
    y = ((r >= YEL[0][0]) & (g >= YEL[1][0]) & (g <= YEL[1][1]) & (b <= YEL[2][1]) & (r - b > 90)).astype(np.uint8)
    h_, w_ = y.shape
    s = w_ / 540.0
    n, lab, stats, _ = cv2.connectedComponentsWithStats(y, 8)
    out = np.zeros_like(y)
    for i in range(1, n):
        x, yy, w, h, a = stats[i]
        if not (7 * s <= w <= 70 * s and 9 * s <= h <= 80 * s and a >= 35 * s * s):
            continue
        if not (250 * s <= yy <= 700 * s):
            continue
        if w > 3.2 * h or h > 4 * w:                 # the tape
            continue
        comp = (lab == i).astype(np.uint8)
        # the mug: its bbox closed (handle ring and coffee inside), then its dark outline
        x0, y0, x1, y1 = x, yy, x + w, yy + h
        box = np.zeros_like(y); box[y0:y1, x0:x1] = 1
        dark = ((r + g + b) < 260).astype(np.uint8)
        filled = cv2.morphologyEx(comp, cv2.MORPH_CLOSE, np.ones((int(9 * s) | 1, int(9 * s) | 1), np.uint8))
        hull = cv2.convexHull(np.argwhere(filled)[:, ::-1].astype(np.int32))
        hm = np.zeros_like(y); cv2.fillConvexPoly(hm, hull, 1)
        ring = cv2.dilate(hm, np.ones((int(11 * s) | 1, int(11 * s) | 1), np.uint8))
        out |= hm | (ring & dark & box | ring & dark)
    return out.astype(bool)


def unmug(rgb):
    """rgb uint8 HxWx3 -> a copy with the counter's mug taken off (no-op where none is found)"""
    m = _mug_mask(rgb)
    if not m.any():
        return rgb
    out = rgb.copy()
    skin = (out[..., 0].astype(int) > 200) & (out[..., 1].astype(int) > 160) & (out[..., 2].astype(int) > 130) & \
           (out[..., 0].astype(int) - out[..., 2].astype(int) > 40)
    grey = (np.abs(out[..., 0].astype(int) - out[..., 1].astype(int)) < 12) & \
           (np.abs(out[..., 1].astype(int) - out[..., 2].astype(int)) < 12) & (out[..., 0] > 90) & (out[..., 0] < 175)
    m &= ~(skin | grey)                                # never his head or his headset
    m = cv2.dilate(m.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool) & ~(skin | grey)
    n, lab, stats, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8), 8)
    s = rgb.shape[1] / 540.0
    for i in range(1, n):
        x, y0, w, h, a = stats[i]
        if a < 20:
            continue
        wx0, wx1 = max(0, x - int(14 * s)), max(1, x - int(4 * s))          # a window clear of the whole mug
        for yy in range(y0, y0 + h):
            cols = np.nonzero(lab[yy] == i)[0]
            if len(cols):
                out[yy, cols] = np.median(rgb[yy, wx0:wx1].reshape(-1, 3), axis=0).astype(np.uint8)
    return out


def punch(rgb, z, cx, cy):
    """a closer frame: z (>1) around (cx, cy) in 540x960 units, scaled back to the frame's size"""
    h, w = rgb.shape[:2]
    s = w / 540.0
    cw, ch = w / z, h / z
    x0 = min(max(0, cx * s - cw / 2), w - cw); y0 = min(max(0, cy * s - ch / 2), h - ch)
    crop = rgb[int(y0):int(y0 + ch), int(x0):int(x0 + cw)]
    return cv2.resize(crop, (w, h), interpolation=cv2.INTER_LANCZOS4)


def clip(src, mug=True, pz=None, a=None, b=None):
    """src mp4 -> <src>_v6.mp4: frames unmugged and/or punched (pz = (z, cx, cy)); a/b: in/out seconds"""
    out = src.replace(".mp4", "_v6.mp4")
    me = os.path.abspath(__file__)
    if os.path.exists(out) and os.path.getmtime(out) > max(os.path.getmtime(src), os.path.getmtime(me)):
        return out
    cap = cv2.VideoCapture(src); fps = cap.get(cv2.CAP_PROP_FPS) or 30
    w, h = int(cap.get(3)), int(cap.get(4))
    tmp = out.replace(".mp4", "_tmp.mp4")
    wr = cv2.VideoWriter(tmp, cv2.VideoWriter_fourcc(*"mp4v"), fps, (w, h))
    i = 0
    while True:
        ok, f = cap.read()
        if not ok:
            break
        t = i / fps; i += 1
        if (a is not None and t < a - 1e-6) or (b is not None and t >= b - 1e-6):
            continue
        rgb = f[..., ::-1]
        if mug:
            rgb = unmug(rgb)
        if pz:
            rgb = punch(rgb, *pz)
        wr.write(np.ascontiguousarray(rgb[..., ::-1]))
    wr.release()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-i", src, "-map", "0:v", "-map", "1:a?",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "15", "-pix_fmt", "yuv420p", "-c:a", "copy", out],
                   check=True)                        # the source's sound kept, if it has any
    os.remove(tmp)
    return out
