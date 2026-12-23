"""THE BIG BANG (episode 17): 6.2, Pam looks at Don once, then crosses the tape to the Client (2.4 s, camera E). In code
(Tomas 19 Dec: priority 3 without Runway).

Tomas's picks (19 Dec, A and A):
  * her walk is the series' front walk (bp_leg_side.front with Pam's costume, the stance sole planted, the phase from
    distance): the mechanism of the approved dlx_loop.don_walk (Downloads Expedition loop, pick A, 9 Dec), mirrored to
    walk right; her body pam_mf.pam as bp_leg_canon draws it;
  * her path runs on MID (in front of the Client at client_tape, 628 BACK) and ends at pam_cross moved to (700, MID):
    beside him, in front of him, never through him. set_gate.body_faults and the DEPTH rule checked every frame.
Layers by depth: the room (own process), the Client (BACK), Pam (MID), Don (FRONT).

  python3 bb_cross62.py scene   ->  ../the-big-bang/runway/cross62/bb_6_2_v1.mp4
"""
import math
import os
import subprocess
import sys

import cairo
import kit
import pt_room as R
import bb_shots as P
import rv_set_bp as S
import bb_burst

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "the-big-bang", "runway", "cross62")
V = 10                    # v7 (20 Dec, R3 failed 3x; Tomas "Carries the extinguisher", Y 2/2 cold): she carries the red
                          # extinguisher at her chest in both hands (a Gemini paint on v6's 1.5 s frame, laid as one
                          # cut-out with her arms, moved with her body), her arms not swinging
# v6 (20 Dec, people test R3 failed twice: Pam's purpose unread): a 0.5 s end hold, she turns to the Client and he to her
# v5 (v5: Pam's and Don's hands from Gemini on 6.2's frame, 20 Dec)
SID, CAM = "6.2", "E"
VIEW = (660.0, 335.0, 1.75)        # E widened for this shot: Pam seen on Don's side of the tape at the start, Don whole
PAM_S = 0.62
START, END = 528.0, 700.0
PICK_A6 = [True]                       # v6, R3 (Tomas: A): she ends beside the Client, in his depth, not beside Don
if PICK_A6[0]:
    END = 645.0                        # just past the tape (~614 on her line): on screen in front of the Client (x ~238
                                       # against his ~214), Don ~240 px away; her line stays 520 (no new leg job)          # pam_cross moved to (700, MID-front) per pick A          # her x: on Don's side of the tape (left of it), to pam_cross (moved to MID)
FEET = 520.0
                       # v2: in front of the shredder (measured on this view: x 531-588, standing on 503) and
                                   # the Client (418); Don at 500 stays a floor line behind her
ARM_SWING, BOB = 8.0, 3.0          # degrees and units of rise, at the middle of each step
T_LOOK = (0.0, 0.6)                # she looks RIGHT at Don once, standing
T_WALK = (0.6, 2.4)


def room(out):
    cam = VIEW
    P.MACHINE[SID] = "amber"
    keep, kv2, kst, kstill = S.pam, S.PROPS_V2[0], dict(S.PROPS_STATE), S.still
    S.pam = lambda k: None
    S.PROPS_V2[0] = True; S.PROPS_STATE.update(chair="none", tag="TOMORROW", needle="orange")
    S.still = bb_burst.still2x
    try:
        s = P._still_with_cord(cam, SID)
    finally:
        S.pam, S.PROPS_V2[0], S.still = keep, kv2, kstill
        S.PROPS_STATE.clear(); S.PROPS_STATE.update(kst)
    s.write_to_png(out)


def ease(t, a, b):
    u = min(1.0, max(0.0, (t - a) / (b - a)))
    return u * u * (3 - 2 * u)


def _legs_body(c, s_):
    """(legs-only layer, body layer cut at the hem) from two clear surfaces; the hem: the legs' top + 8 units"""
    import numpy as np
    return None


