"""DADDY'S HOME loop 1 in the office: the spoken lines (plan step 5). Place rows of docs/rules-bubbles.md: `side` for people,
`overhead` for the robot's antenna and, where a sign or a face takes both sides, Don's bare scalp; the series look
(speech.series_look). Father in his booth and on the phone keeps the film's dark bubble. The face is measured on the pixels
of this frame: the mouth's row, out over the skin to the cheek's line. The box stays where the line's first drawing put it."""
import math

import cairo
import numpy as np

import dh_anim1 as V1
import dh_anim1_v8 as A1
import dh_anim4_v8 as A4
import dh_anim5_v8 as A5
import dh_anim6_v8 as A6
import dh_cast as dc
import dh_office as O
import dh_scenes as ds
import speech
import speech_gate

s4, s5, s6 = A4.sc, A5.sc, A6.sc
one = lambda sc, key, text: lambda tt: text if sc.speaking(key, tt) else None
two = lambda sc, key, a, b, cut: lambda tt: (a if sc.since(key, tt) < cut else b) if sc.speaking(key, tt) else None
LINES = {"0.4": ("don", one(V1, "0.4", "Dad! Great timing!")), "0.6": ("don", one(V1, "0.6", "Tomorrow?")),
         "5.1": ("repair", one(s4, "5.2", "I'm here to inspect the machine.")), "5.3": ("don", two(s4, "5.3", "Of course.", "We've been expecting you.", 0.72)),
         "6.1": ("don", one(s4, "6.1a", "Complete...")), "6.1'": ("don", one(s4, "6.1a", "...transparency.")), "6.1''": ("don", two(s4, "6.1b", "Premium.", "On us.", 0.62)),
         "6.2": ("robot", one(s4, "6.2", "Premium search is non-functional.")), "6.3": ("don", one(s4, "6.3", "Then make it lifetime.")),
         "7.3b": ("robot", one(s5, "7.3b", "CEO responsible.")), "7.4": ("repair", one(s5, "7.4", "All clear.")), "7.5": ("don", one(s5, "7.5", "The company?")),
         "7.6": ("repair", one(s5, "7.6", "The coffee machine.")), "7.8": ("pam", two(s5, "7.8", "Some inspect.", "Others drink.", 0.95)),
         "8.2'": ("don", one(s6, "8.2", "Mom! I'm...")), "8.2''": ("don", one(s6, "8.2", "...the CEO!"))}
R = {"don": 48 * .60, "repair": 52 * .56, "pam": 46 * .54, "sofia": 44 * .56, "mom": 46 * .54, "robot": 40 * .48}      # head radius, set units
MOUTH = {"don": 27, "repair": 30, "pam": 30}                # the mouth's row under the head's middle, rig units
SC = {"don": .60, "repair": .56, "pam": .54}
# shot -> its places, first the wanted one. below: no wall beside his face, the chest clear (6.1: the visitor and the sticker; 7.8: her mug; 8.2': Mom, his hand)
PLACE = {"5.1": ["right"], "6.1": ["below"], "6.1'": ["below"], "6.1''": ["below"], "7.8": ["below"], "8.2'": ["below"], "8.2''": ["right"], "7.4": ["left"], "7.6": ["left"], "7.5": ["below"]}
LABELS = [(543, 318, 590, 338), (543, 364, 592, 382)]       # FILES, LOST FILES: the words, not the cabinet
CUP = [(784, 303, 812, 332)]                                # the coffee running into its cup: the proof of "All clear."
HEADS = {}
PIN = {}
TOPS = {}                                                   # an antenna's box holds still for its line; the nod is under 4 px
CHECKS = []


def _spy(mod, fn, who):
    f = getattr(mod, fn)

    def g(k, *a, **kw):
        r = f(k, *a, **kw); w = k.c.get_target()
        if isinstance(r, dict) and "head" in r and hasattr(w, "get_width") and w.get_width() >= 540:
            HEADS[who] = k.c.user_to_device(*(r.get("screen") or r["head"])[:2]), math.hypot(*k.c.user_to_device_distance(1, 0))
        return r
    for at in ("_real", "_mh", "_mf"):
        if hasattr(f, at):
            setattr(g, at, getattr(f, at))
    setattr(mod, fn, g)


