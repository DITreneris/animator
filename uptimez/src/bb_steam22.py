"""THE BIG BANG (episode 17): 2.2 + 3.1, the machine puffs steam at the Client, he leans out of its line without looking;
then it shudders (plan v1, priority 2: one Runway take, two cuts).

The work frame: E (desk end: the tape's back end, the Client, the machine), the cast drawn at 2x through the canon in
their own pass (bb_exit's method: the Client client_ps with rv_hands.client_hand; Don with his canon front legs), the
room in its own process.

  python3 bb_steam22.py work   ->  ../the-big-bang/runway/steam22/work_2_2.png
"""
import os
import sys
import cairo
import kit
import pt_room as R
import bb_shots as P
import rv_set_bp as S
import bb_burst

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "the-big-bang", "runway", "steam22")
SID, CAM = "2.2", "E"
V = 3               # v2 (Tomas 20 Dec: "taip", the Client's forearms one colour): his forearms and hands skin (ARMS_SKIN)
ARMS_SKIN = [V >= 2]
# v3 (Tomas 21 Dec: "liko client su blogomis rankomis" -> "tvarkyk"): his hanging hands were rv_hands.client_hand
# (episode 16's library, fingerless mitts at this size). Now the board's own canon for the Client's hanging hands
# (rules-hands row 56, one paint per pose): 1.3's Gemini cut-outs (pose "open", both hands hanging, the watch),
# laid on this rig by the cameras (1.3 -> E at 2x), the rig's own hands off. The mug is taken off the room itself
# (bb_v6.unmug on the empty room), so the clip is not unmugged later: that pass took his gold watch for the mug.
GEM_HANDS = [V >= 3]
NOMUG = [V >= 3]
G13 = os.path.join(HERE, "..", "the-big-bang", "gemini")
CAM13, CLIENT13 = (523, 304, 1.95), (572.92, 458)      # 1.3's camera and the Client's anchor there (heads, 21 Dec)


CLEAR = []                                             # boxes of the handless layer wiped under the forearms' ends
ARMS = []                                              # the forearms' boxes (1080) for the oil smudges
GREASE = [True]                                        # 21 Dec (Tomas: A, greasy everywhere): his E14 oil on the forearms


def grease(im, seed=7):
    """soft oil smudges on the rig's forearm skin in ARMS (PIL RGBA, 1080), as 1.3's paint and the takes carry"""
    import numpy as np
    import random
    from PIL import Image, ImageDraw, ImageFilter
    a = np.asarray(im).astype(float)
    lay = Image.new("L", im.size, 0); d = ImageDraw.Draw(lay)
    rnd = random.Random(seed)
    m = np.zeros(im.size[::-1], bool)
    for x0, y0, x1, y1 in ARMS:
        r_ = a[y0:y1, x0:x1]
        sk = (r_[..., 3] > 200) & (r_[..., 0] > 170) & (r_[..., 0] > r_[..., 2] + 40)
        m[y0:y1, x0:x1] |= sk
        ys, xs = np.nonzero(sk)
        if len(xs) < 50:
            continue
        for _ in range(3):
            i = rnd.randrange(len(xs)); cx, cy = xs[i] + x0, ys[i] + y0
            rx, ry = rnd.uniform(6, 10), rnd.uniform(5, 8)
            d.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill=rnd.randint(110, 160))
    al = np.asarray(lay.filter(ImageFilter.GaussianBlur(2.2))).astype(float) / 255 * m
    oil = np.array([0.21, 0.15, 0.11]) * 255
    a[..., :3] = a[..., :3] * (1 - al[..., None]) + oil * al[..., None]
    return Image.fromarray(a.astype(np.uint8), "RGBA")
WRIST13 = {"L": 604, "R": 597}                         # 1.3's paint: the y (540) where each hand leaves the forearm
OVERLAP = 7                                            # 1080 px of the hand over the rig's forearm end (its end line)


