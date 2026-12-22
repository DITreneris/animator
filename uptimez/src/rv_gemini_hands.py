"""Approved. (E16): the Gemini hands of the cast on board v4 (hands plan v1, 19 Dec; Tomas: "tinka" on step 4).

Rule (rules-hands rows `sofia_hands`, `client_hands`, `guard_clasp`; Coming to the Meeting ledger 44): a rest pose's
hands are ONE Gemini cut-out, laid in the rig's own coordinates, with the rig's own hands off (`ctm_big_hands.no_hands`),
so no coded hand shows under it. The cut-out holds only for the pose it was painted on.

  SOFIA_STAND   Sofía (`sofia_da`, E16's CEO suit) in pose "stand": both hands = `ctm_big_hands` "sofia" (S2, red
                manicure). In E16: 5.1, 6.3a. Opt-in, set by rv_board4.

The hand gate does not see a cut-out (it is pasted, not drawn by hands_ps): the shots list those hands as "-".
"""
SOFIA_STAND = [False]
_ORIG = {}


def install():
    import sofia_da as sd
    import ctm_big_hands as BH
    if "sofia" in _ORIG:
        return
    _ORIG["sofia"] = sd.sofia

    def sofia(k, x, feet, s=1.0, pose="hold", *a, **kw):
        if not SOFIA_STAND[0] or pose != "stand":
            return _ORIG["sofia"](k, x, feet, s, pose, *a, **kw)
        with BH.no_hands():
            o = _ORIG["sofia"](k, x, feet, s, pose, *a, **kw)
        BH._paste(k, "sofia", x, feet, s)
        return o
    sd.sofia = sofia


def uninstall():
    import sofia_da as sd
    if "sofia" in _ORIG:
        sd.sofia = _ORIG.pop("sofia")


# ---- rest poses from rv_gemini_work (19 Dec, hands plan steps 7/7b): one Gemini cut-out per rig pose ---------------
import json as _json
import math
import os as _os

_OUT = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "the-review", "gemini_hands")
POSES_ON = set()          # opt-in, per pose id (set by rv_board4): e.g. {"D-stand"}
DRY = [False]             # the film's rig without hands and WITHOUT the cut-out: the base a cut is taken against
PASTED = []               # (who, pose id) laid in the frame being drawn: the hand gate's job list drops their hands
_SURF = {}


