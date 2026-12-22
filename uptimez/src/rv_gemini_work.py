"""Approved. (E16): work frames for the cast's Gemini hands (hands plan v1, steps 7 and 7b; Tomas "proceed", 19 Dec).

One Gemini paint per rig POSE (a cut-out holds only for the pose it was painted on: Coming to the Meeting ledger 44):
the pose's first shot is drawn again exactly as on board v4 (night, props, canon hands as the guide), with the camera
pushed in on that person so the hands are big, then doubled to 1080x1920 (E16's 2.5/6.8 work frames were the stills
at 2x). Tomas paints the hands in Gemini with the character's prompt; the cut-out is what the paint changed against
this frame (rv_board4_patch / ctm_big_hands' method), laid in the rig's own coordinates in every shot of the pose.

  python3 rv_gemini_work.py [ids]   ->  ../the-review/gemini_hands/<id>_work.png, <id>_prompt.txt, poses.json, sheet
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
OUT = os.path.join(HERE, "..", "the-review", "gemini_hands")

# id: (who, the first shot, the other shots of the pose, what the hands do; props they touch)
POSES = {
    # Father, standing (dh_cast.father, pose angles from the board)
    "F1": ("father", "1.4a", [], "his left hand (right of the image) hangs relaxed; his right hand (left of the image) holds the folded grey metal chair by its top edge under his arm"),
    "F2": ("father", "1.4b", [], "one hand rests on the top of the opened grey folding chair's back, the other hangs relaxed"),
    "F3": ("father", "1.7a", ["1.7b", "6.10a"], "his raised hand pinches the thin cord of the paper ticket (REVIEW) hanging from the throne's crown, between the thumb and the side of the index finger, the ticket's words fully visible; the other hand hangs relaxed"),
    "F3h": ("father", "1.7h", [], "as F3 but at the top of a small hop: the raised hand pinches the cord just above the ticket; the other hand hangs relaxed"),
    "F4": ("father", "4.2b a", ["4.2b b"], "both hands hang relaxed at his sides, calm, slightly curled"),
    "F5": ("father", "6.1", ["6.3a", "6.7b", "6.9"], "both hands hang relaxed at his sides, calm, slightly curled"),
    "F6": ("father", "6.10b", [], "one hand carries the folded grey chair by its frame at his side, the other holds the folded paper report by its edge"),
    # Father, seated on the folding chair (rv_poses.father_folding)
    "FS1": ("father", "2.1", ["2.3"], "seated: his raised hand shows an open palm toward the throne, fingers together, a firm 'no'; the other hand rests on his knee"),
    "FS2": ("father", "5.9", ["5.2", "5.10"], "seated: both hands rest on his knees, calm"),
    "FS3": ("father", "5.3", [], "seated: his raised hand takes the invoice sheet between the thumb (in front) and the fingertips (behind), the words and the red stamp fully visible; the other hand rests on his knee"),
    # the Client (client_ps, E16's work clothes)
    "C1": ("client", "3.2", ["3.7a"], "both hands hang relaxed at his sides: big, heavy, knuckly hands of a strong man"),
    # Don (don_ps / rv_poses)
    "D-sleep": ("don", "1.1a", ["1.1c", "1.1b1", "7.1b0", "7.1b1", "7.1b2", "7.2"], "asleep across the throne: both hands limp and relaxed, fingers loosely curled"),
    "D-back": ("don", "1.4a", ["1.1b2", "1.4b"], "lying on his back on the floor: both hands lie limp on the floor beside him"),
    "D-back2": ("don", "2.1", [], "lying on his back, starting to get up: both palms pushing on the floor"),
    "D-stand": ("don", "5.9", ["3.2", "3.4a", "3.7a", "3.7b", "3.7c", "4.2b a", "5.8b", "6.1", "6.3a", "6.4"], "both hands hang relaxed at his sides"),
    "D-palms": ("don", "4.2b b", [], "both hands raised in front of his belly, palms up, he looks down at them"),
    "D-52": ("don", "5.2", [], "stepping back: one open palm raised a little in front of him, the other hangs relaxed"),
    "D-fists": ("don", "6.7", ["6.7b", "6.9", "6.10b"], "both fists on his hips, elbows out"),
    "D-point": ("don", "6.5", ["6.6"], "his raised hand points one index finger up toward the robot's screen, not touching it; the other hand hangs relaxed"),
    "D-point3": ("don", "6.5", ["6.6"], "his raised hand on the right of the image points ONE straight index finger at the small face on the robot's round dark screen above it (the screen that says \"APPROVER: CEO\"), not touching it; the other hand hangs relaxed"),
    "D-510": ("don", "5.10", [], "his raised hand rests flat on the gold edge of the throne's back, tilting it back proudly; the other hand hangs relaxed"),
    "D-report": ("don", "7.1a1", ["7.1a2"], "one hand holds the folded paper report's tail by its edge in front of him; the other hangs relaxed"),
}
ZOOM = {"father": 2.0, "client": 2.0, "don": 2.0}
# per pose (dx, dy, zoom) in world units, where the default centre on the head cut a hand off (looked at, 19 Dec)
CAMFIX = {"F1": (-15, 0, 3.2), "F3": (-18, -22, 3.6), "F3h": (-34, -28, 3.6), "F6": (0, 10, 3.2),
          "D-sleep": (-8, 25, 3.4), "D-back": (45, -45, 2.6), "D-back2": (45, -45, 2.6), "D-point": (25, -10, 4.2), "D-point3": (45, -15, 4.2)}


def _prompt(who, hands_line):
    p = {
        "father": open(os.path.join(HERE, "..", "the-review", "gemini_hands", "_father_base.txt")).read(),
        "don": open(os.path.join(HERE, "..", "the-review", "gemini_hands", "_don_base.txt")).read(),
        "client": open(os.path.join(HERE, "..", "the-review", "gemini_hands", "_client_base.txt")).read(),
    }[who]
    return p.replace("[POSE]", hands_line)


def prompt_for(pid):
    who, sid, others, hands_line = POSES[pid]
    return _prompt(who, hands_line).replace("{FILE}", "%s_work.png" % pid)


def build(ids):
    import rv_board4_all as ALL
    A6, A1 = ALL.A6, ALL.A1
    meta = {}
    for pid in ids:
        who, sid, others, hands_line = POSES[pid]
        spec_fn = A1.SHOTS[sid]
        sp = spec_fn()
        heads = {}
        draw0 = sp["draw"]

        def draw(k, draw0=draw0):
            h = draw0(k) or {}
            heads.update(h)
            return h
        sp0 = dict(sp)
        sp0["draw"] = draw
        A1.SHOTS[sid] = lambda sp0=sp0: dict(sp0)
        try:
            A6.still(sid)                                   # once at the shot's own camera: where is he
        finally:
            A1.SHOTS[sid] = spec_fn
        hx, hy = heads[who][0], heads[who][1]
        cx, cy, z = sp["cam"]
        z2 = z * ZOOM[who]
        tx, ty = hx, hy + 55 * (1.0 / max(z, 1e-3)) * 1.6     # the frame's middle a little under his head: the hands
        if pid in CAMFIX:
            dx, dy, z2 = CAMFIX[pid]
            tx, ty = tx + dx, ty + dy
        sp1 = dict(sp)
        sp1["cam"] = (tx, ty, z2)
        A1.SHOTS[sid] = lambda sp1=sp1: dict(sp1)
        try:
            im, f, n = A6.still(sid)
        finally:
            A1.SHOTS[sid] = spec_fn
        big = im.convert("RGB").resize((1080, 1920), Image.LANCZOS)
        big.save(os.path.join(OUT, "%s_work.png" % pid))
        with open(os.path.join(OUT, "%s_prompt.txt" % pid), "w") as fh:
            fh.write(prompt_for(pid))
        meta[pid] = dict(who=who, shot=sid, shots=[sid] + others, cam=[tx, ty, z2], shot_cam=list(sp["cam"]), head=[hx, hy])
        print(pid, sid, "cam", (round(tx), round(ty), round(z2, 2)), "faults" if f else "")
    p = os.path.join(OUT, "poses.json")
    old = json.load(open(p)) if os.path.exists(p) else {}
    old.update(meta)
    json.dump(old, open(p, "w"), indent=1)
    return meta


def sheet(ids, out):
    f = ImageFont.truetype("DejaVuSans-Bold.ttf", 18)
    tw, th = 270, 480
    cols = 6
    rows = (len(ids) + cols - 1) // cols
    S = Image.new("RGB", (cols * (tw + 10) + 10, rows * (th + 40) + 10), (240, 240, 240))
    d = ImageDraw.Draw(S)
    for i, pid in enumerate(ids):
        im = Image.open(os.path.join(OUT, "%s_work.png" % pid)).resize((tw, th), Image.LANCZOS)
        x, y = 10 + (i % cols) * (tw + 10), 10 + (i // cols) * (th + 40)
        S.paste(im, (x, y + 30))
        d.text((x, y + 4), "%s  %s" % (pid, POSES[pid][1]), fill=(180, 0, 0), font=f)
    S.save(out)


if __name__ == "__main__":
    ids = sys.argv[1:] or list(POSES)
    build(ids)
    sheet(ids, "/tmp/rv_gemini_work_sheet.png")


# ---- the cut-out (19 Dec): Gemini's paint against the same frame drawn with the person's hands off -------------------
def render(pid, hands=True):
    """the pose's work frame again (540x960, the camera of poses.json), with or without the hands (all of them)"""
    import rv_board4_all as ALL
    import ctm_big_hands as BH
    A6, A1 = ALL.A6, ALL.A1
    meta = json.load(open(os.path.join(OUT, "poses.json")))[pid]
    sid = meta["shot"]
    spec_fn = A1.SHOTS[sid]
    sp = dict(spec_fn())
    sp["cam"] = tuple(meta["cam"])
    import rv_gemini_hands as gh
    keep_on, keep_dry = set(gh.POSES_ON), gh.DRY[0]
    if hands:                                   # the work frame: the coded hands (the guide Gemini paints over)
        gh.POSES_ON.discard(pid)
    else:                                       # the base: the film's own way of drawing the pose without hands
        gh.POSES_ON.add(pid); gh.DRY[0] = True
        gh.install_poses()
    A1.SHOTS[sid] = lambda sp=sp: dict(sp)
    try:
        im, f, n = A6.still(sid)
    finally:
        A1.SHOTS[sid] = spec_fn
        gh.POSES_ON.clear(); gh.POSES_ON.update(keep_on); gh.DRY[0] = keep_dry
    return im.convert("RGB")