def gem_hands(raw, cam=None, at=None):
    """1.3's Client hands (the Gemini cw paint at 945 px, the hands only: below the wrist, the forearm and watch left
    to the rig), each laid on the end of this rig's own forearm in the handless layer raw (1080, 2x): the canon's
    paint per pose (rules-hands row 56), placed by the wrist, not redrawn"""
    import numpy as np
    from PIL import Image
    import bb_board_hands as BH
    g = Image.open(os.path.join(G13, "hands_1_3_cw_gemini.png")).convert("RGBA")
    gs = g.width / 540.0
    import cv2
    G_ = np.asarray(g).astype(int)
    gr, gg, gb = G_[..., 0], G_[..., 1], G_[..., 2]
    gskin = ((gr > 195) & (gg > 135) & (gr - gb > 35)).astype(np.uint8)
    gink = (gr + gg + gb < 330)
    L = np.asarray(Image.open(raw).convert("RGBA")).astype(int)
    r_, g_, b_ = L[..., 0], L[..., 1], L[..., 2]
    skin = (L[..., 3] > 200) & (r_ > 200) & (g_ > 140) & (b_ > 100) & (r_ - b_ > 40)
    out = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    CLEAR.clear()
    cam = cam or P.CAMS[CAM][0]
    at = at or P.M["client"]
    ax = (at[0] - cam[0]) * cam[2] * 2 + 540                         # his anchor and wrists' rows on screen (1080)
    y0_ = int((at[1] - 128 - cam[1]) * cam[2] * 2 + 960); y1_ = int((at[1] - 38 - cam[1]) * cam[2] * 2 + 960)
    for side, xs in (("L", (int(ax - 330), int(ax - 20))), ("R", (int(ax + 20), int(ax + 330)))):
        sk = skin.copy(); sk[:, :max(0, xs[0])] = False; sk[:, xs[1]:] = False; sk[:y0_] = False; sk[y1_:] = False
        ys, xx = np.nonzero(sk); yb = ys.max()
        bx = xx[ys >= yb - 12].mean()                                  # the rig's forearm end, its centre
        CLEAR.append((int(bx) - 75, int(yb) + 3, int(bx) + 75, int(yb) + 90))   # the old hand's ink strokes under it
        ARMS.append((max(0, int(bx) - 55), int(yb) - 150, int(bx) + 55, int(yb) - 10))
        wy = int(WRIST13[side] * gs)
        bx0, bx1 = [int(v * gs) for v in ((215, 320) if side == "L" else (425, 520))]
        sk_ = np.zeros_like(gskin); sk_[wy:int(680 * gs), bx0:bx1] = gskin[wy:int(680 * gs), bx0:bx1]
        n, lab, st, _ = cv2.connectedComponentsWithStats(sk_, 8)
        hand_sk = lab == (1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA])))
        near = cv2.dilate(hand_sk.astype(np.uint8), np.ones((9, 9), np.uint8)).astype(bool)
        keepb = hand_sk | (near & gink)
        keepb = cv2.morphologyEx(keepb.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)).astype(bool)
        keepb[:wy] = False
        keep = (cv2.GaussianBlur(keepb.astype(np.float32), (0, 0), 0.8) * 255).astype(np.uint8)
        ty = np.nonzero(keepb.max(1))[0].min()
        tx = np.nonzero(keepb[ty:ty + 8].max(0))[0].mean()        # the paint's wrist, its centre
        hand = np.asarray(g).copy(); hand[..., 3] = keep
        rig_sk = L[sk][:, :3]; hs = hand_sk & (G_[..., :3].sum(-1) > 450)
        if hs.sum() > 50:                                              # the paint's skin to the rig's forearm (median)
            k_ = np.median(rig_sk, 0) / np.maximum(np.median(G_[hs][:, :3], 0), 1)
            body = keepb & (G_[..., :3].sum(-1) > 250)
            hand[..., :3][body] = np.clip(G_[..., :3][body] * k_, 0, 255).astype(np.uint8)
        z = 2 * cam[2] / 1.95 / gs                                     # 945 under 1.3's camera -> 1080 under this one
        ox, oy = bx - tx * z, (yb - OVERLAP) - ty * z
        im = Image.fromarray(hand, "RGBA").transform((1080, 1920), Image.AFFINE, (1 / z, 0, -ox / z, 0, 1 / z, -oy / z),
                                                     Image.BICUBIC)
        out.alpha_composite(im)
    return out


