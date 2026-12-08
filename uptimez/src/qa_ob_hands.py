"""The Onboarding: the hand gate (7 Dec, after Tomas: "how does the gate let hands through? why does Pam have four?").

qa_ob checked bubbles, tails, faces and badges, never hands, so shot 1.5 drew Pam four hands from v16 to v19 and every
build passed. The canon (DITreneris/uptimez docs/rules-hands-and-phones.md, "Read this" and section 0 step 5) says:
one hand per wrist, and the check reads the picture. This is that check for this film's rigs, after animator's
rv_layouts.picture_pass:

- every arm the rigs draw (kit.arm, acts_ob.arm, cand_bc.limb for the Client, sofia_v4._arm) is recorded with its
  hand, its elbow and its forearm's colour, in screen pixels;
- every other hand drawn (a skin-coloured ellipse of a hand's size, or a hands_ob / canon_hands hand) is LOOSE: it
  must sit on an arm's hand, or it is a hand with no arm (rule: one hand per wrist);
- on the finished picture, a hand that shows must show its forearm beside it, or it is a hand stuck on whatever
  covers the arm (rule: what reads is the forearm going into the hand).

The self-test plants the pinned v19 shot 1.5 (two skin balls on the frame's sides, over hands the frame hides):
it must fail. Run: python3 qa_ob_hands.py (every drawing, all shots).
"""
import math
import sys

import numpy as np

import kit
import acts_ob as ac
import client_ob as co
import hands_ob as hd
import sofia_v4 as sf

# Skin discs that are not hands, by where they are drawn, each with its reason (a portrait's head is not a hand).
NOT_HANDS = {"ob_sofia_sheet.py:96": "the head in the CV's photo (6.7, 6.8)"}

GATE = {"arms": [], "loose": [], "depth": 0, "cuts": {}}
ARM_NAMES = ("arm", "_arm", "limb", "_bare")


def _dev(k, x, y):
    return k.c.user_to_device(x, y)


def _dev_r(k, r):
    m = k.c.get_matrix()
    return abs(r) * math.sqrt(abs(m.xx * m.yy - m.xy * m.yx))


def _d(a):
    return math.sin(math.radians(a)), math.cos(math.radians(a))


def _wrap_arm(f, kind):
    def w(k, sx, sy, a1, a2, *a, **kw):
        GATE["depth"] += 1
        try:
            out = f(k, sx, sy, a1, a2, *a, **kw)
        finally:
            GATE["depth"] -= 1
        if kind == "kit":                                       # (col, skin, seed, ln=48, w=17)
            col = a[0] if a else kw.get("col")
            ln = kw.get("ln", a[3] if len(a) > 3 else 48); wd = kw.get("w", a[4] if len(a) > 4 else 17)
            ln1, r = ln, wd * 0.6
        elif kind == "limb":                                    # (ln1, ln2, w1, w2, col1, col2, skin, hand_r, seed)
            ln1, col, r = a[0], a[5], a[7]
        else:                                                   # sofia_v4._arm (seed, ln=48, w=17): bare forearm
            ln = kw.get("ln", a[1] if len(a) > 1 else 48); wd = kw.get("w", a[2] if len(a) > 2 else 17)
            ln1, col, r = ln, sf.SKIN, wd * 0.55
        ex, ey = sx + _d(a1)[0] * ln1, sy + _d(a1)[1] * ln1
        hx, hy = out if out else (None, None)
        if hx is not None:
            GATE["arms"].append(dict(hand=_dev(k, hx, hy), elbow=_dev(k, ex, ey), col=tuple(col), r=_dev_r(k, r)))
        return out
    return w


def _wrap_hand(f, name):
    def w(k, x, y, *a, **kw):
        fr = sys._getframe(1)
        GATE["depth"] += 1
        try:
            return f(k, x, y, *a, **kw)
        finally:
            GATE["depth"] -= 1
            if GATE["depth"] == 0:
                at, r = _dev(k, x, y), _dev_r(k, 9)
                stub = any(x0 - 2.5 * r <= at[0] <= x1 + 2.5 * r and y0 - 2.5 * r <= at[1] <= y1 + 2.5 * r
                           for (x0, y0, x1, y1) in GATE["cuts"].get(id(fr), []))   # its wrist, drawn just before it
                if not stub:
                    GATE["loose"].append(dict(at=at, r=r, fill=None, by=name, wide=True))
    return w