STEP_W = 55.0                      # a side step, in Pam's leg units (her stance stays the still's width between steps)
LIFT = 16.0                        # the moving foot's lift, leg units, at the middle of its move


def _feet_at(x):
    """(left ankle x, right ankle x, body centre x, which foot moves "R"/"L"/None, its progress 0..1) at path x.
    The side step (Tomas 19 Dec, pick B): the lead (right) foot steps out, then the trail (left) foot closes to it;
    the feet never cross. The planted foot does not move while the other one travels."""
    import bp_leg_side as side
    spec = side.COSTUME["pam"]
    built, _ = side._front_built(spec, side.cycle(spec["hip"])["contact"], side._gap(spec["hip"]),
                                  side._shift("contact", side._gap(spec["hip"])))
    l0 = min(b_["ankle"][0] for b_ in built) * PAM_S
    r0 = max(b_["ankle"][0] for b_ in built) * PAM_S
    w = STEP_W * PAM_S
    trav = max(0.0, x - START)
    k = int(trav / w)
    f = (trav - k * w) / w
    if x >= END - 0.01:
        k, f = int((END - START) / w), 0.0
        rest = (END - START) - k * w                     # the last part step: the lead foot, then the trail
        lx, rx = START + l0 + k * w + rest, START + r0 + k * w + rest
        return lx, rx, (lx + rx) / 2, None, 0.0
    if f < 0.5:                                          # the lead foot travels, the trail foot planted
        u = f / 0.5
        lx, rx = START + l0 + k * w, START + r0 + k * w + u * w
        return lx, rx, (lx + rx) / 2, "R", u
    u = (f - 0.5) / 0.5                                  # the trail foot closes, the lead foot planted
    lx, rx = START + l0 + k * w + u * w, START + r0 + (k + 1) * w
    return lx, rx, (lx + rx) / 2, "L", u


_FIX = {}


def _flip_fix(cam):
    """device px the flipped legs land left of where front() draws the same feet directly (measured on the still: the
    leg origin is not the body's centre). Without it the planted foot jumped 14-25 px when the moving foot changed."""
    if cam in _FIX:
        return _FIX[cam]
    import numpy as np
    import cv2
    import bp_leg_side as side
    nobody = lambda *a: None

    def legs(x):
        s_ = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
        c_ = cairo.Context(s_); c_.scale(2, 2); k_ = kit.Ctx(c_, 0)
        c_.save(); R.view(c_, *cam); side.front(k_, x, FEET, PAM_S, "pam", "contact", nobody); c_.restore(); s_.flush()
        return np.ndarray((1920, 1080, 4), np.uint8, s_.get_data()).copy()
    C = cam[0]
    cxd = (C - cam[0]) * cam[2] * 2 + 540
    d = legs(600.0)
    f = cv2.warpAffine(legs(2 * C - 600.0), np.float32([[-1, 0, 2 * cxd], [0, 1, 0]]), (1080, 1920))
    col = lambda a: np.where(a[:, :, 3].max(axis=0) > 20)[0]
    _FIX[cam] = float(col(d).min() - col(f).min())
    return _FIX[cam]