def gem_surface(surf, cam, at, tag):
    """a cairo layer with the Client drawn handless -> the same layer with 1.3's painted hands on his forearms"""
    import numpy as np
    from PIL import Image
    import cv2
    raw = os.path.join(OUT, "_gem_raw_%s.png" % tag); surf.write_to_png(raw)
    hands_ = gem_hands(raw, cam, at)
    a_ = np.array(Image.open(raw).convert("RGBA"))
    for x0, y0, x1, y1 in CLEAR:                       # the old hand's loose strokes only
        sub = a_[y0:y1, max(0, x0):x1]
        n, lab, st, _ = cv2.connectedComponentsWithStats((sub[..., 3] > 0).astype(np.uint8), 8)
        for i in range(1, n):
            if st[i, cv2.CC_STAT_AREA] < 400:
                sub[lab == i, 3] = 0
    im = Image.fromarray(a_, "RGBA")
    if GREASE[0]:
        im = grease(im)
    im.alpha_composite(hands_)
    out = os.path.join(OUT, "_gem_%s.png" % tag); im.save(out)
    import cairo as _c
    return _c.ImageSurface.create_from_png(out)


def work():
    import canon_enforce as ch                               # no episode 15 modules: their kit.arm patch paints the
    ch.setup()                                               # Client's oily forearms in skin (bb_runway3, 19 Dec)
    import client_ps
    import rv_hands as rh
    client_ps.hand = rh.client_hand
    import canon_hands
    os.makedirs(OUT, exist_ok=True)
    cam = P.CAMS[CAM][0]
    # the people first, on their own layer: the room's drawing imports episode 16's rv_hands.setup() (rv_board3 ->
    # rv_layouts), whose episode 15 kit.arm patch paints the Client's oily forearms in skin
    cast = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
    c = cairo.Context(cast); c.scale(2, 2); k = kit.Ctx(c, 0)
    c.save(); R.view(c, *cam)
    import client_ps as cp
    import dh_cast as dc
    with canon_hands.people():
        cp.client(k, P.M["client"][0], P.M["client"][1], 0.52, look=(1, 0))      # the back first (MID)
        import don_ps as dp                                  # Don at the machine with his canon front legs and shoes
        import bp_leg_side as side                           # (rules-legs: bp_leg_side.front, the still)
        side.front(k, P.M["don"][0], P.M["don"][1], 0.60, "don", "contact",
                   lambda k_, x_, f_, s_: dp.don(k_, x_, f_, s_, "stand", "neutral", (0, 0.4)))
    c.restore()
    import subprocess                                        # the room in its own process (its imports set up episode 16's
    rp = os.path.join(OUT, "_room_2_2.png")                  # hand wiring, which refuses to run after the canon's setup)
    subprocess.run([sys.executable, os.path.abspath(__file__), "room", rp], check=True)
    s = cairo.ImageSurface.create_from_png(rp)
    c = cairo.Context(s); c.set_source_surface(cast, 0, 0); c.paint()
    p = os.path.join(OUT, "work_2_2.png"); s.write_to_png(p); print("wrote", p)


def room(out):
    cam = P.CAMS[CAM][0]
    P.MACHINE[SID] = "ok"
    keep, kv2, kst, kstill = S.pam, S.PROPS_V2[0], dict(S.PROPS_STATE), S.still
    S.pam = lambda k: None
    S.PROPS_V2[0] = True; S.PROPS_STATE.update(chair="none", tag="TOMORROW", needle="green")
    S.still = bb_burst.still2x
    try:
        s = P._still_with_cord(cam, SID)
    finally:
        S.pam, S.PROPS_V2[0], S.still = keep, kv2, kstill
        S.PROPS_STATE.clear(); S.PROPS_STATE.update(kst)
    s.write_to_png(out)


# Tomas 19 Dec, option C: no second Runway take; 2.2 drawn here. The Runway jet came out of Don's headset and hit the
# Client in the face (the gag reversed). Here the Client leans out of the line BEFORE the jet arrives (E16's reflex).
LEAN = (0.28, 0.46, 1.00, 1.32, 26.0)         # starts, full, back, upright; degrees. Tomas 19 Dec: the guards' canon bow
                                             # (bld_office_sil.guard_lean: legs as drawn, the upper body turned about the hip);
                                             # Tomas: AWAY from the machine (left), the hole at his side filled
