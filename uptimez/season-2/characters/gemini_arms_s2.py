"""Season 2 arms and hands: Gemini's own, never code (Tomas 23 Dec: "rankas visiems reikia sutvarkyti pagal musu gemini").
The library sheets were painted on our own rigs, so a cell's figure lies on the rig exactly: the rig is drawn WITHOUT arms, and the cell's sleeves and
hands are cut, redrawn sharp in the rig's own colours at any size, and laid back in place. One Gemini paint per pose, the same in every shot.
  don(k, x, feet, s, pose, face, cut_dir)     pose: a name of DON, "x/y" = screen-left arm of x with the right arm of y, "~x" = x mirrored (left <-> right)
  robot(k, x, feet, s, pose, look, screen)    pose: a name of ROBOT
  python3 gemini_arms_s2.py <out.png>         the check sheet: every pose, cell beside rig"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "..", "split"), os.path.join(HERE, "..", "..", "src")]
import cairo, cv2, numpy as np
import kit, acts_ob, don_s2 as DS, robot_mf as RM, waiter_kit as WK
PIC = os.path.join(os.environ.get("UPTIMEZ_CANON", "/home/claude/uptimez"), "the-blueprint/rough_work/pic_hands")
SHEET = {"don": "don_gemini/library_v1/don_library_D_basic.png", "robot": "robot_gemini/library_v1/robot_library_D_basic.png", "pam": "pam_gemini/library_v1/pam_library_D_basic.png"}
SHEET2 = {("don", "S"): "don_gemini/library_v2/don_library_S_signing.png", ("pam", "E"): "pam_gemini/library_v1/pam_library_E_office.png"}     # a pose from another sheet: (row, col, sheet)
DON = {"rest": (0, 0), "clasp": (0, 1), "pocket": (0, 2), "hip": (0, 3), "hips": (1, 0), "point": (1, 1), "down": (1, 2), "palm": (1, 3), "heart": (2, 0), "wave": (2, 1), "count": (2, 2), "thumb": (2, 3), "press": (3, 0), "stamp": (3, 0, "S"), "fist": (3, 0, "S"), "grip": (2, 2, "S")}
PAM = {"rest": (0, 0), "clasp": (0, 1), "palm": (1, 3), "press": (3, 0), "mug": (3, 1), "type": (0, 2, "E")}
ROBOT = {"rest": (0, 0), "wide": (0, 1), "hips": (0, 3), "shrug": (1, 0), "point": (1, 1), "down": (1, 2), "palm": (1, 3), "wave": (2, 1), "count": (2, 2), "sheet": (2, 0)}
START = {"don": (154.5, 511.0, 1.50), "robot": (157.5, 339.0, .96), "pam": (155.0, 422.0, 1.27)}
HEADY = {"don": 302, "robot": 228, "pam": 272}; TABLE = {"don": DON, "robot": ROBOT, "pam": PAM}
# a prop that belongs to the hand (its own colours kept): box in the cell (0..1) and what is its colour
PROP = {("pam", "mug"): ((.44, .50, .625, .675), lambda R, G, B: (np.minimum(np.minimum(R, G), B) > 205)), ("don", "stamp"): ((.36, .58, .60, .86), lambda R, G, B: (R - B > 40) & (R < 215) & (R > 122) & (G > R * .52))}      # the figure in a cell: x, feet, scale (then fitted)
SHX = {"don": (40, -236), "robot": (46, -147), "pam": (38, -208)}; UP = 8; _C = {}
TINT = {("pam", "mug"): (42 / 250, 168 / 250, 219 / 250)}      # BGR: her own mug is the mustard one (da_set.MUG), Gemini painted it white


def _noarm(k, sx, sy, a1, a2, col, skin, seed, ln=48, w=17):
    import math; d = lambda a: (math.sin(math.radians(a)), math.cos(math.radians(a))); return sx + (d(a1)[0] + d(a1 + a2)[0]) * ln, sy + (d(a1)[1] + d(a1 + a2)[1]) * ln


class armless:
    def __enter__(self): self.o = (acts_ob.arm, kit.arm); acts_ob.arm = kit.arm = _noarm
    def __exit__(self, *a): acts_ob.arm, kit.arm = self.o


def pam_rig(k, x, f, s, face="stare", look=(0, -1)):
    import pam_mf as pm; return pm.pam(k, x, f, s, "stand", face, look=look, badge=False)


def _rig(who, k, x, f, s):
    if who == "don": DS.don(k, x, f, s, "stand", None, None)
    elif who == "pam": pam_rig(k, x, f, s)
    else: RM.robot(k, x, f, s, (0.0, 0, 0, (-8, 0), (8, 0)), "eager", (0, 0), 1, badge=False)


def cell(who, rc):
    a = cv2.imread(os.path.join(PIC, SHEET2[who, rc[2]] if len(rc) > 2 else SHEET[who])); a = a if a.shape[0] == 1254 else cv2.resize(a, (1254, 1254), interpolation=cv2.INTER_CUBIC); n = a.shape[0] / 4; r, c = rc[:2]; return a[int(r * n) + 3:int((r + 1) * n) - 3, int(c * n) + 3:int((c + 1) * n) - 3]


def fit(who, im):
    """where the rig stands in this cell: (x, feet, s), by laying the armless rig on it"""
    h, w = im.shape[:2]; x0, f0, s0 = START[who]; sf = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); c = cairo.Context(sf); c.set_source_rgb(.80, .82, .88); c.paint(); k = kit.Ctx(c, 0)
    with armless(): _rig(who, k, x0, f0, s0)
    g = cv2.cvtColor(np.ndarray((h, w, 4), np.uint8, sf.get_data())[..., :3].copy(), cv2.COLOR_BGR2GRAY); t = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
    y1 = int(h * (.62 if who == "don" else .52)); box = (int(w * .28), int(w * .72)); best = (-1,)          # the head decides (the arms never reach it)
    m = np.zeros((h, w), np.uint8); hy = f0 - HEADY[who] * s0; cv2.circle(m, (int(x0), int(hy)), int(56 * s0), 255, -1); W = np.float32([[1, 0, 0], [0, 1, 0]])
    cc, W = cv2.findTransformECC(g, t, W, cv2.MOTION_AFFINE, (3, 200, 1e-6), m, 3); s = s0 * (W[0, 0] + W[1, 1]) / 2; p = W @ np.float32([x0, hy, 1]); return float(p[0]), float(p[1] + (f0 - hy) * s / s0), float(s), float(cc)


def arms(who, pose):
    """-> [left, right]: premultiplied BGRA of each arm at UP x the cell, and the figure's place in it"""
    if (who, pose) in _C: return _C[who, pose]
    im = cell(who, TABLE[who][pose]); x, f, s, cc = fit(who, im); h, w = im.shape[:2]
    u = cv2.GaussianBlur(cv2.resize(im, None, fx=UP, fy=UP, interpolation=cv2.INTER_CUBIC), (0, 0), UP * .33).astype(np.int16); B, G, R = u[..., 0], u[..., 1], u[..., 2]; L = (B + 2 * G + R) // 4
    if who == "don": cls = {"sleeve": (R > 196) & (G > 196) & (B > 188) & (abs(R - B) < 26) & (B - R < 9), "hand": (R > (222 if len(DON[pose]) == 2 else 200)) & (R - B > 34) & (G > 126) & (R - G < 82) & (R - G > 14)}
    elif who == "pam": cls = {"sleeve": (B - G > 46) & (R - G > 14) & (L > 48), "hand": (R > 222) & (R - B > 34) & (G > 150) & (R - G < 70) & (R - G > 12)}
    else: cls = {"hand": (L > 92) & (L < 204) & (abs(R - B) < 44) & (B >= R - 4)}; bright = cv2.dilate(cv2.morphologyEx((L > 198).astype(np.uint8), cv2.MORPH_OPEN, np.ones((33, 33), np.uint8)), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31))) > 0; cls["hand"] = cv2.morphologyEx((cls["hand"] & ~bright).astype(np.uint8), cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)) > 0      # not the soft rim between an outline and the light ground
    P = lambda px, py: (int((x + px * s) * UP), int((f + py * s) * UP)); out = []
    sh = {"don": (45, -238, 14), "robot": (46, -147, 9), "pam": (40, -206, 12)}[who]
    for sg in (-1, 1):
        fill = np.zeros((h * UP, w * UP), np.uint8); hand = fill.copy()
        base = np.any(list(cls.values()), 0).astype(np.uint8); core = cv2.erode(base, np.ones((5, 5), np.uint8)); n, lab, st, ce = cv2.connectedComponentsWithStats(core, connectivity=4); keep = set(); sx, sy = P(sg * sh[0], sh[1]); rr = int(sh[2] * s * UP)
        for q in np.unique(lab[max(0, sy - rr):sy + rr, max(0, sx - rr):sx + rr]):                          # the piece at the shoulder
            if q and (lab[max(0, sy - rr):sy + rr, max(0, sx - rr):sx + rr] == q).sum() > (rr * rr) * .5: keep.add(int(q))
        got = np.isin(lab, list(keep)); reach = int((11.0 if who != "robot" else 13.0) * UP * (s / 1.5 if who != "robot" else 1)) | 1
        for _ in range(6):                                                                                   # then what touches it across one ink line: the forearm, the hand, its fingers
            near = cv2.dilate(got.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (reach, reach))) > 0; new = set()
            for q in np.unique(lab[near]):
                if not q or q in keep or st[q, 4] < (60 if who != "robot" else 2600) or st[q, 4] > .10 * lab.size: continue
                piece = lab == q; col = "hand" if who == "robot" or cls["hand"][piece].mean() > .5 else "sleeve"
                if col == "hand" and (near & piece).sum() > 12 and ce[q][1] > sy - (60 if who == "robot" else 140) * s * UP and not _head(who, ce[q], x, f, s) and (who != "robot" or abs(ce[q][0] / UP - x) > 26 * s): new.add(int(q))
            if not new: break
            keep |= new; got = np.isin(lab, list(keep))
        got = cv2.dilate(got.astype(np.uint8), np.ones((5, 5), np.uint8)) & base; raw = got * 0
        if (who, pose) in PROP and sg == -1:
            (bx0, by0, bx1, by1), pr = PROP[who, pose]; hh, ww = got.shape; M = np.zeros_like(got); sl = np.s_[int(by0 * hh):int(by1 * hh), int(bx0 * ww):int(bx1 * ww)]; M[sl] = pr(R, G, B)[sl]; M = M & ~(got > 0); M = cv2.morphologyEx(M.astype(np.uint8), cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)); n2, l2, s2, _ = cv2.connectedComponentsWithStats(M)
            for q in range(1, n2):
                if s2[q, 4] > 420: raw |= (l2 == q).astype(np.uint8)
            got = got | raw
        line = int((6.6 if who != "robot" else 6.2) * s / 1.5 * UP * (1 if who != "robot" else 1.5)) | 1
        reg = cv2.morphologyEx(got, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (line * 2 + 1,) * 2)); cont, hier = cv2.findContours(reg, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
        for i, cn in enumerate(cont or []):                                                                  # finger creases inside are ink, a real gap stays open
            if hier[0][i][3] >= 0 and cv2.contourArea(cn) < 90 * UP: cv2.drawContours(reg, [cn], -1, 1, -1)
        reg = cv2.dilate(reg, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (line, line))); sm = lambda a, z: np.clip((cv2.GaussianBlur(a.astype(np.float32), (0, 0), z) - .5) * 2.2 + .5, 0, 1)
        A = sm(reg, 2.2); F = sm(got, 1.6); H = sm(cls["hand"] & (got > 0), 1.6) if who != "robot" else F * 0
        ink = np.array(kit.INK[::-1]) * 255; skin = np.array(DS.SKIN[::-1]) * 255; white = np.array([.96, .985, .98]) * 255; steel = np.array(WK.STEEL[::-1]) * 255; c0 = {"don": white, "pam": np.array([148, 70, 104]), "robot": steel}[who]; skin = np.array([170, 220, 255]) if who == "pam" else skin
        H = np.maximum(H, 0)[..., None]; F = F[..., None]; base_c = c0 * (1 - (H > .5)) + skin * (H > .5); base_c = np.where(raw[..., None] > 0, cv2.GaussianBlur(u.astype(np.float32), (0, 0), 3) * TINT.get((who, pose), (1, 1, 1)), base_c); rgb = ink * (1 - F) + base_c * F; out.append(np.ascontiguousarray(np.dstack([rgb * A[..., None], A * 255]).clip(0, 255).astype(np.uint8)))
    _C[who, pose] = (out, (x * UP, f * UP, s * UP), cc); return _C[who, pose]