def pam_walk_layers(cam, x, look, t):
    """v3 (Tomas 19 Dec, pick B: a new legs row, "side step"). The canon front legs (bp_leg_side.front, pose
    "contact", its own swing ankle and lift: no new leg drawing); the feet from _feet_at. front() always swings the
    screen-left leg: when the right foot moves, the legs are drawn on the mirrored path and flipped (legs only: her face
    and badge are never mirrored). The body over them, unmirrored, cut at the hem; it rises a little while a foot is
    up; the arms swing a little with each step (kit.ARM_POSES, quiet hands)."""
    import numpy as np
    import cv2
    import bp_leg_side as side
    import canon_hands
    import pam_mf as pm
    spec = side.COSTUME["pam"]
    gap = side._gap(spec["hip"])
    shift = side._shift("contact", gap)
    lx, rx, bc, mover, u = _feet_at(x)
    arc = math.sin(math.pi * u) if mover else 0.0
    bob = BOB * arc
    swing_deg = ARM_SWING * arc * (1 if mover == "R" else -1) if mover else 0.0
    kit.ARM_POSES["_pam_walk"] = EXT_POSE if EXT_ON[0] else (-8 + swing_deg, 0, 8 + swing_deg, 0)
    C = cam[0]

    def body(bk, bx, bfeet, bs_):
        pm.NOSE[0] = V < 6                    # v6 (Tomas: "juodas kažkoks daiktas po akiniais"): the sheet nose off, as every board key
        try:
            with canon_hands.people(), _lib("pam", bx):
                return pm.pam(bk, bx, bfeet - bob * bs_, bs_, "_pam_walk", "neutral", look=look)
        finally:
            pm.NOSE[0] = False

    def surf(fn):
        s_ = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
        c_ = cairo.Context(s_); c_.scale(2, 2); k_ = kit.Ctx(c_, 0)
        c_.save(); R.view(c_, *cam); fn(k_); c_.restore(); s_.flush()
        return s_
    nobody = lambda bk, bx, bf, bs_: None
    st = side.stance_local("pam", "contact", 1) * PAM_S
    if mover is None:
        legs = surf(lambda k_: side.front(k_, bc - (0.0), FEET, PAM_S, "pam", "contact", nobody))
        la = np.ndarray((1920, 1080, 4), np.uint8, legs.get_data()).copy()
    else:
        if mover == "L":                                  # the trail (left) foot swings: as front() draws it
            sx, mx, cx = rx, lx, bc
        else:                                            # the lead (right) foot swings: on the mirror, then flipped
            sx, mx, cx = 2 * C - lx, 2 * C - rx, 2 * C - bc
        origin = sx - st
        legs = surf(lambda k_: side.front(k_, origin, FEET, PAM_S, "pam", "contact", nobody, root=cx - shift * PAM_S,
                                           forward=1, swing=mx, swing_lift=LIFT * arc))   # swing: world x (front converts)
        la = np.ndarray((1920, 1080, 4), np.uint8, legs.get_data()).copy()
        if mover == "R":
            cxd = (C - cam[0]) * cam[2] * 2 + 540
            M = np.float32([[-1, 0, 2 * cxd + _flip_fix(cam)], [0, 1, 0]])
            la = cv2.warpAffine(la, M, (1080, 1920), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    ys = np.where(la[:, :, 3].max(axis=1) > 20)[0]
    hem = int(ys.min() + 8 * PAM_S * cam[2] * 2) if len(ys) else 1920
    full = surf(lambda k_: side.front(k_, bc - shift * PAM_S, FEET, PAM_S, "pam", "contact", body))
    ba = np.ndarray((1920, 1080, 4), np.uint8, full.get_data()).copy()
    ba[hem:] = 0
    if LIB_HANDS[0]:                                 # her hands hang below the hem: drawn again, uncut, over the body
        NOHANDS[0] = True
        try:
            bare = surf(lambda k_: side.front(k_, bc - shift * PAM_S, FEET, PAM_S, "pam", "contact", body))
        finally:
            NOHANDS[0] = False
        na = np.ndarray((1920, 1080, 4), np.uint8, bare.get_data())
        fa = np.ndarray((1920, 1080, 4), np.uint8, full.get_data())
        hand = (np.abs(fa.astype(int) - na.astype(int)).sum(2) > 8)
        hand = cv2.dilate(hand.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
        ba[hand] = fa[hand]
    else:
        ba[hem:] = 0
    o = la.astype(np.float32) / 255.0
    b_ = ba.astype(np.float32) / 255.0
    comp = b_ + o * (1 - b_[:, :, 3:4])
    res = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
    np.ndarray((1920, 1080, 4), np.uint8, res.get_data())[:] = (np.clip(comp, 0, 1) * 255).astype(np.uint8)
    res.mark_dirty()
    return res


LIB_HANDS = [os.environ.get("LIB_HANDS", "1") == "1"]
# v10 (21 Dec, Tomas: "0:25 kliento rankos blogos" -> "taisyk"): the Client's hands were rv_hands.client_hand (E16's
# fingerless mitts). As 2.2 v3: his rig's hands off and 1.3's Gemini paint laid on his forearm ends (bb_steam22.gem_hands)
GEM_CLIENT = [V >= 10]
EXT_ON = [V >= 7]
EXT_T = 1.5                                   # the frame the paint was made on (bb_6_2_v6.mp4 at 1.5 s, 1080)
EXT_BOX = (150, 1105, 420, 1395)              # her torso and both arms at 1080 on that frame (below the chin)
EXT_POSE = (-18, 80, 18, -80)                 # the rig's arms folded in front of her chest, under the cut-out   # trial 19 Dec: library D1 rest hands for Pam and Don
STILLS = [float(v) for v in os.environ.get("STILLS", "").split(",") if v]


NOHANDS = [False]


def _lib(who, cx=None):
    import contextlib
    if NOHANDS[0]:
        import kit as kk

        @contextlib.contextmanager
        def none():
            old = kk.HAND[0]; kk.HAND[0] = lambda *a, **kw: None
            try:
                yield
            finally:
                kk.HAND[0] = old
        return none()
    if not LIB_HANDS[0]:
        return contextlib.nullcontext()
    import lib_rest_hands
    return lib_rest_hands.use(who, cx)


HOLD = 0.5                         # v6: the end, held: Pam looks at the Client, he looks back


def _ext_cut():
    """the paint's changed pixels in EXT_BOX (aligned to the work frame by ORB first), as RGBA at 1080"""
    import numpy as np
    import cv2
    from PIL import Image
    from scipy import ndimage
    G = os.path.join(HERE, "..", "the-big-bang", "gemini")
    w = np.asarray(Image.open(os.path.join(G, "work_6_2_mid.png")).convert("RGB"))
    g = np.asarray(Image.open(os.path.join(G, "gemini_6_2_ext_Y.png")).convert("RGB").resize((1080, 1920), Image.LANCZOS))
    orb = cv2.ORB_create(4000)
    k1, d1 = orb.detectAndCompute(cv2.cvtColor(g, cv2.COLOR_RGB2GRAY), None)
    k2, d2 = orb.detectAndCompute(cv2.cvtColor(w, cv2.COLOR_RGB2GRAY), None)
    m = sorted(cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True).match(d1, d2), key=lambda x: x.distance)[:400]
    M, _ = cv2.estimateAffinePartial2D(np.float32([k1[x.queryIdx].pt for x in m]), np.float32([k2[x.trainIdx].pt for x in m]))
    g = cv2.warpAffine(g, M, (1080, 1920), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
    d = np.abs(g.astype(int) - w.astype(int)).max(-1) > 38
    box = np.zeros_like(d); x0, y0, x1, y1 = EXT_BOX; box[y0:y1, x0:x1] = True
    G_ = g.astype(int); r_, g_, b_ = G_[..., 0], G_[..., 1], G_[..., 2]
    bg = ((r_ > 190) & (g_ > 160) & (b_ < 110)) \
        | ((abs(r_ - g_) < 16) & (abs(g_ - b_) < 22) & (G_.max(-1) > 55) & (G_.max(-1) < 175)) \
        | ((r_ - b_ > 25) & (r_ - b_ < 75) & (g_ > 125) & (r_ < 215) & (g_ - b_ > 18))   # tape, the bin's greys, the floor
    mk = ndimage.binary_closing(ndimage.binary_opening(d & box & ~bg, iterations=1), iterations=3)
    lab, n = ndimage.label(mk)
    if n:
        sz = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
        mk = lab == (1 + int(np.argmax(sz)))
    holes = ndimage.binary_fill_holes(mk) & ~mk
    hl, hn = ndimage.label(holes)
    if hn:
        hs = ndimage.sum(np.ones_like(hl), hl, range(1, hn + 1))
        mk |= np.isin(hl, 1 + np.where(hs < 400)[0])          # only small holes (between the fingers), not the bin
    mk = ndimage.binary_dilation(mk, iterations=1)
    al = cv2.GaussianBlur(mk.astype(np.float32), (0, 0), 1.0)
    rgba = np.dstack([g, (al * 255).astype(np.uint8)])
    return rgba


DON_PAGE = [V >= 8]   # v8 (20 Dec, continuity): Don holds the $80 page


def _don_page(don, cam):
    """2.4's Gemini cut-out of Don's two hands on the page (bb_board_hands._don_cut, camera 2.4) laid on his layer here"""
    import numpy as np
    from PIL import Image
    import bb_board_hands as BH
    import bb_talkboard3 as T3
    BH._ready()
    rp = BH.don_page_cut()
    im = BH._moved(rp, T3.CAMS["2.4"], cam).resize((1080, 1920), Image.LANCZOS)
    a = np.asarray(im.convert("RGBA")).astype(np.float32)
    d = np.ndarray((1920, 1080, 4), np.uint8, don.get_data())
    al = a[..., 3:4] / 255.0
    src = a[..., [2, 1, 0]]
    d[..., :3] = (d[..., :3] * (1 - al) + src * al).astype(np.uint8)
    d[..., 3] = np.maximum(d[..., 3], a[..., 3].astype(np.uint8))
    don.mark_dirty()
    return don


def _ext_at(t):
    """her body's screen offset (device px) at t against EXT_T: the walk's x and the step's rise"""
    def pos(tt):
        x = START + (END - START) * ease(tt, *T_WALK)
        lx, rx, bc, mover, u = _feet_at(x)
        bob = BOB * (math.sin(math.pi * u) if mover else 0.0)
        return (bc - VIEW[0]) * VIEW[2] * 2, -bob * PAM_S * VIEW[2] * 2
    a, b = pos(t), pos(EXT_T)
    return a[0] - b[0], a[1] - b[1]


def scene(dur=2.4 + HOLD, fps=30):
    import canon_enforce as ch
    ch.setup()
    import client_ps
    import rv_hands as rh
    client_ps.hand = rh.client_hand
    import canon_hands
    import client_ps as cp
    import don_ps as dp
    import bp_leg_side as side
    import set_gate as SG
    os.makedirs(OUT, exist_ok=True)
    rpng = os.path.join(OUT, "_room_6_2.png")
    subprocess.run([sys.executable, os.path.abspath(__file__), "room", rpng], check=True)
    base = cairo.ImageSurface.create_from_png(rpng)
    cam = VIEW

    def layer(fn):
        s_ = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
        c_ = cairo.Context(s_); c_.scale(2, 2); k_ = kit.Ctx(c_, 0)
        c_.save(); R.view(c_, *cam)
        with canon_hands.people():
            fn(k_)
        c_.restore()
        return s_
    cp.ARMS_SKIN[0] = V >= 9            # v9 (20 Dec): the Client's forearms and hands skin, as in every code shot
    cx_, cf_ = P.M["client_tape"]
    dx_, df_ = P.M["don"]
    if GEM_CLIENT[0]:
        import ctm_big_hands as CB
        import bb_steam22 as S22

        def gem(look, tag):
            kh = client_ps.hand; client_ps.hand = lambda *a, **kw: None
            with CB.no_hands():
                s_ = layer(lambda k_: cp.client(k_, cx_, cf_, 0.52, look=look))
            client_ps.hand = kh
            return S22.gem_surface(s_, cam, (cx_, cf_), tag)
        client = gem((-1, 0), "c62a")
        client_to_pam = gem((1, 0.25), "c62b")
    else:
        client = layer(lambda k_: cp.client(k_, cx_, cf_, 0.52, look=(-1, 0)))
        client_to_pam = layer(lambda k_: cp.client(k_, cx_, cf_, 0.52, look=(1, 0.25)))     # v6: at her, beside him
    def don_body(bk, bx, bf, bs_):
        if not LIB_HANDS[0]:
            return dp.don(bk, bx, bf, bs_, "stand", "neutral", (0, 0.4))
        with _lib("don", bx):
            return dp.don(bk, bx, bf, bs_, "stand", "neutral", (0, 0.4), hands=False)
    if DON_PAGE[0]:                      # continuity (20 Dec): Don still holds the $80 page (2.3 -> 7.1), as 2.4 draws it
        import bb_board_hands as BH

        def don_body(bk, bx, bf, bs_):
            return dp.don(bk, bx, bf, bs_, BH.DON_HOLD, "neutral", (0, 0.4), hands=False)
    don = layer(lambda k_: side.front(k_, dx_, df_, 0.60, "don", "contact", don_body))
    if DON_PAGE[0]:
        don = _don_page(don, cam)
    fr = os.path.join(OUT, "_frames"); os.makedirs(fr, exist_ok=True)
    for f in os.listdir(fr):
        os.remove(os.path.join(fr, f))
    for i in range(int(dur * fps)):
        t = i / fps
        if STILLS and not any(abs(t - v) < 0.5 / fps for v in STILLS):
            continue
        x = START + (END - START) * ease(t, *T_WALK)
        look = (1, 0.1) if t < T_LOOK[1] else (1 - 2 * ease(t, T_LOOK[1], T_LOOK[1] + 0.3), 0)   # at Don, then ahead
        if t >= T_WALK[1] - 0.15:                                       # v6: arrived: she looks at the Client (left)
            look = (-1, -0.15)
        log = [("person", "client", cx_, cf_, 0.52), ("person", "pam", x, FEET, PAM_S), ("person", "don", dx_, df_, 0.60)]
        bad = [f_ for f_ in SG.faults(SID, log) if f_.startswith("DEPTH")]
        bad += SG.body_faults(SID, {"shredder": (560, 503, 29, 30)}, [("pam", x, FEET, 40, 14, "over")])
        assert not bad, (t, bad)
        pam = pam_walk_layers(cam, x, look, t)
        if EXT_ON[0]:                                   # v7: the extinguisher and her arms, one cut-out, with her body
            import numpy as np
            if "ext" not in _FIX:
                _FIX["ext"] = _ext_cut()
            ex = _FIX["ext"]; ox, oy = _ext_at(t)
            M_ = np.float32([[1, 0, ox], [0, 1, oy]])
            import cv2
            sh = cv2.warpAffine(ex, M_, (1080, 1920), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
            pa = np.ndarray((1920, 1080, 4), np.uint8, pam.get_data())
            a_ = sh[..., 3:4].astype(np.float32) / 255.0
            src = np.dstack([sh[..., 2], sh[..., 1], sh[..., 0]]).astype(np.float32)   # RGB -> cairo BGRA
            pa[..., :3] = (pa[..., :3] * (1 - a_) + src * a_).astype(np.uint8)
            pa[..., 3] = np.maximum(pa[..., 3], sh[..., 3])
            pam.mark_dirty()
        out = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
        c = cairo.Context(out)
        cl = client_to_pam if t >= T_WALK[1] + 0.1 else client         # v6: he looks back at her a beat later
        for lay in (base, cl, pam, don):                  # back to front
            c.set_source_surface(lay, 0, 0); c.paint()
        out.write_to_png(os.path.join(fr, "f%03d.png" % i))
    if STILLS:
        return
    mp = os.path.join(OUT, "bb_6_2_v%d.mp4" % V)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", os.path.join(fr, "f%03d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", mp], check=True)
    print("wrote", mp)


if __name__ == "__main__":
    if sys.argv[1:2] == ["room"]:
        room(sys.argv[2])
    if sys.argv[1:] == ["scene"]:
        scene()
