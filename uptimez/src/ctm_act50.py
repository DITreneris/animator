"""Coming to the Meeting, fix process step 2 (1 Jan 2027, Tomas picked "Vaidyba riguose"): acting in the rigs.

The building shots are code rigs on code sets (bld_staging.DRAW through bld_blocking.shot3_fn, bld_rooms.render), and the
Gemini hands are pasted inside each rig's draw (ctm_big_hands). So a whole figure can move here, hands and all: a lean
about the feet and a breath (scale up from the feet), pose to pose at 12 drawings a second (rules-motion §1, §5b, §5c,
§7; acting.py's tables are the model). Nothing painted is bent: only a whole code figure is turned or scaled.

  python3 ctm_act50.py 1.5b        the pilot: animatic/ctm_motion_1_5b_act.mp4 + a 12 fps strip in /tmp/act50/
"""
import math
import os
import subprocess
import sys

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "coming-to-the-meeting", "animatic")
FPS, DRAWINGS = 30, 12


def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def keys(t, table):
    """table: [(s, value)] pose to pose; the value at drawing time t (eased between keys, held after the last)"""
    if t <= table[0][0]:
        return table[0][1]
    for (t0, v0), (t1, v1) in zip(table, table[1:]):
        if t < t1:
            return v0 + (v1 - v0) * ease((t - t0) / (t1 - t0))
    return table[-1][1]


def breath(t, phase=0.0, amp=0.005, period=3.5):   # 0.012 lifted a face 7 px off its tail
    return 1.0 + amp * 0.5 * (1 - math.cos(2 * math.pi * t / period + phase))


def wrapped(who, draw, pose):
    """a DRAW entry drawn through the canon lean (uptimez src/lean.py: the finished figure bent from the hip, the head
    after it, height squashed about the feet), so the rig's own Gemini hands go with the body. pose() -> (body deg,
    head deg, height); + to the screen's right"""
    import lean

    def f(k, x, y, s, look=(0, 0)):
        b, h, z = pose()
        o, bend = lean.lean(k, lambda: draw(k, x, y, s, look=look), (x, y), [(0, b, h, z), (1, b, h, z)], 1.0, margin=120)
        BENDS[who] = (bend, k.c.get_matrix())
        return o
    return f


BENDS = {}          # who -> (lean.Bend, the cairo matrix) of the drawing just made: where a face point went


# shot -> (the shot's source (as its still was made), its mood, length s, {who: pose table}, extra per-drawing keys)
def shot_15b():
    import bld_blocking as B
    import bld_rooms as R
    B.CAMS3["S0"] = ("lobby", R.Cam(3.5, 5.4, (0, 1), f=B.MED), "1.5b")
    src = dict(id="1.5b", t=2.5, open=0.0, hands="sofia: quiet, quiet", cam="S0", who=[("sofia", (3.85, 7.35), B.DISP)])
    # "Charming." at 0.31-0.81 s (the take 0.58 s), dry, after the doors shut on her: a small wind-up, the body and
    # then the head tilt away with the word, chin up (height), held, eased half back (lean.py keys: s, body, head, height)
    # tried first: body and head the same way (-3/-6): her face slid 12 px under the bubble's tip, onto the eye; a
    # counter-tilt (body 4, head -5.5) slid it 13 px the other way. Measured: the mouth moves ~3.5 px per degree of
    # body and ~0.3 px per degree of head. So the head acts (a tilt away with the word, chin up) and the body only
    # balances it, the mouth staying within ~2 px of the tail's tip
    # 1 Jan (Tomas "Tinka"): the tilt slower and bigger so it reads as one act (> 0.25 s), the return longer
    lean = [(0.0, 0, 0, 1.0), (0.12, 0.3, -2.5, 0.99), (0.58, -0.9, 12.0, 1.008), (0.7, -0.9, 11.0, 1.0),
            (0.9, -0.9, 10.0, 1.0), (1.30, -0.4, 3.5, 1.0)]
    lits = [(0.0, 2), (0.87, 3)]
    return src, "lobby", 1.3, {"sofia": (lean, 0.4)}, lits


def shot_22b():
    import bld_blocking as B
    import bld_rooms as R
    B.CAMS3["S22b"] = ("lobby", R.Cam(3.5, 5.6, (0, 1), f=B.MED), "2.2b")
    src = dict(id="2.2b", t=2.4, open=1.0, hands="gemini", cam="S22b",
               who=[("sofia", (3.0, 7.15), (3.95, 7.25, 1.9)), ("client", (3.95, 7.25), (3.0, 7.15, 1.6))])
    # the Client "Going up?" (0.17-0.92 s): his head tips toward her (screen left) over 0.3 s, held; she "Professionally,
    # yes." (1.45-2.99 s): chin up, her head tips away from him, held. Bodies only balance (the tails stay on the faces)
    # (first try: head 10 degrees moved his mouth 18 px and hers 14 px up: the tails off the faces; now ~5 px at most)
    # (M4 wanted one act over 0.25 s: the moves slower, and the Client turns back to the doors as she answers)
    client = [(0.0, 0, 0, 1.0), (0.05, 0.1, 1.5, 0.995), (0.50, -0.4, -6.5, 1.004), (0.62, -0.4, -6.0, 1.0),
              (1.40, -0.4, -6.0, 1.0), (1.95, 0.1, 1.5, 1.0), (3.2, 0.1, 1.5, 1.0)]
    sofia = [(0.0, 0, 0, 1.0), (1.3, 0, 0, 1.0), (1.4, 0.2, 1.5, 0.995), (1.85, -0.3, -8.0, 1.006), (1.97, -0.3, -7.5, 1.0),
             (2.7, -0.3, -7.5, 1.0), (3.2, -0.1, -3.0, 1.0)]
    lits = [(0.0, 4), (0.8, 3), (1.6, 2), (2.4, 1)]
    return src, "lobby", 3.2, {"client": (client, 1.9), "sofia": (sofia, 0.3)}, lits


def shot_23c():
    import bld_blocking as B
    import bld_rooms as R
    import ctm_scenes as CS
    B.CAMS3["B3w"] = ("car", R.Cam(0.75, -1.0, (0, 1), eye=1.6, f=B.CAMS3["B3"][1].f), "2.3c wide")
    src = dict(CS.shot_src("2.3c"), cam="B3w"); src.pop("patch", None)
    # "After you." (0.22-1.0 s): the Client's small courtly nod toward her (screen left), held; "I know." (1.51-2.02 s):
    # Sofía's chin up, head away from him, held to the cut
    client = [(0.0, 0, 0, 1.0), (0.1, 0.1, 1.0, 0.995), (0.45, -0.4, -5.5, 0.994), (0.6, -0.4, -5.0, 0.996),
              (1.3, -0.4, -5.0, 0.996), (1.6, -0.2, -2.5, 1.0), (2.4, -0.2, -2.5, 1.0)]
    sofia = [(0.0, 0, 0, 1.0), (1.35, 0, 0, 1.0), (1.45, 0.2, 1.5, 0.995), (1.8, -0.3, -7.0, 1.006), (1.95, -0.3, -6.5, 1.0),
             (2.4, -0.3, -6.5, 1.0)]
    return src, "car", 2.4, {"client": (client, 1.9), "sofia": (sofia, 0.3)}, []


SHOTS = {"1.5b": shot_15b, "2.2b": shot_22b, "2.3c": shot_23c}
EDGE = {"2.3c": 30, "2.2b": 75}        # 1 Jan (Tomas: the Client's shoulder smeared in the lift): the film shifts 2.3c 30 px left
#                            (SHIFT44, the button rail) and repeated its last column; the rig is drawn this much wider and
#                            the real strip kept as ctm_motion_2_3c_act_edge.mp4 for the film to lay in (main clip unchanged)