def _head(who, c, x, f, s): return (c[0] / UP - x) ** 2 + (c[1] / UP - (f - HEADY[who] * s)) ** 2 < (46 * s) ** 2


def lay(k, who, pose, x, feet, s, turn=(0, 0)):
    """turn: radians each arm is turned about its shoulder"""
    l, _, r = pose.partition("/"); r = r or l
    for i, p in ((0, l), (1, r)):
        if p == "none": continue
        mir = p.startswith("~"); (two, (cx, cf, cs), _) = arms(who, p.lstrip("~")); a = two[1 - i if mir else i]; im = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_ARGB32, a.shape[1], a.shape[0]); z = s / cs; c = k.c
        c.save(); c.translate(x, feet); sx, sy = (-1 if i == 0 else 1) * SHX[who][0] * s, SHX[who][1] * s; c.translate(sx, sy); c.rotate(turn[i]); c.translate(-sx, -sy); c.scale(-z if mir else z, z); c.set_source_surface(im, -cx, -cf); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint(); c.restore()


def don(k, x, feet, s, pose, face, cut_dir, turn=(0, 0)):
    with armless(): o = DS.don(k, x, feet, s, "stand", face, cut_dir)
    lay(k, "don", pose, x, feet, s, turn); return o


def armless_only(k, who, x, feet, s, face=None, look=(0, 0), **kw):
    """the figure without arms: for a body behind a desk whose hands come over it (then lay())"""
    with armless(): return pam_rig(k, x, feet, s, face or "stare", look) if who == "pam" else RM.robot(k, x, feet, s, (0.0, 0, 0, (-8, 0), (8, 0)), "eager", look, 1, badge=False, **kw)