BAND, FAN, BAND_HALF, KNEE, WAIST = 110, 8, 105, 300, 70                           # the waist band (px above the hip) and the steps of the fan
JET = (0.42, 0.62, 0.95, 1.20)              # jet starts, full length, starts fading, gone
LEGS_HALF = 150                              # 1080 px either side of his hip: his trousers, not his hands
PLUME = (930, 470)                           # 1080 px: over the cups on the machine (measured on the work frame)
JET_Y, JET_X0, JET_X1 = None, 820, 215     # JET_Y None: the upright head's top + 70       # 1080 px: the line at his head's height, from behind Don to past the Client


def steam_puffs(seed=17):
    """the steam as cartoon puffs (a seeded list): a sputter, the jet (fast, dragged to a stop where his head was),
    the pop at the nozzle, the leftover wisps from it, and a slow plume over the cups"""
    import random
    rnd = random.Random(seed)
    P_ = []

    def add(t0, x0, y0, vx, vy, up, drag, r0, rg, hold, fade, dy=0.0):
        P_.append(dict(t0=t0, x0=x0, y0=y0, vx=vx, vy=vy, up=up, drag=drag, r0=r0, rg=rg, hold=hold, fade=fade,
                       dy=dy, ph=rnd.uniform(0, 6.28)))
    for i in range(4):                                         # the sputter before the jet
        add(0.22 + 0.05 * i, JET_X0 - 10, None, -rnd.uniform(160, 260), rnd.uniform(-40, 10), 60, 2.0,
            rnd.uniform(6, 9), rnd.uniform(10, 16), 0.15, 0.35, dy=rnd.uniform(-8, 8))
    t = JET[0]
    while t < JET[0] + 0.36:                                   # the jet: five puffs a frame
        v = rnd.uniform(2500, 3300)
        add(t, JET_X0, None, -v, rnd.uniform(-55, 55), rnd.uniform(40, 120), 5.0,
            rnd.uniform(9, 15), rnd.uniform(30, 52), rnd.uniform(0.30, 0.45), rnd.uniform(0.45, 0.7),
            dy=rnd.uniform(-10, 10))
        t += 1 / 150.0
    for i in range(7):                                         # the pop at the nozzle
        add(JET[0] + rnd.uniform(0, 0.05), JET_X0 - rnd.uniform(0, 30), None, -rnd.uniform(200, 600),
            rnd.uniform(-160, 60), 90, 3.0, rnd.uniform(14, 22), rnd.uniform(30, 46), 0.2, 0.6, dy=rnd.uniform(-20, 20))
    t = JET[0] + 0.3
    while t < 1.5:                                             # leftover wisps: rise and drift from the nozzle
        add(t, JET_X0 - rnd.uniform(0, 20), None, -rnd.uniform(40, 140), -rnd.uniform(60, 120), 30, 1.5,
            rnd.uniform(5, 8), rnd.uniform(12, 22), 0.15, rnd.uniform(0.5, 0.8), dy=rnd.uniform(-10, 6))
        t += 1 / 20.0
    t = 0.0
    while t < 1.6:                                             # a slow plume over the cups, the whole shot
        add(t, PLUME[0] + rnd.uniform(-25, 25), PLUME[1], rnd.uniform(-20, 20), -rnd.uniform(70, 110), 0, 0.5,
            rnd.uniform(4, 7), rnd.uniform(14, 24), 0.1, rnd.uniform(0.7, 1.0))
        t += 1 / 12.0
    for i in range(6):                                         # the plume is already there at frame 0
        add(-rnd.uniform(0, 0.9), PLUME[0] + rnd.uniform(-25, 25), PLUME[1], rnd.uniform(-20, 20), -rnd.uniform(70, 110),
            0, 0.5, rnd.uniform(4, 7), rnd.uniform(14, 24), 0.1, rnd.uniform(0.7, 1.0))
    return P_


