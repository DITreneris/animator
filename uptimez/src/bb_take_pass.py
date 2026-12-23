"""THE BIG BANG (episode 17), P7 segment 2c: head takes on the finished board (21 Dec grill: 2.4, 4.1, 5.1, 5.4).

These shots are keys or punched clips with their bubbles, cards and shadows already in the board's frames, so the take
is done on the board's own frames, after everything else: each person's head (an ellipse round it, cut at the neck) is
turned about the neck as a take, and the thin sliver it uncovers is filled from the picture round it (inpainted; at
these angles a few pixels wide). Bubbles stay where they are (never inside an ellipse). Nothing is redrawn.

  python3 bb_take_pass.py <board.mp4> <out.mp4>
"""
import json
import math
import os
import subprocess
import sys

import cv2
import numpy as np

FPS = 30


def bump(t, t0, up, down, peak):
    if t < t0:
        return 0.0
    u = t - t0
    if u < up:
        v = u / up
        return peak * v * v * (3 - 2 * v)
    v = min(1.0, (u - up) / down)
    return peak * (1 - v * v * (3 - 2 * v))


def hold(t, t0, up, peak):
    """0 -> peak by t0+up, then held"""
    return bump(t, t0, up, 1e9, peak)


# who: (centre, axes, neck) at 540; take(t) -> degrees (+ = counter-clockwise on screen)
# 2.4 (1.3 s): the Client's eyes go watch, Don, watch (B.SPLIT thirds): his head dips to the watch, comes up to Don
#   with a small lift of the chin, and drops back to the watch, slower (bored)
# 4.1 (1.4 s): Sofía, "I can approve that." (0.3-1.36): on "approve" she tips her head, pleased with herself, and holds
# 5.1 (1.8 s): the Client, "Unplug it." (0.4-1.28): a nod down on "-plug" (the order), settles; Don (shocked in the
#   middle third) jerks his head back as it lands and holds it
# 5.4 (1.2 s): Don's eyes go page, Father (left), page: his head turns with them a little, a beat behind
HEADS = {
    "2.4": [dict(who="Client", c=(130, 330), ax=(118, 128), neck=(135, 452),
                 take=lambda t: -hold(t, 0.05, 0.18, 5.0) + hold(t, 0.48, 0.12, 7.0) - hold(t, 0.92, 0.30, 6.0))],
    "4.1": [dict(who="Sofía", c=(432, 505), ax=(80, 95), neck=(420, 556),
                 take=lambda t: hold(t, 0.62, 0.16, 5.0) - hold(t, 0.80, 0.18, 1.5))],
    "5.1": [dict(who="Client", c=(105, 220), ax=(78, 84), neck=(108, 292),
                 take=lambda t: -bump(t, 0.70, 0.10, 0.30, 5.0) - hold(t, 1.1, 0.3, 1.0)),
            dict(who="Don", c=(440, 428), ax=(58, 60), neck=(440, 480),
                 take=lambda t: hold(t, 0.80, 0.07, 6.0) - hold(t, 0.95, 0.25, 2.5))],
    "5.4": [dict(who="Don", c=(190, 470), ax=(150, 158), neck=(190, 612),
                 take=lambda t: hold(t, 0.55, 0.18, 4.0) - hold(t, 0.85, 0.2, 4.0))],
}


HERE = os.path.dirname(os.path.abspath(__file__))
MASKS = os.path.join(HERE, "..", "the-big-bang", "runway", "takes2")


def plate_path(sid, who):
    return os.path.join(MASKS, "headplate_%s_%s.png" % (sid.replace(".", "_"), who.replace("í", "i")))


ELL_GROW = 1.35     # v2 (21 Dec, Tomas: "Don galva blogai iškirpta", "Client galvos judesys matosi"): the ellipse only
                    # bounds the head from the room; the silhouette decides, so headset, ears and hair turn whole


def mask_path(sid, who):
    return os.path.join(MASKS, "headmask_%s_%s.png" % (sid.replace(".", "_"), who.replace("í", "i")))