def install():
    import robot_mf
    import don_v4
    speech.series_look()
    _spy(ds.sb, "don", "don"); _spy(dc, "repairman", "repair"); _spy(ds.pb, "pam", "pam"); _spy(ds.scs, "sofia", "sofia"); _spy(ds.sb.mfs, "mom", "mom")
    _spy(robot_mf, "robot", "robot")
    sof = ds.scs.sofia

    def sofia(k, *a, **kw):
        kw["badge"] = False; return sof(k, *a, **kw)
    ds.scs.sofia = sofia
    don_v4.staff_badge = lambda *a, **k: None               # name badges off (his 5A)


SKIN = {"don": (245, 198, 165), "repair": None, "pam": (255, 219, 172)}


def _cheek(px, x, y, side, hi, rad, who):
    """the outermost skin of the face in the mouth's row, coming in from the wall (540 units)"""
    sk = np.array((SKIN[who] or [v * 255 for v in ds._co.SKIN])[::-1]); row = np.abs(px[int(y * hi), :, :3].astype(int) - sk).max(1) < 24; run = 0
    for i in range(int(rad * 1.3 * hi), 0, -1):
        j = int(x * hi) + side * i
        run = run + 1 if 0 <= j < px.shape[1] and row[j] else 0
        if run >= 3 * hi:
            return (j + side * run) / hi
    return x + side * rad * 0.8


def _chin(px, x, my, hi, rad, who):
    """skin between the mouth and the jaw, 45% down"""
    sk = np.array((SKIN[who] or [v * 255 for v in ds._co.SKIN])[::-1]); m = []
    for dx in (-4, 0, 4):
        col = np.abs(px[int(my * hi):int((my + rad) * hi), int((x + dx) * hi), :3].astype(int) - sk).max(1) < 24; ys = np.nonzero(col)[0]
        if len(ys):
            br = np.nonzero(np.diff(ys) > 3 * hi)[0]; e = ys[br[0]] if len(br) and br[0] > 3 * hi else ys[-1]; m.append((ys[0] + 0.45 * (e - ys[0])) / hi + my)
    return x, float(np.median(m)) if m else my + 0.3 * rad


