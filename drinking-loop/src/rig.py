"""ONE MORE.: the drinking machine. One master (drink_01) plus the rest pose of the glass (drink_10);
every motion a function of the pose values below.

The chain: the stand's column is the reservoir -> the hollow tongs -> a bottomless glass. A sip goes
down the throat, out of the chin fitting and up the tube (amber turning red) into the bellows behind
the head: fuel. The brain flushes, leans back in its bowl like a lever, the string over the pulley
pulls the tongs up, and the glass is back at his lips - however hard he presses them shut.
"""
import os, sys, argparse
import numpy as np, cv2

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
sys.path.insert(0, HERE)
from shapes import *
import look

_D = {}


def DATA():
    """The empty glass (Gemini edit 2 of drink_01, aligned and colour-matched) and the traced glass masks."""
    if not _D: _D.update(np.load(os.path.join(ROOT, "data", "glass.npz")))
    return _D


SRC = lambda i: os.path.join(ROOT, "sources", "drink_%02d.png" % i)
LIPS_C = (405.0, 730.0)
IRIS = (540, 537)
EMB_STRING_A = (150.0, 134.0)          # the upper string leaves the pulley here ...
BOWL_TIE = (688.0, 246.0)              # ... and is tied to the bowl here
PULLEY_L = (104.0, 168.0)              # the lower string leaves the pulley here ...
TONG_TIE = (42.0, 793.0)               # ... and is knotted to the tongs here
STEM = (245.0, 830.0)                  # where the tongs grip the glass's stem (drink_01)


def smooth(x): return look.smooth(x)


def poly_mask(pts, d=6, H=1920, W=1080):
    m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.asarray(pts, np.int32)], 255)
    return cv2.dilate(m, np.ones((2 * d + 1, 2 * d + 1), np.uint8)) if d else m


def feather(m, s=2.0): return cv2.GaussianBlur((m > 0).astype(np.float32), (0, 0), s)


def string_mask(H, W):
    m = np.zeros((H, W), np.uint8)
    cv2.line(m, (150, 134), (690, 246), 255, 9, cv2.LINE_AA)
    cv2.line(m, (104, 168), (42, 793), 255, 13, cv2.LINE_AA)
    return m


def rot_about(c, ang_deg):
    return cv2.getRotationMatrix2D((float(c[0]), float(c[1])), ang_deg, 1.0)


def apply(M, p): return M[:, :2] @ np.asarray(p, float) + M[:, 2]