def masks():
    """each take head's silhouette (540, as the board's frame shows it): the shot's key drawn with and without that
    person (clean renders), the difference, inside the head's ellipse above the neck; punched as the board punches"""
    sys.path.insert(0, HERE); os.chdir(HERE)
    import bb_talkboard3 as T
    T.setup()
    import bb_talkboard as B
    import bb_shots as P
    import bb_v6
    import bb_board_hands as H
    key = H.ORIG_KEY[0] or B.key_image                   # the rigs only (heads); the cut-out hands are not needed
    keep = P._cast_fn

    def arr(img):
        w, h = img.get_width(), img.get_height()
        return np.ndarray((h, img.get_stride() // 4, 4), np.uint8, img.get_data())[:, :w, :3].copy()
    os.makedirs(MASKS, exist_ok=True)
    for sid, hds in HEADS.items():
        B.PHASE[0] = (B.SPLIT.get(sid) or ["e0"])[0]
        H.NO_PAPER[0] = True
        full = arr(key(sid)[0])
        for hd in hds:
            P._cast_fn = lambda who, mark, look, _w=hd["who"]: (lambda k: None) if who == _w else keep(who, mark, look)
            try:
                wo = arr(key(sid)[0])
            finally:
                P._cast_fn = keep
            m = (np.abs(full.astype(int) - wo.astype(int)).max(2) > 8).astype(np.uint8) * 255
            pl = wo.copy()                                          # the room without this person: the fill
            if sid in T.MUG_KEYS:
                pl = bb_v6.unmug(pl[..., ::-1].copy())[..., ::-1].copy()
            if sid in T.PUNCH_V6:                                   # as the board's v6 key: punched in
                z, cx, cy = T.PUNCH_V6[sid]
                m = bb_v6.punch(np.dstack([m] * 3), z, cx, cy)[..., 0]
                pl = bb_v6.punch(pl[..., ::-1].copy(), z, cx, cy)[..., ::-1].copy()
            cv2.imwrite(plate_path(sid, hd["who"]), pl)
            m = cv2.morphologyEx((m > 127).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
            cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
            cv2.drawContours(m, cs, -1, 1, -1)
            e = np.zeros_like(m)
            cv2.ellipse(e, hd["c"], (int(hd["ax"][0] * ELL_GROW), int(hd["ax"][1] * ELL_GROW)), 0, 0, 360, 1, -1)
            e[int(hd["neck"][1]):, :] = 0
            hm = cv2.dilate(m & e, np.ones((3, 3), np.uint8))
            cv2.imwrite(mask_path(sid, hd["who"]), hm * 255)
            print("mask", sid, hd["who"], int(hm.sum()))
        H.NO_PAPER[0] = False


def bubbles(f):
    white = (f.min(2) > 238).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(white, 8)
    m = np.zeros(f.shape[:2], np.uint8)
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if w > 60 and 18 < h < 140 and a > 0.75 * w * h:
            m[max(0, y - 4):y + h + 16, max(0, x - 4):x + w + 4] = 1
    return m.astype(bool)


def head_take(f, hd, deg):
    if abs(deg) < 0.05:
        return f
    if "m" not in hd:
        hd["m"] = (cv2.imread(mask_path(hd["sid"], hd["who"]), 0) > 127).astype(np.uint8)
        pp = plate_path(hd["sid"], hd["who"])
        hd["pl"] = cv2.imread(pp) if os.path.exists(pp) else None
    e = hd["m"].copy()
    e &= ~bubbles(f).astype(np.uint8)
    R = cv2.getRotationMatrix2D(hd["neck"], deg, 1.0)
    W, H = f.shape[1], f.shape[0]
    img = cv2.warpAffine(f, R, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    al = cv2.warpAffine(e.astype(np.float32), R, (W, H), flags=cv2.INTER_LINEAR)
    al = np.clip((al - 0.5) * 3 + 0.5, 0, 1)                         # a crisp edge (the ink line carries it)
    ny = int(hd["neck"][1])                                          # the neck bends, it is not cut: over the last
    ramp = np.clip((ny - np.arange(H, dtype=np.float32)) / 26.0, 0, 1)[:, None]   # 26 px the turn fades to none
    al = al * ramp
    hole = ((e > 0) & (al < 0.98) & (ramp > 0.98)).astype(np.uint8)  # what the head uncovers (above the bend)
    base = f.copy()
    if hole.any():
        hz = cv2.dilate(hole, np.ones((3, 3), np.uint8)).astype(bool)
        if hd["pl"] is not None:
            base[hz] = hd["pl"][hz]                                  # the room itself, drawn clean
        else:
            base = cv2.inpaint(f, hz.astype(np.uint8) * 255, 4, cv2.INPAINT_TELEA)
    o = base.astype(np.float32) * (1 - al[..., None]) + img.astype(np.float32) * al[..., None]
    return np.clip(o, 0, 255).astype(np.uint8)


def main(src, dst, times="/tmp/bb_talkboard3/times.json"):
    tm = json.load(open(times))
    cap = cv2.VideoCapture(src)
    w, h = int(cap.get(3)), int(cap.get(4))
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "%dx%d" % (w, h),
                          "-r", str(FPS), "-i", "-", "-i", src, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264",
                          "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "copy", dst],
                         stdin=subprocess.PIPE)
    for sid_, hds in HEADS.items():
        for hd in hds:
            hd["sid"] = sid_
    spans = {sid: (int(round(tm[sid][0] * FPS)), int(round((tm[sid][0] + tm[sid][1]) * FPS))) for sid in HEADS}
    i = 0
    while True:
        ok, f = cap.read()
        if not ok:
            break
        for sid, (a, b) in spans.items():
            if a <= i < b:
                t = (i - a) / FPS
                for hd in HEADS[sid]:
                    f = head_take(f, hd, hd["take"](t))
        p.stdin.write(f.tobytes()); i += 1
    p.stdin.close(); p.wait()
    print("wrote", dst, i, "frames")


if __name__ == "__main__":
    if sys.argv[1:] == ["masks"]:
        masks()
    else:
        main(sys.argv[1], sys.argv[2])