def cut(pid, gem_path=None, thr=30, grow=70, keep_forearm=False, hull=False, body_only=False):
    """-> <pid>_cut.png (1080x1920 RGBA, the new hands only), <pid>_cut_check.png"""
    import numpy as np
    import cv2
    from scipy import ndimage
    W, H = 1080, 1920
    work = np.asarray(Image.open(os.path.join(OUT, "%s_work.png" % pid)).convert("RGB")).astype(np.float32)
    base = np.asarray(render(pid, hands=False).resize((W, H), Image.LANCZOS)).astype(np.float32)
    gp = gem_path or os.path.join(OUT, "%s_gemini.png" % pid)
    gem = np.asarray(Image.open(gp).convert("RGB").resize((W, H), Image.LANCZOS)).astype(np.float32)
    # align Gemini's picture to the work frame (ECC, affine), on grey levels
    g1 = cv2.cvtColor(work.astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32) / 255
    g2 = cv2.cvtColor(gem.astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32) / 255
    M = np.eye(2, 3, dtype=np.float32)
    try:
        _, M = cv2.findTransformECC(g1, g2, M, cv2.MOTION_AFFINE,
                                    (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), None, 5)
    except cv2.error:
        pass
    gem = cv2.warpAffine(gem, M, (W, H), flags=cv2.INTER_LINEAR + cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
    # tone: Gemini's colours to the work frame's, on what both share (ctm_big_hands.make's way)
    shared = np.abs(gem - work).max(axis=2) < 24
    for ch in range(3):
        gs, ws = gem[..., ch][shared], work[..., ch][shared]
        a_ = ws.std() / max(1e-3, gs.std()); b_ = ws.mean() - a_ * gs.mean()
        gem[..., ch] = np.clip(a_ * gem[..., ch] + b_, 0, 255)
    old = np.abs(work - base).max(axis=2) > 20                      # where the coded hands were
    old = ndimage.binary_opening(old, iterations=1)
    zone = ndimage.binary_dilation(old, iterations=grow)            # Gemini's hands may be longer: near the old ones
    d = np.abs(gem - base).max(axis=2)
    m = (d > thr) & zone
    if keep_forearm:                                                # only the hand: nothing above where each old hand began
        lab0, n0 = ndimage.label(ndimage.binary_dilation(old, iterations=6))
        top = np.full(W, H, int)
        for i in range(1, n0 + 1):
            ys, xs = np.nonzero(lab0 == i)
            if len(xs) < 200:
                continue
            x0, x1 = max(0, xs.min() - grow), min(W, xs.max() + grow)
            top[x0:x1] = np.minimum(top[x0:x1], ys.min() + 6)
        rows = np.arange(H)[:, None]
        m &= rows >= top[None, :]
    m = ndimage.binary_opening(m, iterations=2)
    lab, n = ndimage.label(m)
    sizes = ndimage.sum(m, lab, range(1, n + 1))
    m = np.isin(lab, [i + 1 for i, s_ in enumerate(sizes) if s_ > 800])
    m = ndimage.binary_fill_holes(ndimage.binary_closing(m, iterations=4))
    if hull:                                                        # 20 Dec (FS1): Gemini redrew the forearm too: take
        lab2, n2 = ndimage.label(ndimage.binary_dilation(m, iterations=25))   # each hand's whole piece (its convex hull),
        hm = np.zeros_like(m)                                       # the sleeve and the wall between included
        for i in range(1, n2 + 1):
            pts = np.argwhere((lab2 == i) & m)[:, ::-1].astype(np.int32)
            if len(pts) < 50:
                continue
            hl = np.zeros(m.shape, np.uint8)
            cv2.fillConvexPoly(hl, cv2.convexHull(pts), 1)
            hm |= hl.astype(bool)
        m = hm
    if body_only:                                                   # 20 Dec (F1, F2, F6): from Gemini only his skin, his
        gi = gem.astype(int)                                        # sleeve and the ink beside them; the held things
        skin = (gi[..., 0] > 190) & (gi[..., 1] > 140) & (gi[..., 1] < 225) & (gi[..., 2] > 100) & (gi[..., 2] < 200) \
            & (gi[..., 0] - gi[..., 2] > 35)                       # and the wall stay the film's own
        sleeve = (gi[..., 0] > 80) & (gi[..., 1] < 60) & (gi[..., 2] < 75) & (gi[..., 0] - gi[..., 1] > 50)
        body = ndimage.binary_opening(skin | sleeve, iterations=1)
        ink = gi.max(axis=2) < 110
        m = ndimage.binary_dilation(m, iterations=8) & (body | (ink & ndimage.binary_dilation(body, iterations=6)))   # the outline on the hull's edge too
        m = ndimage.binary_closing(m, iterations=1)
        sk = ndimage.binary_opening(skin, iterations=1) & m          # every hand closed by its outline (the cartoon's
        rim = ndimage.binary_dilation(sk, iterations=2) & ~sk & ~ink & ~sleeve   # rule): where Gemini's line fell on a
        gem[rim] = (42, 24, 22)                                    # held thing's edge, it is drawn here, 2 px
        m |= rim
    m = ndimage.binary_dilation(m, iterations=2)
    al = ndimage.gaussian_filter(m.astype(np.float32), 0.8)
    rgba = np.dstack([gem.astype(np.uint8), (np.clip(al, 0, 1) * 255).astype(np.uint8)])
    Image.fromarray(rgba, "RGBA").save(os.path.join(OUT, "%s_cut.png" % pid))
    # check: base + cut, beside the work frame
    comp = base * (1 - al[..., None]) + gem * al[..., None]
    sheet = np.concatenate([work, comp, np.where(m[..., None], gem, work * 0.35)], axis=1).astype(np.uint8)
    Image.fromarray(sheet).resize((1620, 960), Image.LANCZOS).save(os.path.join(OUT, "%s_cut_check.png" % pid))
    return M, int(m.sum())


RIG = {"don": ("don_ps", "don"), "father": ("dh_cast", "father"), "client": ("client_ps", "client")}


def anchor(pid):
    """the rig call that drew the person in the pose's first shot: x, feet, s (rig coordinates for the cut-out)"""
    import importlib
    import inspect
    who = POSES[pid][0]
    mod = importlib.import_module(RIG[who][0])
    f = getattr(mod, RIG[who][1])
    sig = inspect.signature(f)
    got = []

    def w(*a, **k):
        b = sig.bind_partial(*a, **k).arguments
        got.append({kk: (vv if isinstance(vv, (int, float, str, tuple, type(None))) else str(vv))
                    for kk, vv in b.items() if kk != "k"})
        return f(*a, **k)
    setattr(mod, RIG[who][1], w)
    try:
        render(pid, hands=True)
    finally:
        setattr(mod, RIG[who][1], f)
    a = got[-1]
    p = os.path.join(OUT, "poses.json")
    meta = json.load(open(p))
    meta[pid]["anchor"] = {k: a.get(k) for k in ("x", "feet", "s", "pose", "lean")}
    json.dump(meta, open(p, "w"), indent=1)
    return meta[pid]["anchor"]