# ---------------------------------------------------------------- once
def load():
    a = cv2.imread(SRC(1)); b = cv2.imread(SRC(10))
    H, W = a.shape[:2]
    K = {"H": H, "W": W}
    sm = string_mask(H, W)
    A0 = cv2.inpaint(a, sm, 4, cv2.INPAINT_TELEA)                       # the master, its strings removed (drawn in code)
    B0 = cv2.inpaint(b, sm, 4, cv2.INPAINT_TELEA)
    gany = DATA()["glass_mask_any"]          # drink_01's glass, traced from the frame and the edit
    g1 = cv2.dilate(gany, np.ones((9, 9), np.uint8)) | poly_mask(GLASS01, 4)
    t1, t10 = poly_mask(TONGS01, 8), poly_mask(TONGS10)
    g10 = cv2.dilate(DATA()["glass_mask_f10"], np.ones((9, 9), np.uint8)) | poly_mask(GLASS10)
    o1, o10 = g1 | t1, g10 | t10
    # the lips: open on the rim (drink_01) or closed (drink_10); a layer of their own
    lm = np.zeros((H, W), np.uint8); cv2.ellipse(lm, (405, 735), (80, 75), 0, 0, 360, 255, -1)
    K["lips_m"] = feather(lm, 9)
    # drink_01's lips, with the old glass's rim and cognac painted out where they cross the mouth
    gany0 = DATA()["glass_mask_any"]
    rimcut = cv2.dilate(gany0, np.ones((7, 7), np.uint8)) & lm
    fA = A0.astype(np.float32)
    amber = ((fA[..., 2] - fA[..., 1] > 55) & (fA[..., 1] < 80)).astype(np.uint8) * 255 & cv2.dilate(lm, np.ones((15, 15), np.uint8))
    K["lips_clean_raw"] = B0.astype(np.float32)                               # drink_10's own mouth: painted, no glass over it
    # clean plate where the glass and tongs move: each pose shows the wall behind the other
    clean = A0.copy()
    medB = cv2.medianBlur(B0, 61).astype(np.float32)
    plainB = np.abs(B0.astype(np.float32) - medB).max(2) < 24                 # take drink_10's pixels only where it shows plain wall
    lips_zone = np.zeros((H, W), bool); lips_zone[:, 360:] = True
    only1 = (o1 > 0) & (o10 == 0) & (plainB | lips_zone); clean[only1] = B0[only1]
    both = (((o1 > 0) & (o10 > 0)) | ((o1 > 0) & ~only1 & (o10 == 0))).astype(np.uint8) * 255
    clean = cv2.inpaint(clean, both, 7, cv2.INPAINT_TELEA)
    wall_hp = A0.astype(np.float32) - cv2.GaussianBlur(A0.astype(np.float32), (0, 0), 5)
    clean = clean.astype(np.float32)
    tile = wall_hp[1050:1250, 110:330]                                        # plain wall, below the glass
    grain = np.tile(tile, (H // 200 + 1, W // 220 + 1, 1))[:H, :W]
    clean[both > 0] += grain[both > 0] * 0.8                                  # the wall's grain over the inpaint
    K["A"] = A0.astype(np.float32); K["B"] = B0.astype(np.float32)
    K["glass"] = DATA()["glass_empty"].astype(np.float32)
    ge = cv2.dilate(DATA()["glass_mask_e2"], np.ones((5, 5), np.uint8)); ge[:, 393:] = 0
    gl = K["glass"]; face = ((gl[..., 2] - gl[..., 0] > 38) & (gl.mean(2) < 190)).astype(np.uint8)   # the edit's lips and moustache
    face[:, :330] = 0
    face = cv2.morphologyEx(face, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
    K["gface"] = feather(face & ge, 1.0)                                       # there the glass keeps only its highlights
    K["gE"] = feather(ge, 1.2)
    bm = np.zeros((H, W), np.uint8); cv2.fillPoly(bm, [BOWL01.astype(np.int32)], 255)
    K["full_area"] = float(((bm > 0) & (np.arange(H)[:, None] > FULL_Y)).sum())
    K["g1"], K["t1"], K["g10"] = feather(g1), feather(t1), feather(g10)
    K["zone"] = feather(g1 | t1 | g10 | t10, 2.5)
    knobs = np.zeros((H, W), np.uint8)
    for kx, ky in KNOBS: cv2.circle(knobs, (int(kx), int(ky)), 13, 255, -1)
    tm = (poly_mask(TONGS01, 3) & ~cv2.dilate(gany, np.ones((5, 5), np.uint8))) | (knobs & poly_mask(TONGS01, 8))
    xs = np.arange(W)[None, :]
    K["bar"] = feather(tm * (xs < 168))                                       # collar .. knuckle
    K["jaws"] = feather(tm * (xs >= 158))                                     # knuckle .. grips (overlap at the knuckle)
    K["t1"] = feather(tm)
    # liquid in each drawing of the glass: amber, darker and redder than the wall
    for nm, im, gm in (("liq1", A0, g1), ("liq10", B0, g10)):
        f = im.astype(np.float32)
        liq = (f[..., 2] - f[..., 1] > 45) & (f[..., 1] < 70) & (gm > 0)
        liq = cv2.morphologyEx(liq.astype(np.uint8) * 255, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
        K[nm] = feather(liq, 1.2)
    # glass f01 -> f10: a rotation about a fixed point (registered on the glass, cc 0.74)
    Wm = DATA()["W_glass"].astype(np.float64)      # f10 -> f01
    Tf = cv2.invertAffineTransform(Wm)                                                 # f01 -> f10
    R, t = Tf[:, :2], Tf[:, 2]
    K["g_ang"] = float(np.degrees(np.arctan2(R[1, 0], R[0, 0])))
    K["g_c"] = np.linalg.solve(np.eye(2) - R, t)
    Fr = rot_about(K["g_c"], -K["g_ang"])                                   # the glass's rest pose
    s1 = apply(Fr, STEM)
    phi = np.degrees(np.arctan2(s1[1] - COLLAR[1], s1[0] - COLLAR[0]) - np.arctan2(STEM[1] - COLLAR[1], STEM[0] - COLLAR[0]))
    K["phi_rest"] = -phi                                                     # cv2 angle sign: + is counter-clockwise
    K["gam_rest"] = -K["g_ang"] - K["phi_rest"]
    # the brain and its bowl: one sprite turning about the hub
    hsv = cv2.cvtColor(A0, cv2.COLOR_BGR2HSV).astype(np.float32)
    f = A0.astype(np.float32)
    box = np.zeros((H, W), bool); box[15:360, 420:965] = True
    pink = (f[..., 2] > 120) & (f[..., 0] > 85) & box
    brass = (hsv[..., 0] > 12) & (hsv[..., 0] < 32) & (hsv[..., 1] > 80) & (hsv[..., 2] > 90) & box
    bm = ((pink | brass) * 255).astype(np.uint8)
    bm[225:420, 835:1080] = 0                                                # the bellows stay
    hub = np.zeros((H, W), np.uint8); cv2.circle(hub, (int(HUB[0]), int(HUB[1])), 44, 255, -1)
    bm[(hub > 0)] = 0; bm[290:420, 725:805] = 0                               # hub and its bracket stay
    bm = cv2.morphologyEx(bm, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(bm)
    keep = np.zeros_like(bm)
    for i in range(1, n):
        if st[i, 4] > 400: keep[lab == i] = 255
    ff = keep.copy(); mm = np.zeros((H + 2, W + 2), np.uint8); cv2.floodFill(ff, mm, (0, 0), 255); keep |= ~ff
    K["brain_a"] = feather(keep, 0.8)
    K["pink_a"] = feather((pink & (keep > 0)).astype(np.uint8), 1.5)
    K["hub_a"] = feather(hub, 0.8)
    clean = clean.astype(np.uint8)
    clean = cv2.inpaint(clean, cv2.dilate(keep, np.ones((9, 9), np.uint8)), 9, cv2.INPAINT_TELEA).astype(np.float32)
    K["clean"] = clean
    g10m = feather(cv2.dilate(DATA()["glass_mask_f10"], np.ones((15, 15), np.uint8)), 3)[..., None]
    K["lips_clean"] = K["lips_clean_raw"] * (1 - g10m) + clean * g10m          # ... minus drink_10's own glass beside it
    # string colour, from the drawing
    K["str_col"] = np.array([150, 190, 222], np.float32)
    x0, y0, x1, y1 = BELLOWS
    bmm = np.zeros((H, W), np.uint8); bmm[y0 + 4:y1 - 4, x0:x1 - 4] = 255
    K["bell_m"] = feather(bmm, 3)
    K["bell_clean"] = cv2.inpaint(clean.astype(np.uint8), cv2.dilate(bmm, np.ones((7, 7), np.uint8)), 9, cv2.INPAINT_TELEA).astype(np.float32)
    return K


# ---------------------------------------------------------------- per frame
def brain(img, K, ang, crave=0.0, swell=0.0, reward=0.0, spread=0.0, t=0.0):
    """Brain and bowl lean back (ang > 0: the front lifts) about the hub.
    crave: small irregular red flickers in the front folds; swell: the front presses into the cradle (2 %);
    reward: a warm glow that spreads from the back of the brain to the front, then fades."""
    H, W = K["H"], K["W"]
    spr = K["A"].copy()
    pk = K["pink_a"]
    if crave > 0.01:
        fl = np.zeros((H, W), np.float32)
        r = np.random.default_rng(int(t * 30 * 7) % 997)            # new flickers every frame: irregular
        for _ in range(7):
            x, y = r.uniform(455, 640), r.uniform(70, 250)
            cv2.circle(fl, (int(x), int(y)), int(r.uniform(10, 22)), float(r.uniform(0.4, 1.0)), -1, cv2.LINE_AA)
        fl = cv2.GaussianBlur(fl, (0, 0), 7) * pk * crave
        spr = spr * (1 - fl[..., None] * 0.6) + np.array([40, 40, 215], np.float32) * fl[..., None] * 0.6
    if reward > 0.01:
        xs = np.arange(W, dtype=np.float32)[None, :]
        front = 940 - 520 * spread                                     # the glow's leading edge, back to front
        g = smooth((xs - front) / 70.0) * pk * reward
        warm = np.clip(spr * np.array([0.80, 0.80, 1.22], np.float32) + np.array([0, 8, 20], np.float32), 0, 255)
        spr = spr * (1 - g[..., None] * 0.75) + warm * g[..., None] * 0.75
    if swell > 0.01:                                                  # the front bulges against the cradle
        x0, y0, x1, y1 = 430, 120, 700, 360
        yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
        f = np.exp(-(((xx - 540) / 70) ** 2 + ((yy - 270) / 50) ** 2)) * swell
        reg = cv2.remap(spr, xx + (xx - 540) * -0.03 * f, yy + (yy - 270) * -0.03 * f, cv2.INTER_CUBIC)
        spr = spr.copy(); spr[y0:y1, x0:x1] = reg
    M = rot_about(HUB, ang)
    al = cv2.warpAffine(K["brain_a"], M, (W, H))[..., None]
    sp = cv2.warpAffine(spr, M, (W, H), flags=cv2.INTER_CUBIC)
    base = img * (1 - K["brain_a"][..., None]) + K["clean"] * K["brain_a"][..., None]
    out = base * (1 - al) + sp * al
    h = K["hub_a"][..., None]
    return out * (1 - h) + K["A"] * h, M


PHI_REST = -11.0                       # the bar swings down about the collar (cv2 degrees, - is clockwise)


LIP_C = (388.0, 718.0)                 # where the rim rests on the lower lip


def glass_pose_tilt(K, p, tilt):
    """The sip: the glass (with the jaws) tips further about the rim's contact on his lip; the bar turns
    about the collar so the knuckle follows (it moves almost straight up, along the bar's own arc)."""
    F, T = glass_pose(K, p)
    if abs(tilt) < 0.05: return F, T
    R = rot_about(LIP_C, -tilt)
    F2 = (np.vstack([R, [0, 0, 1]]) @ np.vstack([F, [0, 0, 1]]))[:2]
    k0 = apply(T, KNUCKLE); k1 = apply(R, k0)
    a0 = np.degrees(np.arctan2(k0[1] - COLLAR[1], k0[0] - COLLAR[0])); a1 = np.degrees(np.arctan2(k1[1] - COLLAR[1], k1[0] - COLLAR[0]))
    T2 = (np.vstack([rot_about(COLLAR, -(a1 - a0)), [0, 0, 1]]) @ np.vstack([T, [0, 0, 1]]))[:2]
    return F2, T2


def glass_pose(K, p):
    """p: 0 at the lips (drink_01), 1 at rest. Two links: the bar turns about the collar; the jaws, gripping
    the stem at two points, turn with the glass about the knuckle - so the glass can hang upright at rest
    (drink_10's angle) while the grips never slide. Returns (glass+jaws, bar)."""
    T = rot_about(COLLAR, PHI_REST * p)
    kn = apply(T, KNUCKLE)
    J = rot_about(kn, (-K["g_ang"] - PHI_REST) * p)
    F = np.vstack([J, [0, 0, 1]]) @ np.vstack([T, [0, 0, 1]])
    return F[:2], T


def liquid(img, K, F, level, slosh=0.0, tint=0.0):
    """The cognac, drawn: inside the bowl, below a surface that stays level with the world (tilted only
    by `slosh` degrees while the glass is jerked). level is the volume, 1 = drink_01's."""
    H, W = K["H"], K["W"]
    bowl = apply(F, BOWL01.T).T if False else np.array([apply(F, q) for q in BOWL01])
    bm = np.zeros((H, W), np.uint8); cv2.fillPoly(bm, [np.round(bowl * 4).astype(np.int32)], 255, cv2.LINE_AA, shift=2)
    bmf = bm.astype(np.float32) / 255
    ys = np.arange(H, dtype=np.float32)[:, None]; xs = np.arange(W, dtype=np.float32)[None, :]
    cx = bowl[:, 0].mean()
    tilt = np.tan(np.radians(slosh)) * (xs - cx)
    # the surface height that holds this volume
    rows = bmf.sum(1)
    target = level * K["full_area"]
    acc = np.cumsum(rows[::-1])[::-1]                       # area below each row
    y_s = float(np.argmin(np.abs(acc - target))) if target > 1 else float(H)
    below = smooth((ys - (y_s + tilt) + 1.0) / 2.0) * bmf
    if below.max() < 1e-3: return img
    depth = np.clip((ys - y_s) / 70.0, 0, 1)
    base = np.array([30, 92, 170], np.float32) * (1 - depth[..., None] * 0.6) + np.array([12, 40, 100], np.float32) * depth[..., None] * 0.6   # cognac: gold at the top, brown in the deep
    base = base * (1 - tint) + np.array([20, 25, 140], np.float32) * tint
    sp = K["glass_w"]
    hp = sp - cv2.GaussianBlur(sp, (0, 0), 2.5)
    liq = base + hp * 1.1 + np.exp(-((ys - (y_s + tilt)) / 1.3) ** 2)[..., None] * np.array([90, 160, 220], np.float32) * 0.7
    a = below[..., None] * 0.86
    return img * (1 - a) + liq * a


STEM_LINE = ((246.0, 885.0), (262.0, 818.0))
RIM = [(275.0, 661.0), (300.0, 661.0), (320.0, 667.0), (340.0, 677.0), (360.0, 690.0), (375.0, 705.0), (387.0, 720.0)]   # the empty glass's rim, back to lip    # inside the hollow stem, foot -> bowl (drink_01)


def refill_stem(img, F, k, t):
    """The bottomless glass: cognac threads up the hollow stem with bubbles while it refills."""
    if k < 0.01: return img
    a, b = np.array(apply(F, STEM_LINE[0])), np.array(apply(F, STEM_LINE[1]))
    lay = np.zeros(img.shape[:2], np.float32)
    cv2.line(lay, tuple(np.round(a).astype(int)), tuple(np.round(b).astype(int)), 1.0, 5, cv2.LINE_AA)
    lay = cv2.GaussianBlur(lay, (0, 0), 1.0)[..., None] * 0.9 * k
    img = img * (1 - lay) + np.array([30, 110, 215], np.float32) * lay
    hl = np.zeros(img.shape[:2], np.float32)                                   # a bright core: the thread catches the light
    cv2.line(hl, tuple(np.round(a).astype(int)), tuple(np.round(b).astype(int)), 1.0, 1, cv2.LINE_AA)
    img = img + cv2.GaussianBlur(hl, (0, 0), 0.6)[..., None] * k * np.array([60, 120, 160], np.float32)
    r = np.random.default_rng(5)
    for i in range(7):
        q = ((t * 1.6 + i / 7.0 + r.uniform(0, 0.1)) % 1.0)
        P = a + (b - a) * q + r.normal(0, 1.2, 2)
        cv2.circle(img, (int(P[0]), int(P[1])), 2, (190, 225, 245), -1, cv2.LINE_AA)
    return img


def glass_bg(img, K):
    """What lies behind the glass and tongs: the clean wall and his own lips (never the glass's pixels).
    The face is warped on this layer only; the glass is laid over it afterwards, so it never bends with him."""
    lm = K["lips_m"][..., None]
    base = K["clean"] * (1 - lm) + K["lips_clean"] * lm
    zone = np.clip(K["zone"] + K["lips_m"], 0, 1)[..., None]
    return img * (1 - zone) + base * zone


def glass(img, K, p, level=1.0, lips_open=None, slosh=0.0, refill=0.0, t=0.0, tilt=0.0):
    """The tongs turn about the collar so their tip follows the stem; the glass is one rigid drawing
    (an empty crystal glass, Gemini edit 2 of drink_01, aligned and colour-matched) with the cognac drawn
    inside it. level: 1 full .. 0 empty."""
    H, W = K["H"], K["W"]
    F, T = glass_pose_tilt(K, p, tilt)
    ta = cv2.warpAffine(K["bar"], T, (W, H))[..., None]
    img = img * (1 - ta) + cv2.warpAffine(K["A"], T, (W, H), flags=cv2.INTER_CUBIC) * ta
    # the glass: transparent - its own pixels only where the crystal catches light
    sw = np.clip(cv2.warpAffine(K["glass"], F, (W, H), flags=cv2.INTER_CUBIC), 0, 255)
    gw = cv2.warpAffine(K["gE"], F, (W, H))
    K["glass_w"] = sw
    lum = sw.mean(2); hpl = lum - cv2.GaussianBlur(lum, (0, 0), 6)
    gf = cv2.warpAffine(K["gface"], F, (W, H))
    alpha = np.clip(0.30 + np.abs(hpl) / 40 + np.clip(hpl, 0, None) / 30, 0, 1) * gw * (1 - gf)
    hs = cv2.GaussianBlur(hpl, (0, 0), 1.2)
    shine = np.clip((hs - 20) / 22, 0, 1) * gw * gf * 0.35                      # over the edit's lips: only the strongest lights
    img = img * (1 - alpha[..., None]) + sw * alpha[..., None]
    img = img * (1 - shine[..., None]) + np.array([225, 235, 240], np.float32) * shine[..., None]
    img = liquid(img, K, F, level, slosh)
    rim = np.array([apply(F, q) for q in RIM])                                  # the rim: one clean line, drawn
    lay = np.zeros((H, W), np.float32)
    cv2.polylines(lay, [np.round(rim * 4).astype(np.int32)], False, 1.0, 2, cv2.LINE_AA, shift=2)
    lay = cv2.GaussianBlur(lay, (0, 0), 0.6)[..., None] * 0.55
    img = img * (1 - lay) + np.array([215, 228, 236], np.float32) * lay
    img = refill_stem(img, F, refill, t)
    ja = cv2.warpAffine(K["jaws"], F, (W, H))[..., None]                     # the jaws, over the stem
    img = img * (1 - ja) + cv2.warpAffine(K["A"], F, (W, H), flags=cv2.INTER_CUBIC) * ja
    return img, T


def strings(img, K, Mb, T, slack=0.0, wob=0.0):
    """Upper string: pulley -> the bowl's tie (turns with the bowl). Lower: pulley -> the tongs' knot.
    slack 0 taut (straight), 1 sagging."""
    col = K["str_col"]
    def seg(p0, p1, sag):
        n = 60; t = np.linspace(0, 1, n)
        x = p0[0] + (p1[0] - p0[0]) * t; y = p0[1] + (p1[1] - p0[1]) * t + sag * 4 * t * (1 - t)
        return np.stack([x, y], 1)
    tie = apply(Mb, BOWL_TIE); knot = apply(T, TONG_TIE)
    lay = np.zeros(img.shape[:2], np.float32); sh = np.zeros_like(lay)
    for pts in (seg(EMB_STRING_A, tie, 26 * slack + wob), seg(PULLEY_L, knot, -0.7 * wob)):   # wob: the rope still humming after it snapped
        P = (pts * 4).astype(np.int32)
        cv2.polylines(lay, [P], False, 1.0, 3, cv2.LINE_AA, shift=2)
        cv2.polylines(sh, [P + np.array([10, 14])], False, 1.0, 3, cv2.LINE_AA, shift=2)
    sh = cv2.GaussianBlur(sh, (0, 0), 2.0) * 0.35
    img = img * (1 - sh[..., None])
    lay = cv2.GaussianBlur(lay, (0, 0), 0.6)[..., None]
    shade = col * (0.95 + 0.05 * np.sin(np.arange(img.shape[1])[None, :, None] * 0.9))
    return img * (1 - lay) + shade * lay


def pulley(img, K, ang, shake=0.0):
    """The pulley's wheel turns by the rope it lets through; shake: its bracket shudders (px) on the yank."""
    if abs(shake) > 0.05:
        H, W = K["H"], K["W"]
        m = np.zeros((H, W), np.uint8); cv2.rectangle(m, (60, 100), (185, 205), 255, -1)
        mf = feather(m, 6)[..., None]
        img = img * (1 - mf) + cv2.warpAffine(img, np.float32([[1, 0, shake], [0, 1, 0.5 * shake]]), (W, H), flags=cv2.INTER_CUBIC) * mf
    if abs(ang) < 0.05: return img
    H, W = K["H"], K["W"]
    m = np.zeros((H, W), np.uint8); cv2.circle(m, (int(PULLEY[0]), int(PULLEY[1])), int(PULLEY_R), 255, -1)
    mf = feather(m, 1.0)[..., None]
    M = rot_about(PULLEY, ang)
    return img * (1 - mf) + cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_CUBIC) * mf


def bellows(img, K, b):
    """b > 0 swollen, b < 0 squeezed: the free end moves along the bellows' axis, the bracket end stays."""
    if abs(b) < 0.01: return img
    x0, y0, x1, y1 = BELLOWS
    sx = 1 + b
    reg_clean = K["bell_clean"]
    out = img.copy()
    out[y0:y1, x0:x1] = reg_clean[y0:y1, x0:x1]
    xs = np.arange(x0, min(W_ := img.shape[1], int(x0 + (x1 - x0) * sx) + 1), dtype=np.float32)
    yy, xx = np.mgrid[y0:y1, x0:x0 + len(xs)].astype(np.float32)
    src_x = x0 + (xx - x0) / sx
    warped = cv2.remap(img, src_x, yy, cv2.INTER_CUBIC)
    m = K["bell_m"][y0:y1, x0:x0 + len(xs)]
    msrc = cv2.remap(K["bell_m"], src_x, yy, cv2.INTER_LINEAR)[..., None]
    out[y0:y1, x0:x0 + len(xs)] = out[y0:y1, x0:x0 + len(xs)] * (1 - msrc) + warped * msrc
    return out


def chin_back(img, k):
    """Refusal: the lips and chin draw back from the glass (up to 9 px), the face behind them holds."""
    if k < 0.01: return img
    x0, y0, x1, y1 = 300, 620, 620, 940
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    f = np.exp(-(((xx - 420) / 95) ** 2 + ((yy - 770) / 120) ** 2))
    out = img.copy()
    out[y0:y1, x0:x1] = cv2.remap(img, (xx - 9 * k * f).astype(np.float32), yy, cv2.INTER_CUBIC)
    return out


TUBE_R = 7.0


def tube_slug(img, s, t=0.0):
    """The sip, a slug of liquid in the tube: amber with a bright meniscus at each end and a few bubbles,
    dissolving into the red as it climbs (alcohol into the bloodstream). s: 0 chin .. 1 bellows."""
    if s <= 0.0 or s >= 1.0: return img
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(TUBE, axis=0).T))]
    Ltot = d[-1]
    def at(L):
        L = np.clip(L, 0, Ltot); i = np.clip(np.searchsorted(d, L) - 1, 0, len(TUBE) - 2)
        q = (L - d[i]) / (d[i + 1] - d[i]); return TUBE[i] * (1 - q) + TUBE[i + 1] * q
    head = s * (Ltot + 90); tail = head - 90
    pts = np.array([at(L) for L in np.linspace(max(tail, 0), min(head, Ltot), 40)])
    if len(pts) < 2 or np.allclose(pts[0], pts[-1]): return img
    lay = np.zeros(img.shape[:2], np.float32)
    cv2.polylines(lay, [np.round(pts * 4).astype(np.int32)], False, 1.0, int(2 * TUBE_R), cv2.LINE_AA, shift=2)
    lay = cv2.GaussianBlur(lay, (0, 0), 1.2)
    red = smooth((s - 0.2) / 0.7)
    col = np.array([30, 105, 205], np.float32) * (1 - red) + np.array([30, 25, 150], np.float32) * red
    a_ = (lay * (0.9 - 0.5 * red))[..., None]
    img = img * (1 - a_) + col * a_
    for P, on in ((pts[0], tail > 0), (pts[-1], head < Ltot)):           # menisci
        if on: cv2.circle(img, (int(P[0]), int(P[1])), int(TUBE_R) - 1, (170, 215, 240), 1, cv2.LINE_AA)
    r = np.random.default_rng(3)
    for i in range(4):                                                     # bubbles riding inside
        P = at(tail + (head - tail) * ((0.2 + 0.2 * i + 0.05 * np.sin(t * 9 + i)) % 1.0)) + r.normal(0, 2, 2)
        cv2.circle(img, (int(P[0]), int(P[1])), 2, (185, 215, 235), -1, cv2.LINE_AA)
    return img


IRIS_C = (543.0, 536.0)
IRIS_R = 10.0
HOLE_R = 15


def eye_rig(K):
    """The iris as a sprite that slides inside the eye opening; the white it uncovers is the eye's own."""
    H, W = K["H"], K["W"]
    A = K["A"]
    opening = np.zeros((H, W), np.uint8); cv2.ellipse(opening, (528, 535), (30, 11), -4, 0, 360, 255, -1)
    iris = np.zeros((H, W), np.uint8); cv2.circle(iris, (int(IRIS_C[0]), int(IRIS_C[1])), int(IRIS_R + 1), 255, -1)
    hm = np.zeros((H, W), np.uint8); cv2.circle(hm, (int(IRIS_C[0]) + 1, int(IRIS_C[1])), HOLE_R, 255, -1)
    hole = (hm & opening)                                                       # the iris and its dark rim
    wl = A[531:539, 514:522].reshape(-1, 3).mean(0)                             # the white left of the iris
    wr = A[531:538, 557:561].reshape(-1, 3).mean(0)                             # the outer corner, in shadow
    xx = np.arange(W, dtype=np.float32)[None, :, None]; yy_ = np.arange(H, dtype=np.float32)[:, None, None]
    t_ = np.clip((xx - 528) / 32, 0, 1)
    sclera = wl * (1 - t_) + wr * t_
    sclera = sclera * (0.86 + 0.14 * smooth((yy_ - 527) / 8)) * 0.97           # the upper lid's light shadow: no grey patch
    grain = cv2.GaussianBlur(np.random.default_rng(4).normal(0, 6, (H, W)).astype(np.float32), (0, 0), 1.0)[..., None]
    sclera = sclera + grain
    hf = feather(hole, 1.5)[..., None]
    clean = A * (1 - hf) + sclera * hf
    K["eye_clean"] = clean
    K["eye_open"] = feather(cv2.erode(opening, np.ones((3, 3), np.uint8)), 1.0)
    K["iris_a"] = feather(iris, 0.9)


def eye_away(img, K, k, gx=0.0, gy=0.0):
    """The iris slides inside the lids. k: away from the glass (back, 7 px). (gx, gy): toward the glass
    (left and down, px) - he watches it. The lids clip it; the white it leaves is the eye's own."""
    dx, dy = 7 * k - gx, -1.0 * k + gy
    if abs(dx) < 0.05 and abs(dy) < 0.05: return img
    if "eye_clean" not in K: eye_rig(K)
    H, W = K["H"], K["W"]
    x0, y0, x1, y1 = 480, 505, 590, 565
    o = K["eye_open"][y0:y1, x0:x1, None]
    reg = img[y0:y1, x0:x1]
    base = reg * (1 - o) + K["eye_clean"][y0:y1, x0:x1] * o
    # the eye is a ball: the further the iris turns from where it was painted, the narrower it looks
    sx = 1 - 0.28 * min(abs(dx) / 21.0, 1.0)
    cx, cy = IRIS_C
    M = np.float32([[sx, 0, cx * (1 - sx) + dx], [0, 1, dy]])
    ia = cv2.warpAffine(K["iris_a"], M, (W, H))[y0:y1, x0:x1, None] * o
    ic = cv2.warpAffine(K["A"], M, (W, H), flags=cv2.INTER_CUBIC)[y0:y1, x0:x1]
    out = img.copy(); out[y0:y1, x0:x1] = base * (1 - ia) + ic * ia
    return out


def lips_press(img, k):
    """Refusal: the lips press into a line (pulled toward the mouth line, the corner tightened, darker)."""
    if k < 0.01: return img
    x0, y0, x1, y1 = 345, 680, 480, 790
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    f = np.exp(-(((xx - 410) / 45) ** 2 + ((yy - 731) / 30) ** 2))
    out = img.copy()
    out[y0:y1, x0:x1] = cv2.remap(img, xx.astype(np.float32), (yy - (yy - 731) * 0.35 * k * f).astype(np.float32), cv2.INTER_CUBIC)
    line = np.exp(-((yy - 731) / 2.2) ** 2) * np.exp(-((xx - 405) / 40) ** 2) * 0.35 * k
    out[y0:y1, x0:x1] *= (1 - line)[..., None]
    return out


JAW_HINGE = (700.0, 690.0)


def jaw_dip(img, k):
    """At the sip the jaw drops ~3 deg about its hinge under the ear: the chin moves ~8 px, the lower lip
    rolls out under the rim. The upper lip, the moustache and the nose stay."""
    if k < 0.01: return img
    x0, y0, x1, y1 = 300, 700, 760, 960
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    ang = np.radians(3.0 * k)
    dx, dy = xx - JAW_HINGE[0], yy - JAW_HINGE[1]
    # forward motion of a jaw point: rotate (clockwise on screen, chin down) about the hinge
    mx = dx * np.cos(ang) - dy * np.sin(ang) - dx
    my = dx * np.sin(ang) + dy * np.cos(ang) - dy
    mx, my = -mx, -my                                                       # the chin is left of the hinge: down = this way
    w = smooth((yy - 738) / 14) * smooth((740 - xx) / 60) * smooth((945 - yy) / 40)
    out = img.copy()
    out[y0:y1, x0:x1] = cv2.remap(img, (xx - mx * w).astype(np.float32), (yy - my * w).astype(np.float32), cv2.INTER_CUBIC)
    return out


def swallow(img, k):
    """One swallow: a bump runs up the throat above the collar and back."""
    if k < 0.01: return img
    x0, y0, x1, y1 = 520, 860, 700, 1000
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    cy = 965 - 55 * k
    f = np.exp(-(((xx - 600) / 32) ** 2 + ((yy - cy) / 18) ** 2)) * k
    out = img.copy()
    out[y0:y1, x0:x1] = cv2.remap(img, (xx + 8 * f).astype(np.float32), (yy + 3 * f).astype(np.float32), cv2.INTER_CUBIC)
    out[y0:y1, x0:x1] *= (1 + 0.12 * f - 0.10 * np.roll(f, 14, 1))[..., None]
    return out


FITTING = (482.0, 885.0)


def fitting_kick(img, k):
    """The swallow arrives at the brass fitting under the chin: it bulges and kicks (5 %)."""
    if k < 0.01: return img
    x0, y0, x1, y1 = 420, 840, 545, 935
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    f = np.exp(-(((xx - FITTING[0]) / 34) ** 2 + ((yy - FITTING[1]) / 26) ** 2))
    sc = 0.06 * k * f
    out = img.copy()
    out[y0:y1, x0:x1] = cv2.remap(img, (xx - (xx - FITTING[0]) * sc).astype(np.float32), (yy - (yy - FITTING[1]) * sc - 2.0 * k * f).astype(np.float32), cv2.INTER_CUBIC)
    out[y0:y1, x0:x1] *= (1 + 0.10 * k * f)[..., None]
    return out


HEAD_PIVOT = (690.0, 940.0)


def head_turn(img, K, ang, back=0.0, pivot=None):
    """Refusal: the head - with the brain's bowl, the bellows and the top of the tube riding on it - turns
    away from the glass (ang deg, chin up) and draws back (back px). The collar, the coat and the stand stay.
    Returns the image and the forward transform (for the rope's tie on the bowl)."""
    M = rot_about(HEAD_PIVOT if pivot is None else pivot, -ang); M[0, 2] += back
    if abs(ang) < 0.02 and abs(back) < 0.1: return img, M
    H, W = K["H"], K["W"]
    if "head_w" not in K:
        m = np.zeros((H, W), np.float32)
        cv2.ellipse(m, (700, 450), (360, 470), 0, 0, 360, 1.0, -1)
        m = cv2.GaussianBlur(m, (0, 0), 35)
        yy = np.arange(H, dtype=np.float32)[:, None]
        m *= 1 - smooth((yy - 860) / 90)                                       # fades out above the collar
        xx = np.arange(W, dtype=np.float32)[None, :]
        m *= smooth((xx - 200) / 90)                                           # the stand and pulley stay put
        K["head_w"] = np.clip(m * 1.4, 0, 1)
    w = K["head_w"]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    fx = M[0, 0] * xx + M[0, 1] * yy + M[0, 2] - xx
    fy = M[1, 0] * xx + M[1, 1] * yy + M[1, 2] - yy
    out = cv2.remap(img, (xx - fx * w).astype(np.float32), (yy - fy * w).astype(np.float32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    return out, M


def lids_droop(img, k):
    """Reward: the upper lid sinks over the eye (6 px), heavy."""
    if k < 0.01: return img
    x0, y0, x1, y1 = 480, 495, 600, 570
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    fy = np.where(yy < 528, np.clip((yy - 500) / 28, 0, 1), np.clip((548 - yy) / 20, 0, 1))
    fx = np.clip(1 - np.abs(xx - 535) / 50, 0, 1)
    out = img.copy(); out[y0:y1, x0:x1] = cv2.remap(img, xx, (yy - 6 * k * fx * fy).astype(np.float32), cv2.INTER_CUBIC)
    return out


def warm(img, k):
    """After the drink: a faint flush over cheek and nose."""
    if k < 0.01: return img
    H, W = img.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    f = np.exp(-(((xx - 480) / 110) ** 2 + ((yy - 640) / 120) ** 2)) * k
    return img * (1 + f[..., None] * np.array([-0.04, -0.03, 0.07], np.float32))


def lip_contact(img, k):
    """While the rim rests on it, the lower lip is pressed in a touch (2 px) - only during contact."""
    if k < 0.01: return img
    x0, y0, x1, y1 = 350, 715, 450, 780
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    f = np.exp(-(((xx - 395) / 26) ** 2 + ((yy - 748) / 15) ** 2)) * k
    out = img.copy(); out[y0:y1, x0:x1] = cv2.remap(img, (xx + 3.0 * f).astype(np.float32), (yy - 4.0 * f).astype(np.float32), cv2.INTER_CUBIC)
    out[y0:y1, x0:x1] *= (1 - 0.10 * f * smooth((yy - 742) / 6))[..., None]      # pressed: a shade under the rim
    return out


def smile(img, k):
    """Pleasure: the mouth corner under the moustache lifts (4 px) and the cheek rises a touch."""
    if k < 0.01: return img
    x0, y0, x1, y1 = 380, 640, 560, 800
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    corner = np.exp(-(((xx - 448) / 22) ** 2 + ((yy - 752) / 14) ** 2))
    cheek = np.exp(-(((xx - 490) / 45) ** 2 + ((yy - 700) / 35) ** 2))
    dy = (4.5 * corner + 2.5 * cheek) * k; dx = -1.5 * corner * k
    out = img.copy()
    out[y0:y1, x0:x1] = cv2.remap(img, (xx - dx).astype(np.float32), (yy + dy).astype(np.float32), cv2.INTER_CUBIC)
    out[y0:y1, x0:x1] *= (1 - 0.08 * corner * k)[..., None]                    # the crease deepens
    return out


def blink(img, k):
    """One blink, in the freedom: the lid closes all the way and opens."""
    if k < 0.01: return img
    return lids_droop(img, 2.6 * k)


def frame_from(K, s):
    t = s.get("u", 0.0)
    img = K["A"].copy()
    img = glass_bg(img, K)
    # the face, on its own layer: the mouth corners stay in the face, nothing follows the glass
    img = jaw_dip(img, s.get("jaw", 0.0))
    img = lip_contact(img, s.get("contact", 0.0))
    img = swallow(img, s.get("swallow", 0.0))
    img = fitting_kick(img, s.get("kick", 0.0))
    img = warm(img, s.get("warmth", 0.0))
    img = eye_away(img, K, s.get("away", 0.0), 21.0 * s.get("track", 0.0), 2.0 * s.get("track", 0.0))
    img = lids_droop(img, max(s.get("lids", 0.0), 0.35 * s.get("track", 0.0) + 0.25 * s.get("away", 0.0)))   # the upper lid follows the gaze
    img = blink(img, max(s.get("blink", 0.0), s.get("shut", 0.0)))
    img = lips_press(img, s.get("press", 0.0))
    img = smile(img, s.get("smile", 0.0))
    # the machine on the head
    img = bellows(img, K, s.get("bellows", 0.0))
    img, Mb = brain(img, K, s["brain"], s.get("crave", 0.0), s.get("swell", 0.0), s.get("reward", 0.0), s.get("spread", 0.0), t)
    img = tube_slug(img, s.get("slug", 0.0), t)
    # the head turns away, carrying all of it
    img, Mh = head_turn(img, K, s.get("turn", 0.0), s.get("back", 0.0))
    if s.get("sway", 0.0) > 0.01:                                              # bliss: the head sinks back, the lips stay on the rim
        img, Ms = head_turn(img, K, s["sway"], 0.0, LIP_C)
        Mh = (np.vstack([Ms, [0, 0, 1]]) @ np.vstack([Mh, [0, 0, 1]]))[:2]
    # the machine off the head: the glass, the rope, the pulley
    img, Tm = glass(img, K, s["p"], s["level"], None, s.get("slosh", 0.0), s.get("refill", 0.0), t, s.get("tilt", 0.0))
    Mbh = (np.vstack([Mh, [0, 0, 1]]) @ np.vstack([Mb, [0, 0, 1]]))[:2]
    img = strings(img, K, Mbh, Tm, s["slack"], s.get("wob", 0.0))
    img = pulley(img, K, s.get("pulley", 0.0), s.get("shake", 0.0))
    if s.get("glint", 0.0) > 0.02:                                             # the glass stops dead at his lips: a glint runs along the rim
        F, _ = glass_pose_tilt(K, s["p"], s.get("tilt", 0.0))
        q = s["glint_pos"]
        P = np.array(RIM[0]) * (1 - q) + np.array(RIM[-1]) * q
        x, y = apply(F, P)
        x0, y0 = int(x) - 45, int(y) - 45
        yy, xx = np.mgrid[y0:y0 + 90, x0:x0 + 90].astype(np.float32)
        dx, dy = xx - x, yy - y
        star = np.exp(-(dx / 1.8) ** 2 - (dy / 22) ** 2) + np.exp(-(dx / 22) ** 2 - (dy / 1.8) ** 2) + 1.5 * np.exp(-(dx ** 2 + dy ** 2) / 24)
        img = img.copy(); img[y0:y0 + 90, x0:x0 + 90] += (star * s["glint"] * 0.9)[..., None] * np.array([200, 235, 255], np.float32)
    img = look.credit_plate(img, cx=207, cy=1080, size=13)
    return look.finish(img, s.get("z", 1.0), s.get("grade", 0.0))


STILLS = {
    "1_sip":     dict(p=0.0, level=0.55, lips_open=1.0, brain=1.5, flush=0.0, pulse=0, slack=0.0, bolus=0, away=0, press=0, z=1.05, bellows=0.08),
    "2_refusal": dict(p=1.0, level=1.0, lips_open=0.0, brain=0.0, flush=0.8, pulse=0.6, slack=1.0, bolus=0.55, red=0.6, away=1, press=1, chin=1, z=1.0, bellows=-0.2),
    "3_yank":    dict(p=0.45, level=1.0, lips_open=0.0, brain=5.0, flush=1.0, pulse=1.0, slack=0.0, bolus=0, away=0.6, press=0.7, chin=0.6, z=1.02, slosh=9, pulley=-60, bellows=0.12),
}

if __name__ == "__main__":
    from timeline import N, state
    ap = argparse.ArgumentParser()
    ap.add_argument("--stills", nargs="*", type=float)
    ap.add_argument("--fps", type=int, default=30, choices=[30, 60])
    ap.add_argument("--part", default="0/1")
    a = ap.parse_args()
    K = load()
    out = os.path.join(ROOT, "build"); os.makedirs(out, exist_ok=True)
    if a.stills is not None:
        for c in a.stills:
            cv2.imwrite(os.path.join(out, "still_%05.1f.png" % c), frame_from(K, state(c)))
        raise SystemExit
    sub = a.fps // 30
    fd = os.path.join(out, "f" if sub == 1 else "f60"); os.makedirs(fd, exist_ok=True)
    k0, kn = (int(x) for x in a.part.split("/"))
    only = os.environ.get("ONLY")
    rng_ = range(*map(int, only.split(":"))) if only else range(N * sub)
    for i in [j for j in rng_ if j % kn == k0]:
        cv2.imwrite(os.path.join(fd, "%04d.png" % i), frame_from(K, state(i / sub)))