def _skins():
    out = {tuple(p["skin"]) for p in kit.PEOPLE.values() if "skin" in p}
    return out | {tuple(co.SKIN), tuple(sf.SKIN), tuple(kit.PEOPLE["PAM"]["skin"])}


def _wrap_ellipse(f, skins):
    def w(k, cx, cy, rx, ry, fill, seed, **kw):
        f(k, cx, cy, rx, ry, fill, seed, **kw)
        if GATE["depth"] or fill is None or tuple(fill) not in skins:
            return
        if not (5 <= rx <= 30 and 5 <= ry <= 30 and 0.75 < rx / ry < 1.33):
            return
        fr = sys._getframe(1)
        at, r = _dev(k, cx, cy), _dev_r(k, max(rx, ry))
        for (x0, y0, x1, y1) in GATE["cuts"].get(id(fr), []):    # an insert: its forearm is the cut drawn just before
            if x0 - r <= at[0] <= x1 + r and y0 - r <= at[1] <= y1 + r:
                return
        where = "%s:%d" % (fr.f_code.co_filename.split("/")[-1], fr.f_lineno)
        if where in NOT_HANDS:
            return
        GATE["loose"].append(dict(at=at, r=r, fill=tuple(fill), by="%s:%d" % (fr.f_code.co_filename.split("/")[-1], fr.f_lineno)))
    return w


def _wrap_cut(f):
    def w(k, pts, *a, **kw):
        f(k, pts, *a, **kw)
        if GATE["depth"]:
            return
        fr = sys._getframe(1)
        d = [_dev(k, x, y) for x, y in pts]
        xs, ys = [p[0] for p in d], [p[1] for p in d]
        box = (min(xs), min(ys), max(xs), max(ys))
        if max(box[2] - box[0], box[3] - box[1]) > 1.4 * min(box[2] - box[0] + 1, box[3] - box[1] + 1):   # longish: a sleeve or forearm
            GATE["cuts"].setdefault(id(fr), []).append(box)
    return w


class hooked:
    """with hooked(): draw ...  records arms and loose hands into GATE."""
    def __enter__(self):
        self.saved = []
        GATE.update(arms=[], loose=[], depth=0, cuts={})

        def put(mod, name, new):
            self.saved.append((mod, name, getattr(mod, name)))
            setattr(mod, name, new)
        put(kit, "arm", _wrap_arm(kit.arm, "kit"))
        put(ac, "arm", _wrap_arm(ac.arm, "kit"))
        put(co, "limb", _wrap_arm(co.limb, "limb"))
        put(sf, "_arm", _wrap_arm(sf._arm, "sofia"))
        for n in ("point", "pinch", "palm", "edge", "hold_pearl"):
            put(hd, n, _wrap_hand(getattr(hd, n), "hands_ob." + n))
        try:
            import canon_hands as ch
            put(ch, "clutch", _wrap_hand(ch.clutch, "canon_hands.clutch"))
        except ImportError:
            pass
        skins = _skins()
        orig, ocut = kit.ellipse, kit.cut
        for mod in list(sys.modules.values()):
            if getattr(mod, "ellipse", None) is orig:
                put(mod, "ellipse", _wrap_ellipse(orig, skins))
        wcut = _wrap_cut(ocut)
        for mod in list(sys.modules.values()):
            if getattr(mod, "cut", None) is ocut:
                put(mod, "cut", wcut)
        return self

    def __exit__(self, *a):
        for mod, name, old in reversed(self.saved):
            setattr(mod, name, old)


def _px(img, x, y):
    x, y = int(round(x)), int(round(y))
    if 0 <= x < img.shape[1] and 0 <= y < img.shape[0]:
        return img[y, x]
    return None


def _shows(img, x, y, fill):
    """Is a hand at (x, y) visible in the finished picture: its centre still a skin colour (its own, if known)."""
    p = _px(img, x, y)
    if p is None:
        return False
    cols = [np.array(fill)] if fill else [np.array(s_) for s_ in _skins()]
    return any(np.abs(p - c_).max() < 0.08 for c_ in cols)


