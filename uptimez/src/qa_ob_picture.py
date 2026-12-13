"""THE ONBOARDING: the picture pass for hands (canon rules-hands-and-phones.md section 0 step 5; after episode 16's
rv_layouts.picture_pass). It reads the finished picture, not the names of the functions called.

Each drawing is drawn with the cast's skin painted in a flag colour and every canon hand function (hands_ps.draw,
hands_v4.phone_grip, hands_v6.clutch and wrap_palm, hands_v9_pinch, of_scenes.insert_cuff) drawing nothing. What is
left in the flag colour is faces, necks, bare forearms, and any hand some other code drew. A compact (not a forearm),
hand-sized flag shape away from every face (the film's QA face circles, grown) is a hand no canon row drew: a fault.

  python3 qa_ob_picture.py            every drawing of the live film; exit 1 on any fault
  python3 qa_ob_picture.py --plant    the pinned v19 (kit's ball hands): must fail, or the pass is blind
"""
import importlib
import os
import sys

import numpy as np

FLAG = (1.0, 0.0, 1.0)            # the cast's skin
CANON = (0.0, 1.0, 1.0)           # what the canon's hand functions draw
NOT_HANDS = {                     # skin that is not a hand and has no face circle in the film's QA: (shot, why)
    "5.5": "the back of the Client's neck, over his shoulder",
    "6.7": "the CV's photo", "6.8": "the CV's photo",
    "10.4": "the Client's face through the glass, and his portrait", "10.5": "the Client's face through the glass, and his portrait",
}


def _flagging(on):
    """on[0]: the canon's hand functions draw nothing, and the cast's skin is the flag colour."""
    import hands_ps as hp, hands_v4 as hv, hands_v6 as h6, hands_v9_pinch as h9, of_scenes as osc
    import kit, client_ob, sofia_v4, sofia_ob
    import hands_v10_insert as h10, ob_hands as oh_      # 8 Dec: the canon's insert rows (tap v10, phone v5) and the
    #   episode's one wrist (ob_hands.wrist: a forearm and what is worn on it, the skin argument is the person's own)
    for mod, name, idx in ((hp, "draw", 5), (hv, "phone_grip", 6), (h6, "clutch", 4), (h6, "wrap_palm", 5), (h9, "draw", 4),
                           (osc, "insert_cuff", 4), (hv, "tap_insert", 5), (h10, "tap_draw", 4), (h10, "tap_insert_v10", 5),
                           (h10, "phone_v5", 5), (h10, "hold_v5", 4)):
        o = getattr(mod, name)

        def f(*a, _o=o, _i=idx, **kw):
            if on[0]:
                if "skin" in kw:
                    kw["skin"] = CANON
                elif len(a) > _i:
                    a = a[:_i] + (CANON,) + a[_i + 1:]
            return _o(*a, **kw)
        setattr(mod, name, f)
    o_w = oh_.wrist                                       # the one wrist reads its skin off the rigs' modules

    def wrist(*a, _o=o_w, **kw):
        if not on[0]:
            return _o(*a, **kw)
        keep = (client_ob.SKIN, sofia_ob.SKIN)
        client_ob.SKIN = sofia_ob.SKIN = CANON
        try:
            return _o(*a, **kw)
        finally:
            client_ob.SKIN, sofia_ob.SKIN = keep
    oh_.wrist = wrist
    if "draw" in getattr(hv, "_ORIG", {}):                # tap_insert draws its finger with hands_ps' own draw
        o2 = hv._ORIG["draw"]

        def f2(k, g, hx, hy, w, skin, d, arm, _o=o2):
            return _o(k, g, hx, hy, w, CANON if on[0] else skin, d, arm)
        hv._ORIG["draw"] = f2
    skins = [(p, "skin", p["skin"]) for p in kit.PEOPLE.values() if "skin" in p]
    mods = [(m, "SKIN", m.SKIN) for m in (client_ob, sofia_v4, sofia_ob) if hasattr(m, "SKIN")]

    def paint(flag):
        for p, kk, v in skins:
            p[kk] = FLAG if flag else v
        for m, kk, v in mods:
            setattr(m, kk, FLAG if flag else v)
    return paint


def _skins():
    import kit, client_ob, sofia_v4
    sk = [tuple(p["skin"]) for p in kit.PEOPLE.values() if "skin" in p] + [client_ob.SKIN, sofia_v4.SKIN]
    return np.array(sk) * 255.0


def _components(mask):
    from scipy import ndimage
    lab, n = ndimage.label(mask)
    return lab, n


def run(A, every=1, quiet=False):
    from scipy import ndimage
    on = [False]
    paint = _flagging(on)
    faults = []
    for s in A.T["shots"]:
        for n in range(s["n0"], s["n0"] + s["nd"], every):
            t = n / 12.0 + 1e-4
            on[0] = True; paint(True)
            try:
                b = np.asarray(_png(A, t)).astype(int)
                faces = list(A.QA.get("faces", []))
            finally:
                on[0] = False; paint(False)
            flag = (b[..., 0] > 225) & (b[..., 1] < 50) & (b[..., 2] > 225)
            canon = (b[..., 0] < 40) & (b[..., 1] > 215) & (b[..., 2] > 215)
            near = ndimage.binary_dilation(canon, iterations=40)        # her bracelet sits between forearm and hand
            if s["shot"] in NOT_HANDS:
                continue
            lab, m = ndimage.label(flag)
            for i in range(1, m + 1):
                ys, xs = np.nonzero(lab == i)
                area = len(xs)
                if area < 50 or area > 7000:
                    continue
                cx, cy = xs.mean(), ys.mean()
                if near[ys, xs].any():                                 # a bare forearm running into a canon hand
                    continue
                H_, W_ = flag.shape
                if xs.min() <= 1 or ys.min() <= 1 or xs.max() >= W_ - 2 or ys.max() >= H_ - 2:
                    continue                                           # cut by the frame: an arm whose hand is out of shot
                if any(_in_face(cx, cy, f) for f in faces):
                    continue
                ev = np.linalg.eigvalsh(np.cov(np.vstack([xs, ys]))) if area > 2 else (1, 1)
                if ev[0] <= 0 or (ev[1] / ev[0]) ** 0.5 > 2.6:      # long and thin: a forearm, a neck, not a hand
                    continue
                faults.append((s["shot"], n, int(cx), int(cy), area))
                if not quiet:
                    print("%6.2f s  %-5s skin shape of %d px at (%d, %d) that no canon hand drew" % (n / 12.0, s["shot"], area, cx, cy))
    return faults


def _in_face(x, y, f):
    try:
        _who, (fx, fy), r = f
    except (TypeError, ValueError):
        return False
    return (x - fx) ** 2 + (y - fy) ** 2 < (r * 2.2) ** 2


def _png(A, t):
    from PIL import Image
    A.still(t, 540).write_to_png("/tmp/_qa_pic.png")
    return Image.open("/tmp/_qa_pic.png").convert("RGB")


if __name__ == "__main__":
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    if "--plant" in sys.argv:
        A = importlib.import_module("ob_anim_v19")
        f = run(A, every=6, quiet=True)
        print("plant (v19): %d faults" % len(f))
        sys.exit(1 if f else 0)
    A = importlib.import_module("ob_anim")
    f = run(A)
    print("picture pass: %d faults" % len(f))
    sys.exit(1 if f else 0)