def render(sid):
    sys.path.insert(0, HERE); os.chdir(HERE)
    import rv_board4_act1  # noqa
    import ctm_scenes as CS, bld_blocking as B, bld_rooms as R, bld_talk as T, bld_staging as ST, ctm_big_hands
    ctm_big_hands.SOFIA[0] = True; ctm_big_hands.BAG[0] = True; T.INVITE[0] = False; ctm_big_hands.install()
    src, mood, length, poses, lits = SHOTS[sid]()
    CS.EXTRA[sid] = src
    now = [0.0]
    keep = dict(ST.DRAW)
    for who, (table, ph) in poses.items():
        def pose(table=table, ph=ph):
            import lean
            b, h, z = lean.at(table, now[0])
            return b, h, z * breath(now[0], ph)
        ST.DRAW[who] = wrapped(who, keep[who], pose)
    wdir = "/tmp/act50/%s" % sid
    os.makedirs(wdir, exist_ok=True)
    nd = int(math.ceil(length * DRAWINGS))
    ew = EDGE.get(sid, 0)
    if ew:
        import cairo
        _orig = R.render

        def _wide(fn, m=None):                                          # the same drawing on a wider surface
            s_ = cairo.ImageSurface(cairo.FORMAT_RGB24, R.WF + ew, R.HF)
            c_ = cairo.Context(s_); c_.set_source_rgb(*R.C["sky"]); c_.paint(); fn(c_)
            if R.STYLE[0]:
                if m:
                    R.mood(c_, *m)
                R.kit.grain(R._K(c_), 0.06)
            return s_
        R.render = _wide
    offs = []
    try:
        for i in range(nd):
            now[0] = i / DRAWINGS
            s2 = dict(src, lit=[v for t0, v in lits if now[0] >= t0][-1]) if lits else src
            T.v5_people(True)
            try:
                R.render(B.shot3_fn(s2), B.MOOD[mood]).write_to_png(os.path.join(wdir, "d%03d.png" % i))
            finally:
                T.v5_people(False)
            import ctm_lips                                            # each face's mouth moved with the bend
            offs.append({who: [round(float(v), 2) for v in (np.array(BENDS[who][0].to(*map(np.float64, f["mouth"]))) - np.array(f["mouth"]))]
                         for who, f in ctm_lips.FACES.get(sid, {}).items() if who in BENDS})
    finally:
        ST.DRAW.clear(); ST.DRAW.update(keep)
        if ew:
            R.render = _orig
    n = int(round(length * FPS))
    fdir = wdir + "_f"
    os.makedirs(fdir, exist_ok=True)
    edir = wdir + "_e"
    if ew:
        os.makedirs(edir, exist_ok=True)
    for f in range(n):
        i = min(nd - 1, int(math.floor(f / FPS * DRAWINGS)))
        im_ = Image.open(os.path.join(wdir, "d%03d.png" % i)).convert("RGB")
        if ew:
            im_.crop((540, 0, 540 + ew, 960)).save(os.path.join(edir, "f%04d.png" % f))
            im_ = im_.crop((0, 0, 540, 960))
        im_.resize((540, 960), Image.LANCZOS).save(os.path.join(fdir, "f%04d.png" % f))
    if ew:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(edir, "f%04d.png"),
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "12", "-pix_fmt", "yuv444p",
                        os.path.join(OUT, "ctm_motion_%s_act_edge.mp4" % sid.replace(".", "_"))], check=True)
    out = os.path.join(OUT, "ctm_motion_%s_act.mp4" % sid.replace(".", "_"))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fdir, "f%04d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", out], check=True)
    import json
    json.dump(dict(drawings=DRAWINGS, offs=offs), open(out.replace(".mp4", "_faces.json"), "w"))
    print("wrote", out, n, "frames,", nd, "drawings; face offsets", offs[len(offs) // 2])
    return out


if __name__ == "__main__" and sys.argv[1] in SHOTS:
    render(sys.argv[1])


def mouth_shift(up, ac, mouth, r=22, search=30):
    """where the mouth went: the upright drawing's patch round the mouth found again in the acted one (the lean's Bend
    point gave 13 px where the picture moved 2: the face's mouth is not the rig's head point)"""
    import cv2
    x, y = int(round(mouth[0])), int(round(mouth[1]))
    pat = up[y - r:y + r, x - r:x + r]
    X0, Y0 = x - r - search, y - r - search
    win = ac[max(0, Y0):y + r + search, max(0, X0):x + r + search]
    res = cv2.matchTemplate(win, pat, cv2.TM_CCOEFF_NORMED)
    _, _, _, (bx, by) = cv2.minMaxLoc(res)
    return [float(max(0, X0) + bx - (x - r)), float(max(0, Y0) + by - (y - r))]


# ---- 1.4b (1 Jan, step 2): Father in the lift. The clip (ctm_motion_1_4_lift_watch_m2: 15 frames of 1.4a, then 1.4b's 72)
# carries Gemini watch hands, the bubble and the closing doors; the rig is drawn twice per drawing (upright and through the
# lean) and only what the lean changed is laid on the clip's frame (the watch at the chest and the bubble stay as approved).
# head only (a first try with 0.2 degrees of body laid the rig's own coded hands over the Gemini watch hands): the body
# stays, and only the head's box is taken from the acted drawing
FATHER_14B = [(0.0, 0, 0, 1.0), (0.55, 0, 0, 1.0), (1.05, 0, 7.0, 1.0), (1.55, 0, 6.5, 1.0), (1.95, 0, 0.0, 1.0), (2.4, 0, 0.0, 1.0)]   # upright again before the doors reach his face (Tomas: his face went to pieces as they shut)
HEAD_BOX_14B = (170, 360, 350, 585)     # x0, y0, x1, y1 on the clip's 540 frame: his head and hair, above the collar


def composite_14b():
    import json
    import cv2
    import copy
    sys.path.insert(0, HERE); os.chdir(HERE)
    import rv_board4_act1  # noqa
    import ctm_scenes as CS, bld_blocking as B, bld_rooms as R, bld_talk as T, bld_staging as ST, ctm_big_hands, dh_cast
    import ctm_motion as M, ctm_life50, ctm_lips, lean
    ctm_big_hands.SOFIA[0] = True; ctm_big_hands.BAG[0] = True; T.INVITE[0] = False; ctm_big_hands.install()
    clip = os.path.join(OUT, "ctm_motion_1_4_lift_watch_m2.mp4")
    cap = cv2.VideoCapture(clip); frames = []
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        frames.append(fr)
    n_a = 15
    src = CS.shot_src("1.4b")
    keep = dict(ST.DRAW)
    now = [0.0]
    ST.DRAW["father"] = wrapped("father", keep["father"], lambda: lean.at(FATHER_14B, now[0]))
    wdir = "/tmp/act50/1.4b"; os.makedirs(wdir, exist_ok=True)
    fdir = wdir + "_f"; os.makedirs(fdir, exist_ok=True)
    offs, cache = [], {}

    def draw(t, acted):
        s2 = copy.deepcopy(src); s2["open"] = M.keys_at(t, M.LIFT_KEYS["1.4b"])
        dh_cast.BLINK[0] = M.FATHER_BLINK_14B[0] <= t < M.FATHER_BLINK_14B[1]
        if not acted:
            ST.DRAW["father"] = keep["father"]
        T.v5_people(True)
        try:
            R.render(B.shot3_fn(s2), B.MOOD[B.CAMS3[s2["cam"]][0]]).write_to_png("/tmp/_a14.png")
        finally:
            T.v5_people(False); dh_cast.BLINK[0] = False
            ST.DRAW["father"] = wrapped("father", keep["father"], lambda: lean.at(FATHER_14B, now[0]))
        return cv2.resize(cv2.imread("/tmp/_a14.png"), (540, 960), interpolation=cv2.INTER_AREA)
    try:
        for f in range(len(frames)):
            base = cv2.resize(frames[f], (540, 960), interpolation=cv2.INTER_AREA)
            if f >= n_a:
                t = (f - n_a) / FPS
                i = int(math.floor(t * DRAWINGS)); now[0] = i / DRAWINGS
                if i not in cache:
                    up = draw(now[0], False); ac = draw(now[0], True)
                    m = (np.abs(up.astype(int) - ac.astype(int)).max(2) > 14).astype(np.uint8)
                    m = cv2.dilate(m, np.ones((5, 5), np.uint8))
                    hb = np.zeros_like(m); x0, y0, x1, y1 = HEAD_BOX_14B; hb[y0:y1, x0:x1] = 1; m &= hb
                    if abs(lean.at(FATHER_14B, now[0])[1]) < 0.05:       # upright: the approved clip as it was (the rig's
                        m[:] = 0                                          # own doors laid in chopped his face as they shut)
                    offs.append({"father": mouth_shift(up, ac, ctm_lips.FACES["1.4b"]["father"]["mouth"])})
                    cache[i] = (ac, m)
                ac, m = cache[i]
                m = m.copy()
                for x0, y0, x1, y1 in ctm_life50.bubbles(base):
                    m[y0:y1, x0:x1] = 0
                base = np.where(m[..., None] > 0, ac, base)
            cv2.imwrite(os.path.join(fdir, "f%04d.png" % f), base)
    finally:
        ST.DRAW.clear(); ST.DRAW.update(keep)
    out = os.path.join(OUT, "ctm_motion_1_4_lift_watch_act.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fdir, "f%04d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", out], check=True)
    json.dump(dict(drawings=DRAWINGS, offs=offs), open(os.path.join(OUT, "ctm_motion_1_4b_act_faces.json"), "w"))
    print("wrote", out, len(frames), "frames; father mouth offsets", offs[len(offs) // 2] if offs else None)


if __name__ == "__main__" and sys.argv[1] == "1.4b":
    composite_14b()


# ---- 2.5 (1 Jan, step 2): the Client asks "Is he awake?" (1.60-2.42 s). Sofía's palm is Tomas's Gemini paint laid on the
# picture (ctm_motion_2_5_palmup), so, as in 1.4b, only the Client's head box is taken from the acted drawing.
CLIENT_25 = [(0.0, 0, 0, 1.0), (1.45, 0, 0, 1.0), (1.55, 0, -1.5, 1.0), (2.0, 0, 7.0, 1.0), (2.15, 0, 6.5, 1.0), (2.7, 0, 6.5, 1.0),
             (3.3, 0, 3.0, 1.0)]     # (tried 11 degrees over 0.6 s: M4 still 0.17 s and M5 named it 12 %: kept the first)
HEAD_BOX_25 = (335, 340, 470, 505)


def head_composite(sid, clip_name, out_name, who, keys, head_box, make_src, flags=lambda: None, t0_frame=0):
    """the clip's frames, with only `who`'s head box from the rig drawn through the lean (and upright for the mask)"""
    import json
    import cv2
    sys.path.insert(0, HERE); os.chdir(HERE)
    import rv_board4_act1  # noqa
    import bld_blocking as B, bld_rooms as R, bld_talk as T, bld_staging as ST, ctm_big_hands
    import ctm_life50, ctm_lips, lean
    ctm_big_hands.SOFIA[0] = True; ctm_big_hands.BAG[0] = True; T.INVITE[0] = False; ctm_big_hands.install()
    flags()
    cap = cv2.VideoCapture(os.path.join(OUT, clip_name + ".mp4")); frames = []
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        frames.append(fr)
    src, mood = make_src()
    keep = dict(ST.DRAW); now = [0.0]
    acted = wrapped(who, keep[who], lambda: lean.at(keys, now[0]))
    fdir = "/tmp/act50/%s_f" % sid; os.makedirs(fdir, exist_ok=True)
    offs, cache = [], {}

    def draw(on):
        ST.DRAW[who] = acted if on else keep[who]
        T.v5_people(True)
        try:
            R.render(B.shot3_fn(src), B.MOOD[mood]).write_to_png("/tmp/_hc.png")
        finally:
            T.v5_people(False); ST.DRAW[who] = keep[who]
        return cv2.resize(cv2.imread("/tmp/_hc.png"), (540, 960), interpolation=cv2.INTER_AREA)
    up0 = draw(False)
    base0 = cv2.resize(frames[t0_frame], (540, 960), interpolation=cv2.INTER_AREA)
    x0, y0, x1, y1 = head_box
    print("the upright drawing against the clip, in the head box: PSNR %.1f dB" % cv2.PSNR(up0[y0:y1, x0:x1], base0[y0:y1, x0:x1]))
    try:
        for f in range(len(frames)):
            base = cv2.resize(frames[f], (540, 960), interpolation=cv2.INTER_AREA)
            if f >= t0_frame:
                t = (f - t0_frame) / FPS
                i = int(math.floor(t * DRAWINGS)); now[0] = i / DRAWINGS
                if i not in cache:
                    ac = draw(True)
                    m = (np.abs(up0.astype(int) - ac.astype(int)).max(2) > 14).astype(np.uint8)
                    m = cv2.dilate(m, np.ones((5, 5), np.uint8))
                    hb = np.zeros_like(m); hb[y0:y1, x0:x1] = 1; m &= hb
                    offs.append({who: mouth_shift(up0, ac, ctm_lips.FACES[sid][who]["mouth"])})
                    cache[i] = (ac, m)
                ac, m = cache[i]
                m = m.copy()
                for bx0, by0, bx1, by1 in ctm_life50.bubbles(base):
                    m[by0:by1, bx0:bx1] = 0
                base = np.where(m[..., None] > 0, ac, base)
            cv2.imwrite(os.path.join(fdir, "f%04d.png" % f), base)
    finally:
        ST.DRAW.clear(); ST.DRAW.update(keep)
    out = os.path.join(OUT, out_name + ".mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fdir, "f%04d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", out], check=True)
    json.dump(dict(drawings=DRAWINGS, offs=offs), open(os.path.join(OUT, "ctm_motion_%s_act_faces.json" % sid.replace(".", "_")), "w"))
    print("wrote", out, len(frames), "frames;", who, "mouth offsets", offs[len(offs) // 2] if offs else None)


def src_25():
    import ctm_scenes as CS
    src = dict(CS.shot_src("2.5"))
    src["who"] = [("client", (w[1][0], 4.42), w[2]) if w[0] == "client" else w for w in src["who"]]
    return src, "landing"


def flags_25():
    import bld_rooms as R
    R.LAND6[0] = True; R.FLOORSIGN[0] = True; R.PORTRAIT_CARD[0] = True


if __name__ == "__main__" and sys.argv[1] == "2.5":
    head_composite("2.5", "ctm_motion_2_5_palmup", "ctm_motion_2_5_act", "client", CLIENT_25, HEAD_BOX_25, src_25, flags_25)


# ---- step 3, 1.3 (1 Jan): Tomas's four laid paints, no code in-betweens. Only Father moves: his whole cut-out
# (gemini/enter_1_3_fm1/fm2.png, gemini/enter_1_3_fmask.py) is carried forward along his path on twos between the
# paints (moved and scaled as a whole, never bent, §5g). The guards come from one paint per pose: k0's pair until
# they part (k2/k3's pair after); Sofía is the render in every paint. 36 frames, as before.
KEY13 = dict(crop=(60, 300, 540, 860),
             plan=[("k0", 6), ("f1", 10), ("f2", 10), ("k3", 10)],   # frames per phase
             carry=0.42)                                             # share of the way to the next paint


def key13(name="ctm_motion_1_3_act"):
    import cv2, shutil
    G = os.path.join(HERE, "..", "coming-to-the-meeting", "gemini")
    rd = lambda n: cv2.imread(os.path.join(G, n))
    ks = [rd("enter_1_3_k%d.png" % i) for i in range(4)]
    base = rd("enter_1_3_base540_noGuards.png")
    ngf = rd("enter_1_3_base540_noGF.png")
    nk = cv2.resize(ngf[300:860, 60:540], (1200, 1400), interpolation=cv2.INTER_CUBIC)
    fm = {i: cv2.imread(os.path.join(G, "enter_1_3_fm%d.png" % i), 0) > 0 for i in (1, 2)}
    DX0 = 320                                                         # the left jamb: cabin and guards to its right
    def fill(key, m, inside, outside):
        d = cv2.dilate(m.astype(np.uint8), np.ones((21, 21), np.uint8)) > 0
        p = key.copy(); o = d.copy(); o[:, DX0:] = False; i_ = d & ~o
        p[o] = outside[o]; p[i_] = inside[i_]
        return p
    plate1 = fill(ks[1], fm[1], ks[0], nk); plate1[160:1000, 345:790] = ks[0][160:1000, 345:790]   # k0's guards
    plate2 = fill(ks[2], fm[2], ks[3], ks[3])     # k3: no Father left of the cabin, its plant
    def feet(m):
        ys, xs = np.nonzero(m); return np.array([xs.mean(), ys.max()]), ys.max() - ys.min()
    (p1, h1), (p2, h2) = feet(fm[1]), feet(fm[2])
    m3 = np.zeros_like(fm[2]); m3[284:996, 470:640] = True            # k3: his back between the guards (feet, height)
    p3, h3 = np.array([555.0, 990.0]), 990 - 330
    def carry(key, m, p, h, pn, hn, u):
        """the whole figure from paint `key` (mask m) moved u of the way toward the next paint's feet and size"""
        s = 1 + ((hn / h) - 1) * u; tgt = p + (pn - p) * u
        M = np.float32([[s, 0, tgt[0] - s * p[0]], [0, s, tgt[1] - s * p[1]]])
        fig = cv2.warpAffine(key, M, (1200, 1400), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        a = cv2.GaussianBlur(m.astype(np.float32), (5, 5), 0)
        a = cv2.warpAffine(a, M, (1200, 1400), flags=cv2.INTER_LINEAR)[..., None]
        return fig, a
    x0, y0, x1, y1 = KEY13["crop"]
    fdir = "/tmp/" + name; shutil.rmtree(fdir, ignore_errors=True); os.makedirs(fdir)
    n = 0
    for ph, nf in KEY13["plan"]:
        for f in range(nf):
            if ph == "k0":
                k = ks[0]
            elif ph == "k3":
                k = ks[3]
            else:
                u = KEY13["carry"] * (2 * (f // 2)) / max(1, nf - 2)   # on twos, 0 .. carry
                if ph == "f1":
                    fig, a = carry(ks[1], fm[1], p1, h1, p2, h2, u); pl = plate1
                else:
                    fig, a = carry(ks[2], fm[2], p2, h2, p3, h3, u); pl = plate2
                k = (fig * a + pl * (1 - a)).clip(0, 255).astype(np.uint8)
            out = base.copy()
            out[y0:y1, x0:x1] = cv2.resize(k, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)
            cv2.imwrite(os.path.join(fdir, "f%04d.png" % n), out); n += 1
    out = os.path.join(OUT, name + ".mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fdir, "f%04d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", out], check=True)
    print("wrote", out, n, "frames; feet", p1.round(), p2.round(), p3, "heights", h1, h2, h3)
    return out


if __name__ == "__main__" and sys.argv[1] == "1.3":
    key13()


# ---- step 3, 2.3b (1 Jan): the approved keys (clip ctm_motion_2_3b_back: k0 fingers meet on 6, k1 both pulled back).
# Only the Client's arm moves, as a whole cut-out (it is a figure coming in at the frame edge; moved, never bent): in
# k0 it comes the last 22 px to meet her finger; in k1, after she has pulled back, it goes again and presses 6 (he wins
# the race). Behind the arm: Tomas's clean Gemini plate (press_2_3b_clean_gemini.jpg); the sleeve runs on past the edge.
KEY23B = dict(a=(22, 0), b=(-25, -13), split=408, plan=[("a", 20), ("b", 16)])


def key23b(name="ctm_motion_2_3b_act"):
    import cv2, shutil
    G = os.path.join(HERE, "..", "coming-to-the-meeting", "gemini")
    cap = cv2.VideoCapture(os.path.join(OUT, "ctm_motion_2_3b_back.mp4")); fr = []
    while True:
        ok, im = cap.read()
        if not ok:
            break
        fr.append(im)
    k0, k1 = fr[0], fr[30]
    clean = cv2.resize(cv2.imread(os.path.join(G, "press_2_3b_clean_gemini.jpg")), (540, 960), interpolation=cv2.INTER_AREA)
    def arm(k):
        """his hand, cuff and sleeve by colour (skin, white cuff, olive sleeve), joined by their outlines, touching the
        right edge; the panel and its buttons stay out (a difference mask carried the buttons along)"""
        hsv = cv2.cvtColor(k, cv2.COLOR_BGR2HSV).astype(int)
        skin = (hsv[..., 0] >= 5) & (hsv[..., 0] <= 18) & (hsv[..., 1] > 100) & (hsv[..., 2] > 150)   # the lit 6 is hue 20-23, sat 73
        olive = (hsv[..., 0] >= 22) & (hsv[..., 0] <= 45) & (hsv[..., 1] > 60) & (hsv[..., 2] < 150)
        cuff = (hsv[..., 1] < 30) & (hsv[..., 2] > 225)
        d = skin | olive | cuff
        d[:, :KEY23B["split"]] = False; d[:380] = False; d[640:] = False
        d = cv2.morphologyEx(d.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
        n, lab, st, _ = cv2.connectedComponentsWithStats(d)
        j = 1 + int(np.argmax([st[i, 4] if st[i, 0] + st[i, 2] >= 539 else 0 for i in range(1, n)]))
        m = (lab == j).astype(np.uint8)
        m = cv2.dilate(m, np.ones((5, 5), np.uint8))                  # take the dark outline with it
        ff = m.copy(); cv2.floodFill(ff, None, (0, 0), 1); m = m | (1 - ff)
        # his shadow on the panel and wall goes with him: darker than the clean plate, grey, just beside the arm
        gk = cv2.cvtColor(k, cv2.COLOR_BGR2GRAY).astype(int); gc = cv2.cvtColor(clean, cv2.COLOR_BGR2GRAY).astype(int)
        near = cv2.dilate(m, np.ones((41, 41), np.uint8)) > 0
        sh = near & (gc - gk > 10) & (hsv[..., 1] < 45); sh[:, :KEY23B["split"] + 6] = False
        sh = cv2.morphologyEx(sh.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)) > 0
        arm_only[0] = m > 0
        m = (m > 0) | sh
        yy, xx = np.mgrid[:960, :540]                                 # the lit 6 stays on the panel: only skin of him in it
        disc = (xx - 410) ** 2 + (yy - 471) ** 2 < 13 ** 2
        m[disc & ~skin] = False
        return m
    arm_only = [None]
    def sleeve_edge(k, m):
        """the edge column the sleeve is carried on by: its buttons (dark, inside the sleeve) painted with the cloth"""
        k = k.copy(); rows = np.nonzero(m[:, 539])[0]
        if len(rows):
            r0, r1 = rows.min() + 5, rows.max() - 5
            col = k[r0:r1, 530:540].reshape(-1, 3); cloth = np.median(col[col.max(1) > 60], 0)
            for c in range(530, 540):
                dark = k[r0:r1, c].max(1) < 60
                k[r0:r1, c][dark] = cloth
        return k
    def plate(k, m):
        d = cv2.dilate(m.astype(np.uint8), np.ones((7, 7), np.uint8)) > 0
        p = k.copy(); p[d] = clean[d]; return p
    ma = arm(k0); ra = arm_only[0]; mb = arm(k1); rb = arm_only[0]
    ROWS = {id(ma): ra, id(mb): rb}
    pa, pb = plate(k0, ma), plate(k1, mb)
    def put(k, m, pl, off):
        M = np.float32([[1, 0, off[0]], [0, 1, off[1]]])
        fig = cv2.warpAffine(sleeve_edge(k, m), M, (540, 960), borderMode=cv2.BORDER_REPLICATE)
        a = cv2.GaussianBlur(m.astype(np.float32), (3, 3), 0)
        a = cv2.warpAffine(a, M, (540, 960), borderMode=cv2.BORDER_REPLICATE)
        if off[0] < -0.5:                                  # the strip opened at the edge: the sleeve carried on to it
            x0 = int(math.floor(540 + off[0])) - 1         # from a column inside its painted band (1 Jan, Tomas: the arm
            fig[:, x0:] = fig[:, x0 - 6:x0 - 5]            # ended ragged in the air, and the film's shift smeared it)
            r = cv2.warpAffine(ROWS[id(m)].astype(np.float32), M, (540, 960), borderMode=cv2.BORDER_REPLICATE)
            a[:, x0:] = r[:, x0 - 6:x0 - 5]
        a = a[..., None]
        return (fig * a + pl * (1 - a)).clip(0, 255).astype(np.uint8)
    fdir = "/tmp/" + name; shutil.rmtree(fdir, ignore_errors=True); os.makedirs(fdir); n = 0
    for f in range(20):                                   # k0: his arm comes in the last bit (on twos), meets, holds
        u = ease((2 * (f // 2)) / 8.0)
        ox, oy = KEY23B["a"]
        im = put(k0, ma, pa, (ox * (1 - u), oy * (1 - u)))
        cv2.imwrite(os.path.join(fdir, "f%04d.png" % n), im); n += 1
    for f in range(16):                                   # k1: both back; 4 frames, then he goes again and presses
        u = ease((2 * ((f - 4) // 2)) / 8.0) if f >= 4 else 0.0
        ox, oy = KEY23B["b"]
        im = put(k1, mb, pb, (ox * u, oy * u))
        cv2.imwrite(os.path.join(fdir, "f%04d.png" % n), im); n += 1
    out = os.path.join(OUT, name + ".mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fdir, "f%04d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", out], check=True)
    cv2.imwrite("/tmp/s4/arm_a.png", (ma * 255).astype(np.uint8)); cv2.imwrite("/tmp/s4/arm_b.png", (mb * 255).astype(np.uint8))
    print("wrote", out, n, "frames; arm px", ma.sum(), mb.sum())
    return out


if __name__ == "__main__" and sys.argv[1] == "2.3b":
    key23b()


# ---- step 3, 1.7 (1 Jan): the approved clip ctm_motion_1_7_heads (1080x1920; no point, the point at f12, the heads
# turned at f27, all Tomas's paints). The head turn is a swap of two paints; no in-between is drawn. What code may do: the
# guards' whole figures give the turn its accent, a dip before it and a rise onto it (snap to attention), moved as whole
# figures, never bent. Father stays as painted and lies over them (his shoulders and the pointing arm).
KEY17 = dict(rects={"gl": (50, 700, 380, 830), "gr": (645, 700, 350, 830)},
             father=[(405, 840, 675, 1560), (660, 990, 975, 1110)],    # his body; his pointing arm over the right guard
             dy={22: 6, 24: 12, 26: 12, 27: -8, 29: -3, 31: 0})        # frame: px at 1080 (held to the next key)


def key17(name="ctm_motion_1_7_act"):
    import cv2, shutil
    cap = cv2.VideoCapture(os.path.join(OUT, "ctm_motion_1_7_heads.mp4")); fr = []
    while True:
        ok, im = cap.read()
        if not ok:
            break
        fr.append(im)
    yy = np.mgrid[:1920, :1080][0]
    def guard(im, r):
        x, y, w, h = r
        hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(int); H, S, V = hsv[..., 0], hsv[..., 1], hsv[..., 2]
        m = ((V < 70) & (S < 80)) | ((H >= 4) & (H <= 22) & (S > 60) & (V > 120) & (yy < 1250)) | ((V > 200) & (S < 35))
        box = np.zeros_like(m); box[y:y + h, x:x + w] = True; m &= box
        m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))   # frame edges, thin lines out
        m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
        n, lab, st, _ = cv2.connectedComponentsWithStats(m); j = 1 + np.argmax(st[1:, 4]); m = (lab == j).astype(np.uint8)
        ff = m.copy(); cv2.floodFill(ff, None, (0, 0), 1); m = (m | (1 - ff)) > 0
        near = cv2.dilate(m.astype(np.uint8), np.ones((31, 31), np.uint8)) > 0   # the earpiece coil (thin, light)
        coil = near & box & (V > 150) & (S < 45) & (yy < 1250) & ~m
        coil = cv2.dilate(coil.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
        m = m | (coil & box)
        m[860:955, :195] = False                                      # the UPTIMEZ wall screen beside the left guard's head
        return m
    def father(im):
        """Father's own pixels (coat, hair, skin) in his boxes: he lies over the guards only where he is"""
        hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(int); H, S, V = hsv[..., 0], hsv[..., 1], hsv[..., 2]
        box = np.zeros((1920, 1080), bool)
        for x0, y0, x1, y1 in KEY17["father"]:
            box[y0:y1, x0:x1] = True
        coat = ((H <= 8) | (H >= 165)) & (S > 80) & (V > 40)
        hair = (S < 30) & (V > 120) & (V < 215) & (yy < 1000)
        skin = (H >= 4) & (H <= 22) & (S > 60) & (V > 120)
        m = (coat | hair | skin) & box
        m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((11, 11), np.uint8))
        m = cv2.dilate(m, np.ones((5, 5), np.uint8))                 # his outline
        return m > 0
    cache = {}
    def masks(f):
        key = 0 if f < 12 else (12 if f < 27 else 27)
        if key not in cache:
            cache[key] = {g: guard(fr[key], r) for g, r in KEY17["rects"].items()}
        return cache[key]
    def dy_at(f):
        d = 0
        for k in sorted(KEY17["dy"]):
            if f >= k:
                d = KEY17["dy"][k]
        return d
    fdir = "/tmp/" + name; shutil.rmtree(fdir, ignore_errors=True); os.makedirs(fdir)
    for f, im in enumerate(fr):
        d = dy_at(f)
        if d:
            fat = father(im)
            ms = masks(f); allm = ms["gl"] | ms["gr"]
            M = np.float32([[1, 0, 0], [0, 1, d]])
            moved = cv2.warpAffine(im, M, (1080, 1920), borderMode=cv2.BORDER_REPLICATE)
            mm = cv2.warpAffine(allm.astype(np.uint8), M, (1080, 1920)) > 0
            hole = (allm & ~mm & ~fat).astype(np.uint8)              # where a guard was and is no more: fill from around
            base = cv2.inpaint(im, cv2.dilate(hole, np.ones((5, 5), np.uint8)), 5, cv2.INPAINT_TELEA) if hole.any() else im
            a = cv2.GaussianBlur((mm & ~fat).astype(np.float32), (3, 3), 0)[..., None]
            out = (moved * a + base * (1 - a)).clip(0, 255).astype(np.uint8)
            out[fat] = im[fat]                                        # Father over them, as painted
        else:
            out = im
        cv2.imwrite(os.path.join(fdir, "f%04d.png" % f), out)
    out = os.path.join(OUT, name + ".mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fdir, "f%04d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", out], check=True)
    print("wrote", out, len(fr), "frames")
    return out


if __name__ == "__main__" and sys.argv[1] == "1.7":
    key17()


# ---- 1.7 with Tomas's head-turn video (1 Jan, gemini/heads_1_7_3q/video/UptimeZ_Apsauginiai.mp4: both guards on green,
# bodies still, heads turned -> front in 1.33 s at 24 fps, laid out as ctm_1_7_3q_work.png). Played backwards (front ->
# turned) at 1.5x from frame 16, after the point; the guards' heads in the whole shot come from it (no style swap at
# the turn), each registered by its body (ECC on the still suit), the old heads' left-over edges inpainted.
KEY17V = dict(start=16, speed=1.5, zone=610)            # frame the turn starts; video speed; work rows above = the head


def key17v(name="ctm_motion_1_7_act"):
    import cv2, shutil
    G = os.path.join(HERE, "..", "coming-to-the-meeting", "gemini", "heads_1_7_3q")
    def read(p):
        cap = cv2.VideoCapture(p); out = []
        while True:
            ok, im = cap.read()
            if not ok:
                return out
            out.append(im)
    vid = read(os.path.join(G, "video", "UptimeZ_Apsauginiai.mp4"))
    fr = read(os.path.join(OUT, "ctm_motion_1_7_heads.mp4"))
    work = cv2.imread(os.path.join(G, "ctm_1_7_3q_work.png"))
    gray = lambda im: cv2.GaussianBlur(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), (5, 5), 0).astype(np.float32)
    Ws = {}
    for side, (x0, x1) in {"L": (0, 960), "R": (960, 1920)}.items():
        mk = np.zeros((1080, 1920), np.uint8); mk[560:, x0:x1] = 255
        _, Ws[side] = cv2.findTransformECC(gray(work), gray(vid[-1]), np.eye(2, 3, dtype=np.float32), cv2.MOTION_AFFINE,
                                           (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), mk, 5)
    A = np.float32([[1080 / 1920, 0, 0], [0, 608 / 1080, 640]])           # work -> the 1080x1920 shot (band y 640)
    yy = np.mgrid[:1920, :1080][0]
    zone_f = 640 + KEY17V["zone"] * 608 / 1080
    def heads(vi):
        """both video heads in shot pixels: colour and alpha (green keyed, above the collar zone)"""
        col = np.zeros((1920, 1080, 3), np.float32); al = np.zeros((1920, 1080), np.float32)
        im = vid[vi]
        b, g_, r = [im[..., i].astype(int) for i in range(3)]
        key = 1.0 - np.clip(((g_ - np.maximum(r, b)) - 30) / 40.0, 0, 1)    # 1 = figure, 0 = green
        for side, (x0, x1) in {"L": (0, 960), "R": (960, 1920)}.items():
            k = np.zeros((1080, 1920), np.float32); k[:, x0:x1] = key[:, x0:x1]
            k[KEY17V["zone"]:] = 0
            k[KEY17V["zone"] - 30:KEY17V["zone"]] *= np.linspace(1, 0, 30)[:, None]
            wi = cv2.warpAffine(im, Ws[side], (1920, 1080), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP)
            wk = cv2.warpAffine(k, Ws[side], (1920, 1080), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP)
            fi = cv2.warpAffine(wi, A, (1080, 1920), flags=cv2.INTER_AREA).astype(np.float32)
            fk = cv2.warpAffine(wk, A, (1080, 1920), flags=cv2.INTER_AREA)
            col = col * (1 - fk[..., None]) + fi * fk[..., None]; al = np.maximum(al, fk)
        # despill: green edges toward neutral
        gch = col[..., 1]; cap = np.maximum(col[..., 0], col[..., 2]); col[..., 1] = np.minimum(gch, cap + 8)
        return col, al
    def old_heads(im):
        hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(int); H, S, V = hsv[..., 0], hsv[..., 1], hsv[..., 2]
        xx = np.mgrid[:1920, :1080][1]
        coilcol = ((xx >= 130) & (xx <= 162)) | ((xx >= 876) & (xx <= 914))
        m = ((V < 75) & (S < 80)) | ((H >= 4) & (H <= 17) & (S > 60) & (V > 100)) | ((V > 150) & (S < 45) & coilcol)
        box = np.zeros((1920, 1080), bool); box[680:int(zone_f), 90:380] = True; box[680:int(zone_f), 640:940] = True
        m &= box
        m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
        return cv2.dilate(m, np.ones((7, 7), np.uint8)) > 0
    fdir = "/tmp/" + name; shutil.rmtree(fdir, ignore_errors=True); os.makedirs(fdir)
    n0, sp = KEY17V["start"], KEY17V["speed"]
    for f, im in enumerate(fr):
        vi = len(vid) - 1 - int(round(max(0, f - n0) * sp * 24 / 30))
        vi = max(0, vi)
        col, al = heads(vi)
        hole = (old_heads(im) & (al < 0.5)).astype(np.uint8)
        base = cv2.inpaint(im, hole, 7, cv2.INPAINT_TELEA) if hole.any() else im
        out = (col * al[..., None] + base.astype(np.float32) * (1 - al[..., None])).clip(0, 255).astype(np.uint8)
        cv2.imwrite(os.path.join(fdir, "f%04d.png" % f), out)
    out = os.path.join(OUT, name + ".mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fdir, "f%04d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", out], check=True)
    print("wrote", out, len(fr), "frames; ECC", {k: v.round(3).tolist() for k, v in Ws.items()})
    return out


if __name__ == "__main__" and sys.argv[1] == "1.7v":
    key17v()


# ---- 3.6b with Tomas's four wipe keys (1 Jan, gemini/still_shots_video/tomas_keys_1jan/: Pam alone on green, the body
# the same in all four, only the arm and cloth move; three carry painted motion arcs, left out by keeping the figure's
# largest piece). Pose to pose, held 4 frames each, in the order that makes a circle (two and a bit wipes in 1.5 s); the
# whole of Pam from the keys (no card, as Tomas wants), registered on her still body and the stool (ECC), the old
# figure's left-over edges inpainted. No code in-betweens.
KEY36B = dict(keys=["d1e53380", "75217f2f", "bb9658cd", "269a3fe5"], hold=4,
              guess=(0.447, -420.0, 133.5))               # key -> still: scale, tx, ty (from the two bounding boxes)


def key36b(name="ctm_motion_3_6b_act"):
    import cv2, shutil
    G = os.path.join(HERE, "..", "coming-to-the-meeting")
    D = os.path.join(G, "gemini", "still_shots_video", "tomas_keys_1jan")
    film = cv2.imread(os.path.join(G, "stills", "ctm_3.6b_plain.png"))
    def cut(k):
        b, g, r = [k[..., i].astype(int) for i in range(3)]
        a = np.clip(1.0 - ((g - np.maximum(r, b)) - 25) / 40.0, 0, 1)
        fig = (a > .5).astype(np.uint8)
        n, lab, st, _ = cv2.connectedComponentsWithStats(fig); j = 1 + np.argmax(st[1:, 4])
        keep = cv2.dilate((lab == j).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
        a = a * keep
        col = k.astype(np.float32); cap = np.maximum(col[..., 0], col[..., 2]); col[..., 1] = np.minimum(col[..., 1], cap + 10)
        return col, a.astype(np.float32)
    keys = [cut(cv2.imread(os.path.join(D, n + ".jpg"))) for n in KEY36B["keys"]]
    s, tx, ty = KEY36B["guess"]
    W0 = np.float32([[s, 0, tx], [0, s, ty]])
    # refine on the still body and the stool (legs, cardigan's lower half), arm and guards out
    gk = cv2.cvtColor(keys[0][0].astype(np.uint8), cv2.COLOR_BGR2GRAY)
    gk = cv2.warpAffine(gk, W0, (540, 960)).astype(np.float32)
    gf = cv2.cvtColor(film, cv2.COLOR_BGR2GRAY).astype(np.float32)
    mk = np.zeros((960, 540), np.uint8); mk[300:700, 0:150] = 255
    _, Wr = cv2.findTransformECC(gf, gk, np.eye(2, 3, dtype=np.float32), cv2.MOTION_AFFINE,
                                 (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), mk, 5)
    A = np.vstack([Wr, [0, 0, 1]]); B = np.vstack([W0, [0, 0, 1]])
    M = (np.linalg.inv(A) @ B)[:2].astype(np.float32)   # key -> still, refined
    # the still's own Pam (to inpaint where the keys' Pam does not cover it): her colours in her box
    hsv = cv2.cvtColor(film, cv2.COLOR_BGR2HSV).astype(int)
    box = np.zeros((960, 540), bool); box[140:720, 0:260] = True
    old = box & ~((hsv[..., 1] < 40) & (hsv[..., 2] > 60) & (hsv[..., 2] < 130))      # not the grey-blue wall
    laid = []
    for col, a in keys:
        c = cv2.warpAffine(col, M, (540, 960), flags=cv2.INTER_AREA)
        al = cv2.warpAffine(a, M, (540, 960), flags=cv2.INTER_AREA)
        laid.append((c, al))
    union = np.maximum.reduce([al for _, al in laid]) > .5
    fig0 = cv2.warpAffine(keys[0][1], M, (540, 960)) > .5
    # the old Pam: the still's pixels that differ from a wall/machine estimate are hard to name; take her silhouette as
    # the keys' union grown a little, minus what the key covers at each frame
    hole_all = (cv2.dilate(union.astype(np.uint8), np.ones((9, 9), np.uint8)) > 0) & box
    # behind her arm: Tomas's Gemini plate of this shot with her arm down (gemini/clean_3_6b_gemini_src.png), registered
    # on the wall and the machine; it has no print on the glass, so the print fades as she wipes
    clean = cv2.resize(cv2.imread(os.path.join(G, "gemini", "clean_3_6b_gemini_src.png")), (540, 960), interpolation=cv2.INTER_AREA)
    mk2 = np.zeros((960, 540), np.uint8); mk2[150:330, 300:540] = 255; mk2[600:900, 130:280] = 255
    _, Wc = cv2.findTransformECC(gf, cv2.cvtColor(clean, cv2.COLOR_BGR2GRAY).astype(np.float32), np.eye(2, 3, dtype=np.float32),
                                 cv2.MOTION_TRANSLATION, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 100, 1e-6), mk2, 5)
    clean = cv2.warpAffine(clean, Wc, (540, 960), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
    glass = np.zeros((960, 540), np.float32); glass[185:330, 150:300] = 1; glass = cv2.GaussianBlur(glass, (0, 0), 6)[..., None]
    hole_all |= False
    arm_old = np.zeros((960, 540), bool); arm_old[190:320, 140:280] = True           # her painted arm and cloth in the still
    fdir = "/tmp/" + name; shutil.rmtree(fdir, ignore_errors=True); os.makedirs(fdir)
    n = 0
    for f in range(45):
        c, al = laid[(f // KEY36B["hold"]) % len(laid)]
        w = ease(f / 44.0)
        base = (film.astype(np.float32) * (1 - glass * w) + clean.astype(np.float32) * glass * w)
        plate = arm_old & (al < .5)
        base[plate] = clean[plate]
        hole = (hole_all & ~arm_old & (al < .5)).astype(np.uint8)
        base = cv2.inpaint(base.clip(0, 255).astype(np.uint8), hole, 5, cv2.INPAINT_TELEA)
        out = (c * al[..., None] + base.astype(np.float32) * (1 - al[..., None])).clip(0, 255).astype(np.uint8)
        cv2.imwrite(os.path.join(fdir, "f%04d.png" % n), out); n += 1
    out = os.path.join(OUT, name + ".mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fdir, "f%04d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", out], check=True)
    print("wrote", out, n, "frames; key->still", M.round(3).tolist())
    return out


if __name__ == "__main__" and sys.argv[1] == "3.6b":
    key36b()


# ---- 2.5 with Tomas's two Client keys (1 Jan, tomas_keys_1jan/0fb45416 the smirk, 784303e7 the doubt: the same body,
# only the head differs). The heads are laid on the approved clip ctm_motion_2_5_palmup (Sofía's palm), registered on his
# still body (ECC on the jacket), the old head's left-over edges inpainted. The smirk until just before his line, then
# the doubt for "Is he awake?" (one change, on the line). The lips follow the new heads' mouths (_faces.json offsets).
KEY25 = dict(keys=["0fb45416", "784303e7"], swap=1.45, zone=430, guess=(0.3168, 5.5, 342.0),
             mouth_key={"0fb45416": (1265, 375), "784303e7": (1262, 372)}, mouth_film=(408, 457))


def key25(name="ctm_motion_2_5_act"):
    import cv2, shutil, json
    G = os.path.join(HERE, "..", "coming-to-the-meeting")
    D = os.path.join(G, "gemini", "still_shots_video", "tomas_keys_1jan")
    cap = cv2.VideoCapture(os.path.join(OUT, "ctm_motion_2_5_palmup.mp4")); fr = []
    while True:
        ok, im = cap.read()
        if not ok:
            break
        fr.append(cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA))
    def cut(k):
        b, g, r = [k[..., i].astype(int) for i in range(3)]
        a = np.clip(1.0 - ((g - np.maximum(r, b)) - 25) / 40.0, 0, 1).astype(np.float32)
        col = k.astype(np.float32); cap_ = np.maximum(col[..., 0], col[..., 2]); col[..., 1] = np.minimum(col[..., 1], cap_ + 10)
        return col, a
    keys = {n: cut(cv2.imread(os.path.join(D, n + ".jpg"))) for n in KEY25["keys"]}
    s, tx, ty = KEY25["guess"]
    W0 = np.float32([[s, 0, tx], [0, s, ty]])
    k0 = keys[KEY25["keys"][0]]
    gk = cv2.warpAffine(cv2.cvtColor(k0[0].astype(np.uint8), cv2.COLOR_BGR2GRAY), W0, (540, 960)).astype(np.float32)
    gf = cv2.cvtColor(fr[0], cv2.COLOR_BGR2GRAY).astype(np.float32)
    mk = np.zeros((960, 540), np.uint8); mk[470:760, 300:500] = 255                  # jacket, shirt, trousers
    _, Wr = cv2.findTransformECC(gf, gk, np.eye(2, 3, dtype=np.float32), cv2.MOTION_AFFINE,
                                 (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), mk, 5)
    M = (np.linalg.inv(np.vstack([Wr, [0, 0, 1]])) @ np.vstack([W0, [0, 0, 1]]))[:2].astype(np.float32)
    laid = {}
    for n, (col, a) in keys.items():
        a = a.copy(); z = KEY25["zone"]; a[z:] = 0; a[z - 30:z] *= np.linspace(1, 0, 30)[:, None]
        laid[n] = (cv2.warpAffine(col, M, (540, 960), flags=cv2.INTER_AREA), cv2.warpAffine(a, M, (540, 960), flags=cv2.INTER_AREA))
    mapped = {n: (M @ np.array([*KEY25["mouth_key"][n], 1.0])) for n in KEY25["keys"]}
    # the old head: skin, hair and its outline above the collar in his box
    hsv = cv2.cvtColor(fr[0], cv2.COLOR_BGR2HSV).astype(int)
    zf = int(M[1, 1] * KEY25["zone"] + M[1, 2])
    box = np.zeros((960, 540), bool); box[330:zf, 350:472] = True
    warm = (hsv[..., 0] <= 25) | (hsv[..., 0] >= 165)                                  # skin, brown hair, his outline; not the navy door
    grey = (hsv[..., 1] < 35) & (hsv[..., 2] > 110) & (hsv[..., 2] < 200)             # his grey temples
    old = box & ((warm & (hsv[..., 1] > 35)) | (warm & (hsv[..., 2] < 90)) | grey)
    old = cv2.dilate(old.astype(np.uint8), np.ones((7, 7), np.uint8)) > 0
    fdir = "/tmp/" + name; shutil.rmtree(fdir, ignore_errors=True); os.makedirs(fdir)
    offs = []
    for f, im in enumerate(fr):
        n = KEY25["keys"][0] if f / FPS < KEY25["swap"] else KEY25["keys"][1]
        col, al = laid[n]
        hole = (old & (al < .5)).astype(np.uint8)
        base = cv2.inpaint(im, hole, 5, cv2.INPAINT_TELEA) if hole.any() else im
        out = (col * al[..., None] + base.astype(np.float32) * (1 - al[..., None])).clip(0, 255).astype(np.uint8)
        cv2.imwrite(os.path.join(fdir, "f%04d.png" % f), out)
    nd = int(math.ceil(len(fr) / FPS * DRAWINGS))
    for i in range(nd):
        n = KEY25["keys"][0] if i / DRAWINGS < KEY25["swap"] else KEY25["keys"][1]
        m = mapped[n]; offs.append({"client": [float(m[0] - KEY25["mouth_film"][0]), float(m[1] - KEY25["mouth_film"][1])]})
    out = os.path.join(OUT, name + ".mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fdir, "f%04d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", out], check=True)
    json.dump(dict(drawings=DRAWINGS, offs=offs), open(out.replace(".mp4", "_faces.json"), "w"))
    print("wrote", out, len(fr), "frames; mouths", {k: v.round(1).tolist() for k, v in mapped.items()})
    return out


if __name__ == "__main__" and sys.argv[1] == "2.5k":
    key25()


# ---- 3.2b: the guard's nod instead of the bow (1 Jan, Tomas: "sargybiniai jau turi savo nod reusables"). The guard
# is a code rig (bld_office s32): rig_nod's "standard" nod (3.4b's, two cold viewers 2/2), at four depths rendered by
# ctm_office_reframe (CTM_LEAN32 "0,n": no hip bend), and only the head zone's change laid on the approved still
# (ctm_3.2bnb_plain: a fresh render of the shot differs elsewhere, a mug on Don's papers). He nods once after
# "Mm… boom.", then a smaller second nod (yes, boss).
NOD32 = dict(depths=[0.0, 0.17, 0.33, 0.5, 0.67, 0.83, 1.0], cam=(448, 285, 1.6), nods=[(1.05, 1.0), (1.8, 0.8)], head=(300, 330, 480, 560))


def nod32(name="ctm_motion_3_2b_nod"):
    import cv2, shutil
    import rig_nod as RN
    G = os.path.join(HERE, "..", "coming-to-the-meeting")
    env = dict(os.environ, CTM_BARE="1", CTM_GUARD32="556", CTM_NOBADGE="1")
    ren = {}
    for n in NOD32["depths"]:
        p = "/tmp/nod32/n%s.png" % n
        if not os.path.exists(p):
            os.makedirs("/tmp/nod32", exist_ok=True)
            env["CTM_LEAN32"] = "0,%s" % n
            subprocess.run(["python3", "ctm_office_reframe.py", "3.2b", *map(str, NOD32["cam"]), p], cwd=HERE, env=env,
                           check=True, capture_output=True)
        ren[n] = cv2.imread(p).astype(np.float32)
    base = cv2.imread(os.path.join(G, "stills", "ctm_3.2bnb_plain.png")).astype(np.float32)
    x0, y0, x1, y1 = NOD32["head"]
    zone = np.zeros((960, 540), np.float32); zone[y0:y1, x0:x1] = 1
    zone = cv2.GaussianBlur(zone, (0, 0), 3)[..., None]
    fdir = "/tmp/" + name; shutil.rmtree(fdir, ignore_errors=True); os.makedirs(fdir)
    nf = 78
    for f in range(nf):
        t = math.floor(f / FPS * DRAWINGS) / DRAWINGS                 # on 12 drawings a second
        d = max([RN.depth(t, t0, down=0.22, hold=0.0, up=0.36) * amp for t0, amp in NOD32["nods"]] + [0.0])   # 3.4b pace, a little slower: M4 read 0.23 s
        n = min(NOD32["depths"], key=lambda v: abs(v - d))
        out = base + (ren[n] - ren[0.0]) * zone
        cv2.imwrite(os.path.join(fdir, "f%04d.png" % f), out.clip(0, 255).astype(np.uint8))
    out = os.path.join(OUT, name + ".mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fdir, "f%04d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", out], check=True)
    print("wrote", out, nf, "frames")
    return out


if __name__ == "__main__" and sys.argv[1] == "3.2b":
    nod32()


# ---- 2.5 with Tomas's Client video (1 Jan, gemini/still_shots_video/video/2_5_client_tomas.mp4: 1280x720, 24 fps, 10 s,
# laid out as his green keys at half size: smirk -> tilt and frown (0.8-1.7 s) -> back to the smirk (1.8-2.5 s)). The
# head zone only, as key25 (registered on the still body, old head's edges inpainted), timed so the doubt lands on "Is
# he awake?" and the smirk comes back after it. The lips follow the nose, tracked frame by frame.
KEY25V = dict(seg=[(0.0, 0.95, 0.0, 0.8), (0.95, 1.55, 0.8, 1.67), (1.55, 2.4, 1.67, 1.8), (2.4, 2.7, 1.8, 2.5), (2.7, 3.4, 2.5, 2.6)],
              zone=238, nose=(628, 154))                       # shot from, to -> video from, to (s); nose in video px


def key25v(name="ctm_motion_2_5_act"):
    import cv2, shutil, json
    G = os.path.join(HERE, "..", "coming-to-the-meeting")
    cap = cv2.VideoCapture(os.path.join(G, "gemini", "still_shots_video", "video", "2_5_client_tomas.mp4")); vid = []
    while True:
        ok, im = cap.read()
        if not ok:
            break
        vid.append(im)
    cap = cv2.VideoCapture(os.path.join(OUT, "ctm_motion_2_5_palmup.mp4")); fr = []
    while True:
        ok, im = cap.read()
        if not ok:
            break
        fr.append(cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA))
    s, tx, ty = KEY25["guess"]; k = 2576 / 1280.0
    W0 = np.float32([[s * k, 0, tx], [0, s * k, ty]])
    gk = cv2.warpAffine(cv2.cvtColor(vid[0], cv2.COLOR_BGR2GRAY), W0, (540, 960)).astype(np.float32)
    gf = cv2.cvtColor(fr[0], cv2.COLOR_BGR2GRAY).astype(np.float32)
    mk = np.zeros((960, 540), np.uint8); mk[470:760, 300:500] = 255
    _, Wr = cv2.findTransformECC(gf, gk, np.eye(2, 3, dtype=np.float32), cv2.MOTION_AFFINE,
                                 (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), mk, 5)
    M = (np.linalg.inv(np.vstack([Wr, [0, 0, 1]])) @ np.vstack([W0, [0, 0, 1]]))[:2].astype(np.float32)
    nx, ny = KEY25V["nose"]; g0 = cv2.cvtColor(vid[0], cv2.COLOR_BGR2GRAY)
    tpl = g0[ny - 22:ny + 22, nx - 22:nx + 22]
    def nose_at(im):
        g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY); r = 40
        win = g[ny - 22 - r:ny + 22 + r, nx - 22 - r:nx + 22 + r]
        res = cv2.matchTemplate(win, tpl, cv2.TM_CCOEFF_NORMED); _, _, _, p = cv2.minMaxLoc(res)
        return p[0] - r, p[1] - r
    def vtime(t):
        for a, b, va, vb in KEY25V["seg"]:
            if a <= t < b:
                return va + (vb - va) * ease((t - a) / (b - a)) if vb != va else va
        return KEY25V["seg"][-1][3]
    hsv = cv2.cvtColor(fr[0], cv2.COLOR_BGR2HSV).astype(int)
    zf = int(M[1, 1] * KEY25V["zone"] + M[1, 2])
    box = np.zeros((960, 540), bool); box[330:zf, 350:472] = True
    warm = (hsv[..., 0] <= 18) | (hsv[..., 0] >= 165)
    grey = (hsv[..., 1] < 35) & (hsv[..., 2] > 110) & (hsv[..., 2] < 200)
    old = box & ((warm & (hsv[..., 1] > 35)) | (warm & (hsv[..., 2] < 90)) | grey)
    old = cv2.dilate(old.astype(np.uint8), np.ones((7, 7), np.uint8)) > 0
    mouth0 = M @ np.array([*[v / k for v in KEY25["mouth_key"]["0fb45416"]], 1.0])
    fdir = "/tmp/" + name; shutil.rmtree(fdir, ignore_errors=True); os.makedirs(fdir)
    offs_t = []
    for f, im in enumerate(fr):
        t = f / FPS
        vi = min(len(vid) - 1, int(round(vtime(t) * 24)))
        src = vid[vi]
        b_, g_, r_ = [src[..., i].astype(int) for i in range(3)]
        a = np.clip(1.0 - ((g_ - np.maximum(r_, b_)) - 25) / 40.0, 0, 1).astype(np.float32)
        z = KEY25V["zone"]; a[z:] = 0; a[z - 6:z] *= np.linspace(1, 0, 6)[:, None]
        hv = cv2.cvtColor(src, cv2.COLOR_BGR2HSV)                          # under the chin line keep only the chin
        chin = ((hv[..., 0] >= 4) & (hv[..., 0] <= 20) & (hv[..., 1] > 60)) | (hv[..., 2] < 70)    # (skin, outline):
        chin = cv2.GaussianBlur(chin.astype(np.float32), (5, 5), 0)                                  # the collar and the
        a[212:z] *= chin[212:z]                                                                      # shirt stay the film's
        col = src.astype(np.float32); cp = np.maximum(col[..., 0], col[..., 2]); col[..., 1] = np.minimum(col[..., 1], cp + 10)
        c = cv2.warpAffine(col, M, (540, 960), flags=cv2.INTER_LINEAR); al = cv2.warpAffine(a, M, (540, 960), flags=cv2.INTER_LINEAR)
        hole = (old & (al < .5)).astype(np.uint8)
        base = cv2.inpaint(im, hole, 5, cv2.INPAINT_TELEA) if hole.any() else im.copy()
        bar = hole[330:446, 336:372] > 0                                  # the portrait's gold bar runs straight down:
        if bar.any():                                                     # carry it from the row above the hair
            base[330:446, 336:372][bar] = np.repeat(im[324:325, 336:372], 116, 0)[bar]
        out = (c * al[..., None] + base.astype(np.float32) * (1 - al[..., None])).clip(0, 255).astype(np.uint8)
        cv2.imwrite(os.path.join(fdir, "f%04d.png" % f), out)
        dx, dy = nose_at(src)
        m = M @ np.array([*[v / k for v in KEY25["mouth_key"]["0fb45416"]], 1.0]) + M[:, :2] @ np.array([dx, dy])
        offs_t.append((t, float(m[0] - KEY25["mouth_film"][0]), float(m[1] - KEY25["mouth_film"][1])))
    nd = int(math.ceil(len(fr) / FPS * DRAWINGS)); offs = []
    for i in range(nd):
        t = i / DRAWINGS; j = min(len(offs_t) - 1, int(round(t * FPS)))
        offs.append({"client": [offs_t[j][1], offs_t[j][2]]})
    out = os.path.join(OUT, name + ".mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fdir, "f%04d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", out], check=True)
    json.dump(dict(drawings=DRAWINGS, offs=offs), open(out.replace(".mp4", "_faces.json"), "w"))
    print("wrote", out, len(fr), "frames; mouth offsets range", min(o[1] for o in offs_t), max(o[1] for o in offs_t),
          min(o[2] for o in offs_t), max(o[2] for o in offs_t))
    return out


if __name__ == "__main__" and sys.argv[1] == "2.5v":
    key25v()



# ---- 2.1a after G4 (1 Jan, Tomas "A"): three cold viewers took "The Client. Of course." for his line (the only free
# place for the box is on his chest). Sofía now lowers the compact and gives him a sideways look on her line, from
# Tomas's Gemini video (gemini/still_shots_video/video/2_1a_sofia_tomas.mp4: 1280x720, 24 fps, made from
# 2_1a_sofia_work.png = this clip's frame 46). Her whole figure from the video, registered by ECC on her legs and bag,
# keyed off the green; what the old figure leaves uncovered is inpainted. Lips offsets follow her red lips per frame.
KEY21V = dict(seg=[(1.15, 1.75, 1.0, 2.35), (1.75, 3.0, 2.35, 3.3)], crop=(-99, 410), scale=1080 / 550.0)


def key21v(name="ctm_motion_2_1a_look"):
    import cv2, shutil, json
    G = os.path.join(HERE, "..", "coming-to-the-meeting")
    cap = cv2.VideoCapture(os.path.join(G, "gemini", "still_shots_video", "video", "2_1a_sofia_tomas.mp4")); vid = []
    while True:
        ok, im = cap.read()
        if not ok:
            break
        vid.append(im)
    cap = cv2.VideoCapture(os.path.join(OUT, "ctm_motion_2_1a_lift.mp4")); fr = []
    while True:
        ok, im = cap.read()
        if not ok:
            break
        fr.append(im)
    k = 1.0 / ((1280 / 1920.0) * KEY21V["scale"]); cx, cy = KEY21V["crop"]
    W0 = np.float32([[k, 0, cx], [0, k, cy]])                                  # video px -> film px, from the crop
    def alpha(src):
        b_, g_, r_ = [src[..., i].astype(int) for i in range(3)]
        a = np.clip(1.0 - ((g_ - np.maximum(r_, b_)) - 25) / 40.0, 0, 1).astype(np.float32)
        col = src.astype(np.float32); cp = np.maximum(col[..., 0], col[..., 2]); col[..., 1] = np.minimum(col[..., 1], cp + 10)
        return a, col
    a0, _ = alpha(vid[0])
    gk = cv2.warpAffine(cv2.cvtColor(vid[0], cv2.COLOR_BGR2GRAY), W0, (540, 960)).astype(np.float32)
    gf = cv2.cvtColor(fr[46], cv2.COLOR_BGR2GRAY).astype(np.float32)
    mk = np.zeros((960, 540), np.uint8); mk[720:960, 290:470] = 255                # her legs, skirt and bag
    mk &= (cv2.warpAffine(a0, W0, (540, 960)) > 0.5).astype(np.uint8) * 255
    cc, Wr = cv2.findTransformECC(gf, gk, np.eye(2, 3, dtype=np.float32), cv2.MOTION_AFFINE,
                                  (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), mk, 5)
    M = (np.linalg.inv(np.vstack([Wr, [0, 0, 1]])) @ np.vstack([W0, [0, 0, 1]]))[:2].astype(np.float32)
    old = cv2.dilate((cv2.warpAffine(a0, M, (540, 960)) > 0.5).astype(np.uint8), np.ones((5, 5), np.uint8))
    def lips(src):
        h = src[60:300, 380:760].astype(int)                                      # her face in the video
        m = (h[..., 2] > 150) & (h[..., 1] < 70) & (h[..., 0] < 80)
        ys, xs = np.nonzero(m)
        return (380 + xs.mean(), 60 + ys.mean()) if len(xs) > 20 else None
    l0 = lips(vid[0]); m0 = M @ np.array([l0[0], l0[1], 1.0])
    def vtime(t):
        for a, b, va, vb in KEY21V["seg"]:
            if a <= t < b:
                return va + (vb - va) * (ease((t - a) / (b - a)) if a == KEY21V["seg"][0][0] else (t - a) / (b - a))
        return None if t < KEY21V["seg"][0][0] else KEY21V["seg"][-1][3]
    fdir = "/tmp/" + name; shutil.rmtree(fdir, ignore_errors=True); os.makedirs(fdir)
    offs_t = []
    for f, im in enumerate(fr):
        t = f / FPS; vt = vtime(math.floor(t * DRAWINGS) / DRAWINGS)               # on twelves, as the rigs
        if vt is None:
            cv2.imwrite(os.path.join(fdir, "f%04d.png" % f), im); offs_t.append((0.0, 0.0)); continue
        src = vid[min(len(vid) - 1, int(round(vt * 24)))]
        a, col = alpha(src)
        c = cv2.warpAffine(col, M, (540, 960), flags=cv2.INTER_LINEAR); al = cv2.warpAffine(a, M, (540, 960), flags=cv2.INTER_LINEAR)
        hole = cv2.dilate((old.astype(bool) | (al > 0.02)).astype(np.uint8), np.ones((5, 5), np.uint8))
        base = cv2.inpaint(im, hole, 7, cv2.INPAINT_TELEA)           # the old and new figure both out: only the room feeds it
        out = (c * al[..., None] + base.astype(np.float32) * (1 - al[..., None])).clip(0, 255).astype(np.uint8)
        cv2.imwrite(os.path.join(fdir, "f%04d.png" % f), out)
        l = lips(src); mm = M @ np.array([l[0], l[1], 1.0]) if l else m0
        offs_t.append((float(mm[0] - m0[0]), float(mm[1] - m0[1])))
    nd = int(math.ceil(len(fr) / FPS * DRAWINGS))
    offs = [{"sofia": list(offs_t[min(len(offs_t) - 1, int(round(i / DRAWINGS * FPS)))])} for i in range(nd)]
    out = os.path.join(OUT, name + ".mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fdir, "f%04d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", out], check=True)
    json.dump(dict(drawings=DRAWINGS, offs=offs), open(out.replace(".mp4", "_faces.json"), "w"))
    print("wrote", out, len(fr), "ecc %.3f" % cc, "lips offsets x %.1f..%.1f y %.1f..%.1f" % (
        min(o[0] for o in offs_t), max(o[0] for o in offs_t), min(o[1] for o in offs_t), max(o[1] for o in offs_t)))
    return out


if __name__ == "__main__" and sys.argv[1] == "2.1v":
    key21v()