def faults(img, faces=()):
    """-> text lines for the drawing just recorded (GATE) and its finished picture img (H x W x 3, 0..1).
    faces: (who, (x, y), r) in pixels; a skin disc inside a face (a lid, an ear) is not a hand."""
    out = []
    Hh, Ww = img.shape[:2]
    inside = lambda x, y, m=0: -m <= x < Ww + m and -m <= y < Hh + m
    arms = [a for a in GATE["arms"] if inside(*a["hand"])]
    for h in GATE["loose"]:                                     # one hand per wrist
        lx, ly = h["at"]
        if not inside(lx, ly) or any(math.hypot(lx - fx, ly - fy) < 1.5 * fr for _, (fx, fy), fr in faces):
            continue
        if not _shows(img, lx, ly, h.get("fill")):
            continue                                            # under something drawn later: not a hand on screen
        if min(lx, ly, Ww - lx, Hh - ly) < 1.2 * h["r"]:
            continue                                            # at the frame's edge: its wrist runs out of the frame
        k_ = 2.6 if h.get("wide") else 1.6                      # a hands_ob / canon hand is drawn round the arm's end
        near = [a for a in arms if math.hypot(a["hand"][0] - lx, a["hand"][1] - ly) <= max(k_ * a["r"], 1.2 * h["r"])]
        if not near:
            out.append("HAND with no arm at (%d, %d), drawn by %s" % (lx, ly, h["by"]))
    for a in arms:                                              # a hand that shows shows its forearm
        hx, hy = a["hand"]; ex, ey = a["elbow"]
        L = math.hypot(hx - ex, hy - ey)
        if L < 1 or a["r"] < 3:
            continue
        ux, uy = (ex - hx) / L, (ey - hy) / L
        own = [b for b in GATE["loose"] if math.hypot(b["at"][0] - hx, b["at"][1] - hy) <= max(1.6 * a["r"], 1.2 * b["r"])]
        if not own:
            continue                                            # its own ball, drawn with the arm: the arm is there
        if not _shows(img, hx, hy, None):
            continue
        cols = [np.array(a["col"]), np.array(co.SHIRT)] + [np.array(s_) for s_ in _skins()]   # sleeve, cuff, bare arm
        seen = False
        for f in (1.6, 2.2, 2.8, 3.4):
            qx, qy = hx + ux * f * a["r"], hy + uy * f * a["r"]
            if not inside(qx, qy):
                seen = True                                     # the arm leaves the frame: an edge stub
                break
            p = _px(img, qx, qy)
            if p is not None and any(np.abs(p - c_).max() < 0.10 for c_ in cols):
                seen = True
                break
        if not seen:
            out.append("HAND at (%d, %d) over its own arm's hand, but its forearm does not show (stuck on what covers it)"
                       % (hx, hy))
    return out


def run(A, times, label=""):
    """A: the film module. -> list of (t, shot, fault)."""
    import cairo
    W, H = 540, 960
    res = []
    for t in times:
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        A.OPT.update(plain=True)
        try:
            with hooked():
                A.draw(cairo.Context(surf), t, W)
        finally:
            A.OPT.update(plain=False)
        surf.flush()
        img = np.frombuffer(surf.get_data(), np.uint8).reshape(H, W, 4)[:, :, :3][:, :, ::-1].astype(float) / 255.0
        for f in faults(img, list(A.QA["faces"])):
            res.append((t, A.shot_at(t)["shot"], f))
    return res


def every(A, step=1 / 12.0):
    t, out = 0.0, []
    while t < A.T["total"] - 1e-6:
        out.append(t)
        t += step
    return out


def self_test():
    """The pinned v19 must fail in 1.5 (Pam's two balls on the frame, over hands the frame hides)."""
    import importlib
    B = importlib.import_module("ob_anim_v19")
    n0 = B.SHOT["1.5"]["n0"]
    bad = run(B, [(n0 + d) / 12.0 + 1e-4 for d in range(3, 12)])
    return bool(bad), bad


if __name__ == "__main__":
    sys.path.insert(0, ".")
    if "--plant" in sys.argv:
        ok, bad = self_test()
        for t, sh, f in bad:
            print("%6.2f s  %-5s %s" % (t, sh, f))
        print("plant (v19 1.5):", "FAILS, as it must" if ok else "PASSES: the hand gate is blind")
        sys.exit(0 if ok else 1)
    import ob_anim as A
    res = run(A, every(A))
    for t, sh, f in res:
        print("%6.2f s  %-5s %s" % (t, sh, f))
    print("hands: %d drawings, %d faults" % (len(every(A)), len(res)))
    sys.exit(1 if res else 0)