def layers():
    """the Client and Don, each on its own layer at 1080 (the room is _room_2_2.png from work())"""
    import canon_enforce as ch
    ch.setup()
    import client_ps
    import rv_hands as rh
    client_ps.hand = rh.client_hand
    import canon_hands
    import client_ps as cp
    import don_ps as dp
    import bp_leg_side as side
    cp.ARMS_SKIN[0] = ARMS_SKIN[0]
    cam = P.CAMS[CAM][0]
    out = {}
    for who in ("client", "don"):
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
        c = cairo.Context(surf); c.scale(2, 2); k = kit.Ctx(c, 0)
        c.save(); R.view(c, *cam)
        with canon_hands.people():
            if who == "client":
                if GEM_HANDS[0]:
                    import ctm_big_hands as CB
                    kh = client_ps.hand; client_ps.hand = lambda *a, **kw: None
                    with CB.no_hands():
                        o = cp.client(k, P.M["client"][0], P.M["client"][1], 0.52, look=(1, 0)) or {}
                    client_ps.hand = kh
                else:
                    o = cp.client(k, P.M["client"][0], P.M["client"][1], 0.52, look=(1, 0)) or {}
                import client_ob as co                     # his hip: the pivot of the bow (bld_office_sil.guard_lean)
                hip = P.M["client"][1] + co.HIP * 0.52
                m = c.get_matrix(); hx, hy = m.transform_point(P.M["client"][0], hip)
                out["hip"] = (hx, hy)
            else:
                side.front(k, P.M["don"][0], P.M["don"][1], 0.60, "don", "contact",
                           lambda k_, x_, f_, s_: dp.don(k_, x_, f_, s_, "stand", "neutral", (0, 0.4)))
        c.restore()
        p = os.path.join(OUT, "_layer_%s.png" % who); surf.write_to_png(p); out[who] = p
        if who == "client" and GEM_HANDS[0]:
            import shutil
            from PIL import Image
            raw = os.path.join(OUT, "_layer_client_raw.png"); shutil.copy(p, raw)
            hands_ = gem_hands(raw)
            im = Image.open(raw).convert("RGBA")
            import numpy as np
            a_ = np.array(im)
            import cv2
            for x0, y0, x1, y1 in CLEAR:                       # the loose strokes only (small, apart from the body)
                sub = a_[y0:y1, x0:x1]
                n, lab, st, _ = cv2.connectedComponentsWithStats((sub[..., 3] > 0).astype(np.uint8), 8)
                for i in range(1, n):
                    if st[i, cv2.CC_STAT_AREA] < 400:
                        sub[lab == i, 3] = 0
            im = Image.fromarray(a_, "RGBA")
            if GREASE[0]:
                im = grease(im)
            im.alpha_composite(hands_); im.save(p)
    import json
    json.dump({"hip": out["hip"]}, open(os.path.join(OUT, "_client_hip.json"), "w"))
    print("wrote", out)