def draw(k, sid, tt, n, cam, extra=()):
    if sid not in LINES or LINES[sid][1](tt) is None:
        return None
    who, fn = LINES[sid]; LINES_WHO[0] = who; text = fn(tt); surf = k.c.get_target(); hi = surf.get_width() / 540.0; before = speech_gate.snapshot(surf)
    H = {w: (p[0] / hi, p[1] / hi, z / hi) for w, (p, z) in HEADS.items()}; hx, hy, z = H[who]
    cx, cy, zz = O.CAMS[O_NAME[0]][0]; f = lambda x, y: (270 + (x - cx) * zz, 480 + (y - cy) * zz)
    signs = [f(a, b) + f(c, d) for a, b, c, d in ([O.SIGNS[s] for s in O.SIGNS if s not in ("machine", "FILES")] + LABELS + (CUP if sid == "7.4" else []))]
    signs = [s for s in signs if s[2] > 0 and s[0] < 540 and s[3] > 0 and s[1] < 960] + list(extra)
    r = lambda w: R[w] * zz
    others = [(H[w][0], H[w][1], r(w)) for w in H if w != who and -40 < H[w][0] < 580]; head = (hx, hy, r(who)); avoid = signs + [speech_gate.RAIL]
    k.c.save(); k.c.identity_matrix(); k.c.scale(hi, hi)
    try:
        import kit
        best = None; key = (sid, text); my = hy + MOUTH.get(who, 0) * SC.get(who, 1) * z; wide = speech.MAX_W[0]
        if who == "robot":
            places = ["over"]
        else:
            places = PLACE.get(sid, ["left", "right"] if hx > 270 else ["right", "left"])
        mkt = lambda p: (dict(above=TOPS.setdefault(key, _top(before, hx, hy, hi)), mono=who == "robot") if p == "over" else dict(below=True, chin=_chin(before, hx, my, hi, r(who), who), mouth=(hx, my)) if p == "below"
                         else dict(aim=(_cheek(before, hx, my, -1 if p == "left" else 1, hi, r(who), who) + (1 if p == "left" else -1), my), mouth=(hx, my)))
        fill = speech.TINT if who == "robot" else None
        todo = [(PIN[key][1], PIN[key][2], PIN[key][0])] if key in PIN else []
        todo += [(p, w, None) for p in places for w in ((340,) if who == "robot" else (300, 260, 220, 190, 165, 145, 100))]
        for p, w, pin in todo:                              # each place and width tried on a scratch copy; the first clean one is drawn
            kw = mkt(p); speech.MAX_W[0] = w; s2 = _scaled(surf, hi); b2 = speech_gate.snapshot(s2)
            box, tip = speech.draw(kit.Ctx(cairo.Context(s2), 0), text, head, others=others, avoid=avoid, pin=pin, **kw)
            if box is None:
                continue
            bad = speech_gate.check(s2, box, tip, others + ([] if p == "below" else [head]), above=kw.get("above"), aim=kw.get("aim") or kw.get("chin"), before=b2, avoid=signs, fill=fill)
            if p in ("left", "right") and (tip[0] < hx) != (p == "left"):
                bad = bad + ["other side"]
            if best is None or len(bad) < best[0]:
                best = (len(bad), bad, kw, pin, p, w)
            if not bad:
                break
        speech.MAX_W[0] = best[5]; box, tip = speech.draw(k, text, head, others=others, avoid=avoid, pin=best[3], **best[2]); speech.MAX_W[0] = wide
        PIN.setdefault(key, (box, best[4], best[5]))
        CHECKS.append((sid, n, text, best[1])); return box, tip, best[1]
    finally:
        k.c.restore()


def _scaled(surf, hi):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960); c = cairo.Context(s); c.scale(1 / hi, 1 / hi); c.set_source_surface(surf); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); return s


def _top(px, hx, hy, hi):
    """where an overhead tail lands: the antenna's yellow ball, or the top of the bare scalp"""
    x0, x1 = max(0, int((hx - 34) * hi)), int((hx + 34) * hi); y1 = int(hy * hi); a = px[:y1, x0:x1, :3].astype(int)
    ball = (a[..., 2] > 215) & (a[..., 1] > 160) & (a[..., 0] < 110); ys, xs = np.nonzero(ball)
    if len(ys) > 30 and LINES_WHO[0] == "robot":
        return (x0 + xs.mean()) / hi, ys.min() / hi + 1.5
    col = px[:y1, int((hx + 6) * hi), :3].astype(int); sk = np.abs(col - np.array([165, 198, 245])).max(1) < 30; y = y1 - 1; last = y1; miss = 0
    while y > 0 and miss < 40 * hi:
        if sk[y]:
            last, miss = y, 0
        else:
            miss += 1
        y -= 1
    return hx + 6, last / hi + 2.0


LINES_WHO = [None]
O_NAME = [None]


def father(k, sid, tt, phone=None):
    """his dark bubble: under his chin in the booth, or from the phone in Don's hand (0.5b)"""
    if phone:
        if V1.speaking("0.5", tt):
            A1._v10_bubble(k.c, "I arrive at five.", phone, y=150, side=1, maxw=150, dark=True)
        return
    t = {"0.3": "Donnie." if V1.speaking("0.3", tt) else None, "0.5a": "My men go in first." if V1.speaking("0.5", tt) else None, "0.7a": "Today." if V1.speaking("0.7", tt) else None}.get(sid)
    if t:
        A1._v10_bubble(k.c, t, (270, 164), y=200, up=True, dark=True)
