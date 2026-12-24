"""THE BIG BANG (episode 17), P7 segment 2c: takes on the board's held key clips by per-person layers (21 Dec, /grill-me:
"Layers where takes").

A key clip (bb_shot_keys: eyes glide, the mouth on the line, the bubble) is a flat picture. Here each frame is split
into the room alone (the plate: the same key drawn with nobody in it, no cut-out hands, the mug off as in v6) and the
person (what differs from the plate: the rig, its Gemini hands and page, its eyes and mouth as the clip drew them).
The person then moves as a take, the plate fills behind:
- breath: the whole person scaled a hair about the feet (0.6 %, ~0.3 Hz);
- body: a lift or a settle (px);
- head: turned about the neck (degrees), only the pixels above the neck and inside the head's columns.
The bubble stays where the board put it (its box and tail are never moved). Nothing is redrawn: no new face, no new
hand.
"""
import math
import os
import subprocess
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def plate(sid, unmug=True):
    """the shot's key with nobody in it (540, BGR): the board's original key drawer, the cast drawers off"""
    sys.path.insert(0, HERE)
    import bb_talkboard as B
    import bb_board_hands as H
    import rv_set_bp as S
    keep = (S._don, S._client)
    S._don = lambda *a, **k: (lambda k_: None)
    S._client = lambda *a, **k: (lambda k_: None)
    H.NO_PAPER[0] = True                                  # the props held in hands off too (the page, the pen)
    try:
        img = (H.ORIG_KEY[0] or B.key_image)(sid)[0]
    finally:
        S._don, S._client = keep
        H.NO_PAPER[0] = False
    w, h = img.get_width(), img.get_height()
    a = np.ndarray((h, img.get_stride() // 4, 4), np.uint8, img.get_data())[:, :w, :3].copy()   # BGR
    if unmug:
        import bb_v6
        a = bb_v6.unmug(a[..., ::-1].copy())[..., ::-1].copy()
    return a


def person_static(sid, pl, clip=None):
    """where the person is in this shot (540 bool): the board's key drawn with the cast vs the plate, both clean
    renders (no codec noise), plus the Gemini cut-outs' own pixels (hands, page) laid on that key"""
    import bb_talkboard as B
    import bb_board_hands as H
    from PIL import Image
    img = (H.ORIG_KEY[0] or B.key_image)(sid)[0]
    w, h = img.get_width(), img.get_height()
    a = np.ndarray((h, img.get_stride() // 4, 4), np.uint8, img.get_data())[:, :w, :3].copy()
    import bb_v6
    a = bb_v6.unmug(a[..., ::-1].copy())[..., ::-1]
    m = (np.abs(a.astype(int) - pl.astype(int)).max(2) > 10).astype(np.uint8)
    cp = os.path.join(H.G, "hands_%s_cut.png" % sid.replace(".", "_"))
    if os.path.exists(cp):
        m |= (np.asarray(Image.open(cp).convert("RGBA"))[..., 3] > 20).astype(np.uint8)
    for p_ in (H.don_page_cut(),):
        pass
    if clip is not None:                                  # and where the clip's own first frame differs from the plate
        cap = cv2.VideoCapture(clip); ok, f0 = cap.read()   # (the cut-outs' arms are wider than the rig's)
        if ok:
            m |= (np.abs(f0.astype(int) - pl.astype(int)).max(2) > 30).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    keep = np.zeros_like(m)
    for i in range(1, n):
        if st[i, cv2.CC_STAT_AREA] > 300:
            keep[lab == i] = 1
    n, lab, st, _ = cv2.connectedComponentsWithStats(keep, 8)                    # the person only: his one big piece
    if n > 1:
        keep = (lab == 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))).astype(np.uint8)
    cs, _ = cv2.findContours(keep, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)    # no holes: a white sleeve on a
    cv2.drawContours(keep, cs, -1, 1, -1)                                          # cream desk differs by < 10
    return cv2.dilate(keep, np.ones((9, 9), np.uint8)).astype(bool)


def bubble_mask(f):
    """the speech bubble's box and tail (white box with an ink rim), so it is never moved"""
    white = (f.min(2) > 238).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(white, 8)
    m = np.zeros(f.shape[:2], np.uint8)
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if w > 60 and 18 < h < 140 and a > 0.75 * w * h:              # a filled white rectangle: the box
            m[max(0, y - 4):y + h + 16, max(0, x - 4):x + w + 4] = 1   # with its rim and the tail under it
    return m.astype(bool)


def person_mask(f, pl, thr=16):
    d = np.abs(f.astype(int) - pl.astype(int)).max(2)
    m = (d > thr).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    keep = np.zeros_like(m)
    for i in range(1, n):
        if st[i, cv2.CC_STAT_AREA] > 400:
            keep[lab == i] = 1
    keep = cv2.dilate(keep, np.ones((3, 3), np.uint8))
    return keep.astype(bool)


def warp(img, a, M):
    out = cv2.warpAffine(img, M, (img.shape[1], img.shape[0]), flags=cv2.INTER_LINEAR, borderValue=0)
    al = cv2.warpAffine(a, M, (img.shape[1], img.shape[0]), flags=cv2.INTER_LINEAR, borderValue=0)
    return out, al


def run(src, pl, out, take, feet, neck, head_cols, fps=30, still=None, pmask=None, head_ell=None):
    """take(t) -> (breath scale, body dy px, head degrees); feet (x, y), neck (x, y), head_cols (x0, x1) at 540"""
    cap = cv2.VideoCapture(src)
    frames = []
    while True:
        ok, f = cap.read()
        if not ok:
            break
        frames.append(f)
    fr = out + "_frames"; os.makedirs(fr, exist_ok=True)
    for x in os.listdir(fr):
        os.remove(os.path.join(fr, x))
    for i, f in enumerate(frames):
        t = i / fps
        sc, dy, deg = take(t)
        bub = bubble_mask(f)
        pm = (pmask if pmask is not None else person_mask(f, pl)) & ~bub
        a = pm.astype(np.float32)
        a = cv2.GaussianBlur(a, (0, 0), 0.6)
        lay = f.astype(np.float32)
        head = a.copy(); head[int(neck[1]):, :] = 0                                  # the neck row: under the chin's line
        head[:, :head_cols[0]] = 0; head[:, head_cols[1]:] = 0
        if head_ell is not None:                                                     # the head only, not the room
            e = np.zeros(head.shape, np.uint8)                                       # between it and a raised arm
            cv2.ellipse(e, head_ell[0], head_ell[1], 0, 0, 360, 1, -1)
            head *= cv2.GaussianBlur(e.astype(np.float32), (0, 0), 1.0)
        body = a - head
        M_body = np.float32([[1, 0, 0], [0, sc, feet[1] * (1 - sc) + dy]])          # breath about the feet, the lift
        b_img, b_al = warp(lay, body, M_body)
        R = cv2.getRotationMatrix2D(neck, deg, 1.0)
        R = np.vstack([R, [0, 0, 1]])
        M_head = (np.vstack([M_body, [0, 0, 1]]) @ R)[:2].astype(np.float32)        # the head rides the body
        h_img, h_al = warp(lay, head, M_head)
        base = f.astype(np.float32).copy()                                          # the clip as drawn round him,
        base[pm] = pl[pm]                                                           # the plate where he stood
        o = base * (1 - b_al[..., None]) + b_img * b_al[..., None]
        o = o * (1 - h_al[..., None]) + h_img * h_al[..., None]
        cv2.imwrite(os.path.join(fr, "f%03d.png" % i), np.clip(o, 0, 255).astype(np.uint8))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", os.path.join(fr, "f%03d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", out], check=True)
    return out


def breath(t, period=3.2, amp=0.006, ph=0.0):
    return 1.0 + amp * math.sin(2 * math.pi * t / period + ph)


def bump(t, t0, up, down, peak):
    """0 -> peak by t0+up (ease), back to 0 over down"""
    if t < t0:
        return 0.0
    u = t - t0
    if u < up:
        v = u / up
        return peak * v * v * (3 - 2 * v)
    v = min(1.0, (u - up) / down)
    return peak * (1 - v * v * (3 - 2 * v))