def pam(k, x, feet, s, pose="rest", face="stare", look=(0, -1)):
    with armless(): o = pam_rig(k, x, feet, s, face, look)
    lay(k, "pam", pose, x, feet, s); return o


def robot(k, x, feet, s, pose="rest", look=(0, 0), draw=None, **kw):
    """draw: the rig's own robot call, given the armless context (so a film keeps its head turn)"""
    with armless(): o = (draw or (lambda: RM.robot(k, x, feet, s, (0.0, 0, 0, (-8, 0), (8, 0)), "eager", look, 1, badge=False)))()
    lay(k, "robot", pose, x, feet, s); return o


if __name__ == "__main__":
    T = []
    for who, D in (("don", DON), ("pam", PAM), ("robot", ROBOT)):
        for p in D:
            im = cell(who, D[p]); h, w = im.shape[:2]; sf = cairo.ImageSurface(cairo.FORMAT_RGB24, w * 2, h * 2); c = cairo.Context(sf); c.set_source_rgb(.80, .82, .88); c.paint(); c.scale(2, 2); x, f, s, cc = fit(who, im); k = kit.Ctx(c, 0)
            (don(k, x, f, s, p, None, None) if who == "don" else pam(k, x, f, s, p) if who == "pam" else robot(k, x, f, s, p)); b = np.ndarray((h * 2, w * 2, 4), np.uint8, sf.get_data())[..., :3].copy(); t = cv2.resize(np.hstack([cv2.resize(im, (w * 2, h * 2), interpolation=cv2.INTER_CUBIC), b]), (600, 300), interpolation=cv2.INTER_AREA)
            cv2.putText(t, "%s %.2f" % (p, cc), (6, 22), 0, .6, (0, 0, 200), 2); T.append(t)
    while len(T) % 4: T.append(T[0] * 0 + 255)
    cv2.imwrite(sys.argv[1], np.vstack([np.hstack(T[i:i + 4]) for i in range(0, len(T), 4)]))