def _surface(pid):
    if pid not in _SURF:
        import cairo
        import numpy as np
        from PIL import Image
        im = Image.open(_os.path.join(_OUT, CUT_FILE.get(pid, "%s_cut.png" % pid))).convert("RGBA")
        a = np.asarray(im).astype(np.float32)
        pre = a.copy(); pre[..., :3] *= a[..., 3:4] / 255.0
        bgra = np.dstack([pre[..., 2], pre[..., 1], pre[..., 0], a[..., 3]]).astype(np.uint8)
        W, H = im.size
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        np.ndarray((H, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :W] = bgra
        s.mark_dirty()
        _SURF[pid] = s
    return _SURF[pid]


_CEN = {}


def _ink_centres(pid):
    """the middle of each of the cut-out's two biggest painted pieces (its hands), in the cut-out's own pixels"""
    if pid not in _CEN:
        import numpy as np
        from PIL import Image
        from scipy import ndimage
        a = np.asarray(Image.open(_os.path.join(_OUT, "%s_cut.png" % pid)).split()[-1]) > 40
        lab, n = ndimage.label(a)
        if not n:
            _CEN[pid] = []
        else:
            size = ndimage.sum(a, lab, range(1, n + 1))
            big = [i + 1 for i in np.argsort(size)[::-1][:2]]
            _CEN[pid] = [(c[1], c[0]) for c in ndimage.center_of_mass(a, lab, big)]
    return _CEN[pid]


def _meta():
    return _json.load(open(_os.path.join(_OUT, "poses.json")))


CUT_FILE = {}                        # pid -> another cut-out file (opt-in; 21 Dec, E16 D-point2: the finger aimed)
NUDGE = {}                           # pid -> (dx, dy) in the rig's units, for motion only (empty: as on the board)
WRIST_TURN = {}                      # pid -> (deg, wrist px, hand box px, slide px), the cut-out's own pixels; motion only
                                     # (21 Dec, E16 6.5/6.6: the point turned along the forearm, aimed at the screen)


def paste_pose(k, pid, x, feet, s, lean=0.0, sx=1.0):
    """the pose's cut-out in this rig's coordinates: the work frame's pixels -> its world -> rig-relative -> here"""
    import cairo
    m = _meta()[pid]
    a = m["anchor"]
    cx, cy, z = m["cam"]
    c = k.c
    c.save()
    nx, ny = NUDGE.get(pid, (0.0, 0.0))                # 20 Dec (motion P): a small slide of the whole cut-out
    c.translate(x + nx, feet + ny); c.scale(sx, 1.0); c.rotate((lean or 0.0) - (a.get("lean") or 0.0)); c.scale(s / a["s"], s / a["s"]); c.translate(-a["x"], -a["feet"])
    if "mat" in m:                     # the rig was drawn inside a turned frame (Don asleep): undo the work frame's own matrix
        w = cairo.Matrix(*m["mat"]); w.invert()
        c.transform(w); c.scale(0.5, 0.5)
    else:
        c.translate(cx, cy); c.scale(1.0 / z, 1.0 / z); c.translate(-270, -480); c.scale(0.5, 0.5)
    sf = _surface(pid)
    seen = [c.user_to_device(hx, hy) for hx, hy in _ink_centres(pid)]   # the cut-out's hands, on the frame?
    wt = WRIST_TURN.get(pid)
    if wt is None:
        c.set_source_surface(sf, 0, 0); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint()
    else:                              # 21 Dec (motion, opt-in): one hand of the paint turned at its wrist, the rest as painted
        deg, (wx, wy), (bx0, by0, bx1, by1), (mx, my) = wt
        c.save()                       # the rest: everything outside the turned hand's box
        c.rectangle(-10000, -10000, 30000, 30000); c.rectangle(bx1, by0, bx0 - bx1, by1 - by0)
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.clip()
        c.set_source_surface(sf, 0, 0); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint()
        c.restore()
        c.save()                       # the hand: slid (mx, my cut-out px), turned about its wrist, clipped to its box
        c.translate(mx, my); c.translate(wx, wy); c.rotate(math.radians(deg)); c.translate(-wx, -wy)
        c.rectangle(bx0, by0, bx1 - bx0, by1 - by0); c.clip()
        c.set_source_surface(sf, 0, 0); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint()
        c.restore()
    c.restore()
    return any(-20 <= dx <= 560 and -20 <= dy <= 980 for dx, dy in seen)


DON_POSES = {                                  # pose id -> (rig pose, hands) as the board calls don_ps.don
    "D-sleep": ((-18, -6, 10, 2), ("quiet", "quiet")),
    "D-fists": ((-62, 105, 62, -105), ("fist", "fist")),
    "D-palms": ((-18, 40, 18, -40), ("palm", "palm")),        # 4.2b b (20 Dec)
    "D-52": ((-24, -22, 8, 0), ("palm", "quiet")),             # 5.2
    "D-point": ((-8, 0, 122, 60), ("relax", "point")),         # 6.5, 6.6
    "D-point3": ((-8, 0, 84, 75), ("relax", "point")),         # v11 (21 Dec): 6.5, 6.6, the raised point by the row
}


def _don_pid(pose, knee, hands, s):
    if s < 0.4 or knee:                        # not the robot screen's little Don
        return None
    if pose == "stand" and hands is None:
        return "D-stand"
    for pid, (p, h) in DON_POSES.items():
        if not isinstance(pose, str) and tuple(pose) == p and isinstance(hands, (tuple, list)) and tuple(hands) == h:
            return pid
    return None


def install_poses():
    """Don's standing rest ("D-stand") for now; more poses as their paints come in."""
    import don_ps as dp
    import ctm_big_hands as BH
    if "don" in _ORIG:
        return
    _ORIG["don"] = dp.don

    def don(k, x, feet, s=0.60, pose="stand", face="neutral", look=(0, 0), knee=0.0, lean=0.0, chin=0, hands=None):
        pid = _don_pid(pose, knee, hands, s)
        if pid in POSES_ON:
            with BH.no_hands():
                o = _ORIG["don"](k, x, feet, s, pose, face, look, knee, lean, chin, hands)
            if not DRY[0] and paste_pose(k, pid, x, feet, s, lean):
                PASTED.append(("don", pid))
            LAST_DON[0] = (tuple(k.c.get_matrix()), pid, x, feet, s, lean)   # 20 Dec: for a re-lay over the report (K1)
            return o
        return _ORIG["don"](k, x, feet, s, pose, face, look, knee, lean, chin, hands)
    dp.don = don


def jobs_without_pasted(hands):
    """the shot's declared hands with every pasted person's two hands as "-" (CTM: the job lists drop pasted hands)"""
    who = {w for w, _ in PASTED}
    out = []
    for part in hands.split(";"):
        name = part.split(":")[0].strip()
        out.append(" %s: -, -" % name if name in who else part)
    return ";".join(out).strip()


# ---- Father at rest (F5, 19 Dec, Tomas "Taip, imk"): The Big Bang's W2 paint, the same rig and scale ----------------
_ANCHOR_HANDS = {}


def _rig_hands(pose, x, feet, s):
    """where dh_cast.father puts the two hand points for this pose (drawn on a scratch surface)"""
    import cairo
    import kit
    import dh_cast as dc
    import ctm_big_hands as BH
    sc = cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4)
    with BH.no_hands():
        o = dc.father(kit.Ctx(cairo.Context(sc), 0), x, feet, s, pose, "hard", (0, 0))
    return o["hands"]