def scene(dur=1.6, fps=30):
    import math
    import subprocess
    import cv2
    import numpy as np

    def rgba(p):
        a = cv2.imread(p, cv2.IMREAD_UNCHANGED).astype(np.float32) / 255.0
        return a

    room = cv2.imread(os.path.join(OUT, "_room_2_2.png"))[:, :, :3]
    if NOMUG[0]:                                           # the mug off the empty room (no one's watch near it)
        import bb_v6
        room = bb_v6.unmug(room[:, :, ::-1].copy())[:, :, ::-1]
    room = room.astype(np.float32) / 255.0
    cl, dn = rgba(os.path.join(OUT, "_layer_client.png")), rgba(os.path.join(OUT, "_layer_don.png"))
    import json
    hip = tuple(json.load(open(os.path.join(OUT, "_client_hip.json")))["hip"])
    ys, xs = np.where(cl[:, :, 3] > 0.1)
    top = float(ys.min())

    def over_layers(a, b):                                 # b over a, both straight-alpha RGBA
        ab = b[:, :, 3:4]
        al = ab + a[:, :, 3:4] * (1 - ab)
        rgb = (b[:, :, :3] * ab + a[:, :, :3] * a[:, :, 3:4] * (1 - ab)) / np.maximum(al, 1e-4)
        return np.dstack([rgb, al])
    feet = hip
    puffs = steam_puffs()
    OUTL, SHAD, LITE = (0.17, 0.12, 0.09), (0.80, 0.82, 0.85), (0.985, 0.985, 0.98)

    def steam_over(img, t, jy):
        live = []
        for p_ in puffs:
            age = t - p_["t0"]
            if age < 0:
                continue
            k = p_["drag"]
            dx = p_["vx"] * (1 - math.exp(-k * age)) / k
            vx = p_["vx"] * math.exp(-k * age)
            x = p_["x0"] + dx + 14 * math.sin(age * 7 + p_["ph"])
            y = (jy if p_["y0"] is None else p_["y0"]) + p_["dy"] + p_["vy"] * age - 0.5 * p_["up"] * age * age \
                + 9 * math.sin(age * 5.3 + p_["ph"] * 1.7)
            r = p_["r0"] + p_["rg"] * (1 - math.exp(-2.4 * age))
            al = 1.0 if age < p_["hold"] else max(0.0, 1 - (age - p_["hold"]) / p_["fade"])
            if al <= 0.01:
                continue
            st = 1 + min(1.6, abs(vx) / 1400.0)              # stretched along its speed while it flies
            live.append((x, y, r, al, st, p_["ph"]))
        if not live:
            return img
        col = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
        msk = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1920)
        c, m = cairo.Context(col), cairo.Context(msk)
        m.set_operator(cairo.OPERATOR_LIGHTEN)

        def blob(cx, x, y, rr, st, ph):
            cx.save(); cx.translate(x, y); cx.rotate(0.15 * math.sin(ph)); cx.scale(st, 1.0 / math.sqrt(st))
            cx.arc(0, 0, max(rr, 1), 0, 2 * math.pi); cx.restore()
        for x, y, r, al, st, ph in live:                      # 1 the outline of the whole cloud (all rims first)
            c.set_source_rgb(*OUTL); blob(c, x, y, r + 4.5, st, ph); c.fill()
            m.set_source_rgb(al, al, al); blob(m, x, y, r + 4.5, st, ph); m.fill()
        for x, y, r, al, st, ph in live:                      # 2 the cool shade (the cloud's underside)
            c.set_source_rgb(*SHAD); blob(c, x, y, r, st, ph); c.fill()
        for x, y, r, al, st, ph in live:                      # 3 the light body, up and left of the shade
            c.set_source_rgb(*LITE); blob(c, x - r * 0.12, y - r * 0.18, r * 0.84, st, ph); c.fill()
        col.flush(); msk.flush()
        cb = np.ndarray((1920, 1080, 4), np.uint8, col.get_data()).astype(np.float32) / 255.0
        mb = np.ndarray((1920, 1080, 4), np.uint8, msk.get_data())[:, :, 0:1].astype(np.float32) / 255.0
        cb = cv2.GaussianBlur(cb, (0, 0), 0.7)
        a = cb[:, :, 3:4] * mb
        rgb = cb[:, :, :3] / np.maximum(cb[:, :, 3:4], 1e-4)
        return img * (1 - a) + rgb * a

    def close_waist(lay):
        y0, y1 = int(hip[1]) - 170, int(hip[1]) + 60
        x0, x1 = int(hip[0]) - 190, int(hip[0]) + 190
        a = lay[y0:y1, x0:x1, 3]
        solid = (a > 0.5).astype(np.uint8)
        n, lab, stats, _ = cv2.connectedComponentsWithStats(solid)
        if n < 2:
            return lay
        big = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
        pts = cv2.findNonZero((lab == big).astype(np.uint8))
        hull = np.zeros_like(solid); cv2.fillConvexPoly(hull, cv2.convexHull(pts), 1)
        hull = cv2.erode(hull, np.ones((7, 7), np.uint8))           # not past the outline
        hole = (hull > 0) & (a < 0.5)
        if not hole.any():
            return lay
        rgb = (np.clip(lay[y0:y1, x0:x1, :3], 0, 1) * 255).astype(np.uint8)
        fill = cv2.inpaint(rgb, hole.astype(np.uint8) * 255, 9, cv2.INPAINT_TELEA).astype(np.float32) / 255.0
        out = lay.copy()
        out[y0:y1, x0:x1, :3][hole] = fill[hole]
        out[y0:y1, x0:x1, 3][hole] = 1.0
        return out

    def over(dst, lay):
        a = lay[:, :, 3:4]
        return dst * (1 - a) + lay[:, :, :3] * a           # cairo PNGs are straight alpha after imread

    def ease(t, a, b):
        u = min(1.0, max(0.0, (t - a) / (b - a)))
        return u * u * (3 - 2 * u)

    fr = os.path.join(OUT, "_frames"); os.makedirs(fr, exist_ok=True)
    for f in os.listdir(fr):
        os.remove(os.path.join(fr, f))
    for i in range(int(dur * fps)):
        t = i / fps
        l0, l1, l2, l3, deg = LEAN
        u = ease(t, l0, l1) - ease(t, l2, l3)
        legs = np.zeros(cl.shape[:2], bool)                        # the legs: below the hip, between the trouser edges
        legs[int(hip[1]) + 14:, int(hip[0]) - LEGS_HALF:int(hip[0]) + LEGS_HALF] = True   # (the hanging hands are not legs)
        legs[int(hip[1]) + KNEE:, :] = True                       # below the hands: the shoes whole, whatever their width
        rag = (cl[:, :, 2] > 0.55) & (cl[:, :, 1] < 0.35) & (cl[:, :, 3] > 0.1)   # the red rag at his belt hangs with the
        rag[:int(hip[1]) - 20] = False                                               # trousers (BGR: red is channel 2)
        if GEM_HANDS[0]:                                         # v3: the painted hands' red-brown ink is not the rag
            n_, lab_, st_, _ = cv2.connectedComponentsWithStats(rag.astype(np.uint8), 8)
            rag = np.isin(lab_, [i for i in range(1, n_) if st_[i, cv2.CC_STAT_AREA] >= 400])
        legs |= cv2.dilate(rag.astype(np.uint8), np.ones((9, 9), np.uint8)).astype(bool) & (cl[:, :, 3] > 0.1)
        lower = cl.copy(); lower[~legs, 3] = 0                     # the legs as drawn
        wb = cl.copy(); wb[:int(hip[1]) - WAIST, :, 3] = 0           # Tomas: "a triangle cut out" at the waist: the
        wb[int(hip[1]) + 14:, :, 3] = 0                              # waistband stays upright under the turned body too,
        wb[:, :int(hip[0]) - LEGS_HALF, 3] = 0                       # so the side that opens shows trousers, not wall
        wb[:, int(hip[0]) + LEGS_HALF:, 3] = 0
        wb[(wb[:, :, 0] < wb[:, :, 2] + 0.06) & (wb[:, :, 0] > 0.25), 3] = 0   # only the trousers' navy and the outline (BGR)
        lower = over_layers(wb, lower)
        upper = cl.copy(); upper[legs, 3] = 0                      # the rest turned about the hip (guard_lean's two passes)
        upper[int(hip[1]):int(hip[1]) + 14, :, 3] = cl[int(hip[1]):int(hip[1]) + 14, :, 3]   # 14 px overlap: the hem
        clr = lower
        band = upper.copy()                                        # the wedge that opens at the hip on the far side is
        band[:int(hip[1]) - BAND, :, 3] = 0                        # filled with the waist itself, turned in small steps
        band[int(hip[1]) + 14:, :, 3] = 0
        band[:, :int(hip[0]) - BAND_HALF, 3] = 0                   # (a fan of the shirt's hem, no arms in it)
        band[:, int(hip[0]) + BAND_HALF:, 3] = 0
        for st in range(1, FAN):
            Mi = cv2.getRotationMatrix2D(hip, deg * u * st / FAN, 1.0)
            clr = over_layers(clr, cv2.warpAffine(band, Mi, (1080, 1920), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0)))
        M = cv2.getRotationMatrix2D(hip, deg * u, 1.0)
        clr = over_layers(clr, cv2.warpAffine(upper, M, (1080, 1920), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0)))
        img = over(room.copy(), clr)
        jy = JET_Y if JET_Y is not None else top + 70
        img = steam_over(img, t, jy)                         # Tomas: "animuok patį garą, max effort": puffs, not a cone
        img = over(img, dn)                                 # Don in front: the jet starts behind his head
        cv2.imwrite(os.path.join(fr, "f%03d.png" % i), (np.clip(img, 0, 1) * 255).astype(np.uint8))
    mp = os.path.join(OUT, "bb_2_2_v%d.mp4" % V)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", os.path.join(fr, "f%03d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", mp], check=True)
    print("wrote", mp, "pivot", feet)


if __name__ == "__main__":
    if sys.argv[1:] == ["layers"]:
        layers()
    if sys.argv[1:] == ["scene"]:
        scene()
    if sys.argv[1:] == ["work"]:
        work()
    if sys.argv[1:2] == ["room"]:
        room(sys.argv[2])