def paste_split(k, pid, x, feet, s, hands_now, turn=(0.0, 0.0), use=(True, True)):
    """each hand of the pose's cut-out moved onto this drawing's own wrist point (rig units), then laid as paste_pose"""
    import cairo
    m = _meta()[pid]
    a = m["anchor"]; cx, cy, z = m["cam"]; sc_ = m.get("scale", 2)
    if pid not in _ANCHOR_HANDS:
        _ANCHOR_HANDS[pid] = _rig_hands(a["pose"], a["x"], a["feet"], a["s"])
    c = k.c
    inside = False
    for i, name in enumerate(m["split"]):
        if not use[i]:
            continue
        ax_, ay_ = _ANCHOR_HANDS[pid][i]
        hx, hy = hands_now[i]
        dx = (hx - x) / s - (ax_ - a["x"]) / a["s"]                 # the wrist's shift, in rig units
        dy = (hy - feet) / s - (ay_ - a["feet"]) / a["s"]
        key = pid + ":" + name
        if key not in _SURF:
            import numpy as np
            from PIL import Image
            im = Image.open(_os.path.join(_OUT, name)).convert("RGBA")
            arr = np.asarray(im).astype(np.float32)
            pre = arr.copy(); pre[..., :3] *= arr[..., 3:4] / 255.0
            bgra = np.dstack([pre[..., 2], pre[..., 1], pre[..., 0], arr[..., 3]]).astype(np.uint8)
            W, H = im.size
            srf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
            np.ndarray((H, srf.get_stride() // 4, 4), np.uint8, srf.get_data())[:, :W] = bgra
            srf.mark_dirty(); _SURF[key] = srf
        srf = _SURF[key]
        c.save()
        if turn[i]:                                                  # the forearm turned from the paint's: turn the hand at its wrist
            c.translate(hx, hy); c.rotate(math.radians(turn[i])); c.translate(-hx, -hy)
        c.translate(x, feet); c.scale(s / a["s"], s / a["s"]); c.translate(dx * a["s"], dy * a["s"])
        c.translate(-a["x"], -a["feet"])
        c.translate(cx, cy); c.scale(1.0 / z, 1.0 / z); c.translate(-270, -480); c.scale(1.0 / sc_, 1.0 / sc_)
        px, py = c.user_to_device(srf.get_width() * 0.1, srf.get_height() * 0.65)
        c.set_source_surface(srf, 0, 0); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint()
        c.restore()
        inside = inside or (-20 <= px <= 560 and -20 <= py <= 980)
    return inside


F5_POSE = (-6, 0, 6, 0)
FATHER_POSES = {                       # pose id -> (rig pose, the paint whose hands it uses)
    "F5": (F5_POSE, "F5"),
    "F4": ((-20, 6, 20, -6), "F5"),    # 20 Dec: 4.2b, the same rest with the arms a little out: W2's hands turned at the wrist
}
FATHER_USE = {                         # which of the paint's hands are laid: 4.2b's left one is behind Don's hand
    "F4": (True, False),
}
_PAINT_POSE = {"F5": F5_POSE}         # F5 as approved 20 Dec (no turn); a turn is measured from it


def _turn(src, pose):
    """degrees to turn each hand: the forearm's direction now vs in the paint (kit.arm: a1 + a2, from straight down)"""
    p0 = _PAINT_POSE[src]
    return (-((pose[0] + pose[1]) - (p0[0] + p0[1])), -((pose[2] + pose[3]) - (p0[2] + p0[3])))


def install_father():
    import rv_hands as rh
    import ctm_big_hands as BH
    if "father" in _ORIG:
        return
    _ORIG["father"] = rh.father

    def father(k, x, feet, s, hands=("quiet", "quiet"), **kw):
        pose = kw.get("pose")
        pid = None
        if tuple(hands) == ("quiet", "quiet") and pose is not None and not isinstance(pose, str):
            pid = next((q for q, (p, _) in FATHER_POSES.items() if tuple(pose) == p and q in POSES_ON), None)
        if pid:
            with BH.no_hands():
                o = _ORIG["father"](k, x, feet, s, hands=hands, **kw)
            src = FATHER_POSES[pid][1]
            turn = _turn(src, pose)
            if not DRY[0] and paste_split(k, src, x, feet, s, o["hands"], turn, FATHER_USE.get(pid, (True, True))):
                PASTED.append(("father", pid))
            return o
        return _ORIG["father"](k, x, feet, s, hands=hands, **kw)
    rh.father = father


# ---- Father seated on the folding chair (FS1, FS2; 20 Dec): rv_poses.father_folding lays the cut-out last ------------
FATHER_SEATED = {                      # pose id -> (arms, hands) as father_folding is called
    "FS1": ((-75, -55, 30, -26), ("palm", "quiet")),
    "FS2": ((-30, 26, 30, -26), ("quiet", "quiet")),
}


def seated_pid(arms, hands, hold):
    if hold:
        return None
    for pid, (a, h) in FATHER_SEATED.items():
        if pid in POSES_ON and tuple(arms) == a and tuple(hands) == h:
            return pid
    return None


class record_father(object):
    """records dh_cast.father's matrix and arguments (the last call) while the rig is drawn without its hands"""
    def __enter__(self):
        import dh_cast as dc
        import ctm_big_hands as BH
        self.dc = dc; self.f = dc.father; self.got = []
        def w(k, x, feet, s=1.0, *a, **kw):
            self.got.append((k.c.get_matrix(), x, feet, s)); return self.f(k, x, feet, s, *a, **kw)
        dc.father = w
        self.nh = BH.no_hands(); self.nh.__enter__()
        return self

    def __exit__(self, *a):
        self.nh.__exit__(*a)
        self.dc.father = self.f


def paste_at(k, pid, rec):
    """the cut-out laid with the matrix the rig was drawn under (after the legs and the clip are done)"""
    if DRY[0] or not rec.got:
        return False
    m, x, feet, s = rec.got[-1]
    c = k.c
    c.save(); c.set_matrix(m)
    ok = paste_pose(k, pid, x, feet, s)
    c.restore()
    if ok:
        PASTED.append(("father", pid))
    return ok


class props_only(object):
    """the held things drawn where the canon's holds put them, without the canon's hands (a Gemini cut-out goes on top):
    canon_hands.clutch / sheet_hold, rv_hands.clutch_draw and hands_ps.draw are no-ops, the gate paused."""
    def __enter__(self):
        import canon_hands as ch
        import rv_hands as rh
        import hands_ps as hp
        self.mods = [(ch, "clutch"), (ch, "sheet_hold"), (rh, "clutch_draw"), (hp, "draw")]
        self.keep = [getattr(m, n) for m, n in self.mods]
        for m, n in self.mods:
            setattr(m, n, lambda *a, **kw: None)
        self.sp = rh.second_pass(); self.sp.__enter__()
        return self

    def __exit__(self, *a):
        self.sp.__exit__(*a)
        for (m, n), f in zip(self.mods, self.keep):
            setattr(m, n, f)


def lay(k, pid, x, feet, s, who="father"):
    """paste_pose + the gate's record of it (the shot's own draw calls it last)"""
    if DRY[0]:
        return False
    ok = paste_pose(k, pid, x, feet, s)
    if ok:
        PASTED.append((who, pid))
    return ok


# ---- the Client at rest (C1, 20 Dec): client_ps.client in its default open pose, both hands from the Gemini paint ----
def install_client():
    import client_ps as cp
    import ctm_big_hands as BH
    if "client" in _ORIG:
        return
    _ORIG["client"] = cp.client

    def client(k, x, feet, s=1.0, pose="open", face="bored", look=(0, 0), seed=900, turn=0.0, hands=None):
        if "C1" in POSES_ON and pose == "open" and hands is None and abs(turn) <= 0.3 and s >= 0.4:
            with BH.no_hands():
                o = _ORIG["client"](k, x, feet, s, pose, face, look, seed, turn, hands)
            if not DRY[0] and paste_pose(k, "C1", x, feet, s, sx=1 - 0.18 * abs(turn)):   # a turn squeezes his body (3.6)
                PASTED.append(("client", "C1"))
            return o
        return _ORIG["client"](k, x, feet, s, pose, face, look, seed, turn, hands)
    cp.client = client


LAST_DON = [None]
OVER_REPORT = {"D-sleep"}           # 20 Dec (Tomas B): his left hand and the mug lie ON the report: laid again after it


def relay_over_report(k):
    """K1: the D-sleep cut-out laid again after the report (the mug and his left hand are on top of it)"""
    import cairo
    if DRY[0] or LAST_DON[0] is None or LAST_DON[0][1] not in OVER_REPORT or LAST_DON[0][1] not in POSES_ON:
        return
    m, pid, x, feet, s, lean = LAST_DON[0]
    c = k.c
    c.save(); c.set_matrix(cairo.Matrix(*m))
    paste_pose(k, pid, x, feet, s, lean)
    c.restore()


BACK_POSES = {"D-back": (-8, 0, 8, 0), "D-back2": (-30, 25, 35, -30), "D-12": (-8, 0, 100, -45)}   # D-12: 1.2, the cup up (20 Dec)   # rv_poses.don_on_back's arms (20 Dec)


def back_pid(arm):
    for pid, a in BACK_POSES.items():
        if pid in POSES_ON and tuple(arm) == a:
            return pid
    return None


# ---- inserts (20 Dec, step 8): the hand painted on the insert itself, laid in the shot's own units -------------------
MARKS = {}


def lay_here(k, pid, who):
    """in a shot's draw, where its coded hand was: the work render records the matrix here (MARKS), the film lays
    the cut-out with it (poses.json "mat", anchor 0, 0, 1). Returns True when the coded hand must not be drawn."""
    if pid not in POSES_ON:
        MARKS[pid] = tuple(k.c.get_matrix())
        return False
    if not DRY[0] and paste_pose(k, pid, 0.0, 0.0, 1.0):
        PASTED.append((who, pid))
    return True


# ---- Don's mug on the floor beside his hand (20 Dec, Tomas "C"): the D-sleep paint's own mug (mug_floor.png, cut from
# it, the fingers left out), laid before the rig so his D-back hand's fingers come over its handle ----------------------
MUG_BESIDE = {"D-back": (-9.0, -40.0, 22.0)}     # pose -> (dx, dy, width) in world units from (x, floor): its left
                                                 # end under his fingertips, on its side past his hand


def mug_floor(k, pid, x, floor):
    import cairo
    if pid not in MUG_BESIDE or DRY[0]:
        return
    dx, dy, w = MUG_BESIDE[pid]
    sf = _MUGSF.get(0)
    if sf is None:
        sf = _MUGSF[0] = cairo.ImageSurface.create_from_png(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),
                                                            "..", "the-review", "gemini_hands", "mug_floor.png"))
    sc = w / sf.get_width()
    c = k.c
    c.save(); c.translate(x + dx, floor + dy); c.scale(sc, sc); c.translate(-0.12 * sf.get_width(), -0.45 * sf.get_height())
    c.set_source_surface(sf, 0, 0); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint()
    c.restore()


_MUGSF = {}
