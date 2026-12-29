"""15b 7.2, the medium shot round the insert 7.2i (13 Dec; hand jobs 15b v2). Stills only.
  pick   Pam R: `pinch` on the star at her own cardigan (the thing first, the pads on its edge); no hand to his head
  after  Pam R: hanging, `quiet`; the star on his head
  both   Pam L: `pinch` on the mask page's side edge, the page drawn BEFORE the hand (v8 drew it after: no hand on it)
Usage: python3 da_72_medium_test.py OUT.png"""
import os
import sys
import math
sys.path.insert(0, ".")
sys.path.append(os.environ.get("PUT_ON_SRC", "/home/claude/uptimez/src"))
import cairo
import kit
import da_split as D
D.CANON15[0] = True
D._setup()
import da_anim_s7 as S7
import da_anim_s6 as S6
import da_s8r as r8
import da_layouts as dl
import da_hand_gate as g
import hands_v9_pinch as h9
import canon_hands as _ch


class po:                                       # (the reach of a hold, from the put-on attempt: inlined, 13 Dec)
    @staticmethod
    def _reach(shoulder, l1, l2, contact, w, pad):
        wr = contact
        for _ in range(8):
            e, h = _ch.arm_ik(shoulder, wr, l1, l2)
            n = math.hypot(h[0] - e[0], h[1] - e[1]) or 1e-6
            d = ((h[0] - e[0]) / n, (h[1] - e[1]) / n)
            wr = (contact[0] - d[0] * pad * w, contact[1] - d[1] * pad * w)
        e, h = _ch.arm_ik(shoulder, wr, l1, l2)
        n = math.hypot(h[0] - e[0], h[1] - e[1]) or 1e-6
        d = ((h[0] - e[0]) / n, (h[1] - e[1]) / n)
        p = (h[0] + d[0] * pad * w, h[1] + d[1] * pad * w)
        short = math.hypot(p[0] - contact[0], p[1] - contact[1])
        return dict(contact=contact, elbow=e, wrist=h, d=d, short=short if short > 1.5 else 0.0,
                    angle=_ch.inner_angle(shoulder, e, h))
from da_layouts import ds

fn = D._s72_fn()
ns = fn.__globals__
rig0, medal0, holes0 = ns["rig_hands"], S6.medal, S6.page_holes
MODE = [None]                                   # None: v8 as it is; "pick" / "after"
EDGE = [(-22.0, -26.0)]                          # the page's side edge where her pads go, from its middle
INFO = {}


def rig_hands(k, draw, scale, jobs, sex="m", skin=dl.MALE):
    if MODE[0] is None or sex != "f" or k.c.get_target().get_width() < 100:
        return rig0(k, draw, scale, jobs, sex=sex, skin=skin)
    fv = dict(zip(draw.__code__.co_freevars, (c_.cell_contents for c_ in draw.__closure__)))
    px, pf = fv["px"], fv["pf"]
    on = dl.GROUND["on"][0]; dl.GROUND["on"][0] = False
    try:
        lg = r8._arm_log(lambda k_: draw(k_, (0, 0, 0, 0)))
        with g.paused():
            kk = kit.Ctx(cairo.Context(cairo.ImageSurface(cairo.FORMAT_RGB24, 8, 8)), 0)
            phx, phy, _ = ns["_head"](rig0(kk, draw, scale, {}, sex=sex, skin=skin), "pam")
    finally:
        dl.GROUND["on"][0] = on
    (SL, l_, _), (SR, _r, _) = lg[0], lg[1]
    w = 15 * 1.15 * 1.25 * scale
    pc = (phx, phy - S6.HOLE_DY + 1)
    jobs = {}
    import da15_canon_shots as CS_
    if CS_.MINUTES[0]:                                           # (14 Dec: the minutes held one way in every shot)
        import da_minutes as M_
        if CS_.WANT72[0] is not None:                            # (her own face is too near her own shoulder for the row:
            pc = (SL[0] + CS_.WANT72[0][0], SL[1] + CS_.WANT72[0][1])   # the mask lowered, hanging from her hand at her side)
        jobs[-1], sol = M_.hold(pc, S6.PS, draw, scale, -1, skin, lambda k_, cx, cy: holes0(k_, cx, cy, 2),
                                out=-1, elbow=CS_.ELBOW.get("7.2"), sex=sex)
        jobs[-1]["near"] = True
        CS_.SOL["7.2"] = (tuple(round(q) for q in pc), tuple(round(q) for q in sol["centre"]), round(sol["m"], 1),
                          round(math.degrees(math.atan2(sol["d"][1], sol["d"][0]))))
        INFO["L"] = (round(sol["m"]), 0)
    else:
        kL = po._reach(SL, l_, l_, (pc[0] + EDGE[0][0], pc[1] + EDGE[0][1]), w, h9.RIM_X)
        jobs[-1] = dict(T=kL["wrist"], pose="PINCH", out=-1, reach=True, contact="tip", behind=True, near=True,
                        obj=lambda k_, P, w_: holes0(k_, pc[0], pc[1], 2))
        INFO["L"] = (round(kL["short"]), round(kL["angle"]))
    if MODE[0] == "pick":
        mx, my = S6.medal_at(px, pf)
        kR = po._reach(SR, l_, l_, (mx + 13, my), w, h9.RIM_X)
        jobs[1] = dict(T=kR["wrist"], pose="PINCH", out=1, reach=True, contact="tip", behind=True, near=True,
                       obj=lambda k_, P, w_: medal0(k_, mx, my, ang=0.0))
        INFO["R"] = (round(kR["short"]), round(kR["angle"]))
    CA = sys.modules.get("da_canon_arms"); CA = CA if CA and CA.gem() else None
    if CA:                                                       # (28 Dec) S63's hand takes the star off herself
        CA.want(k, 1, None); jobs.pop(1, None)
        if CS_.MINUTES[0]:
            CA.want(k, -1, "PSHEET", at=(sol["centre"][0] + 40 * S6.PS - 3, sol["centre"][1] - 8))   # H1 on the page's near edge
        if MODE[0] == "pick":
            mx, my = S6.medal_at(px, pf); CA.want(k, 1, "PSTAR", at=(mx + 9, my)); g.arms_ok("7.2: the star on her own cardigan")
            try:
                r_ = rig0(k, draw, scale, jobs, sex=sex, skin=skin); medal0(k, mx, my, ang=0.0); CA.top(k, mx + 9, my, who="pam"); return r_
            finally:
                pass
    with g.arms_ok_ctx("7.2: hands on her own body (the mask at her face, the star on her cardigan)") if hasattr(g, "arms_ok_ctx") else _null():
        return rig0(k, draw, scale, jobs, sex=sex, skin=skin)


class _null:
    def __enter__(self): return self
    def __exit__(self, *a): return False


def medal(k, x, y, ang=None, prop=False):
    if MODE[0] == "pick" and k.c.get_target().get_width() >= 100:
        return                                                   # (the pick draws it, under her fingers)
    return medal0(k, x, y, ang=ang, prop=prop)


def page_holes(k, *a, **kw):
    if MODE[0] is not None and k.c.get_target().get_width() >= 100:
        return []                                                # (drawn before her hand, as the pinch's thing)
    return holes0(k, *a, **kw)


def still(t, mode):
    MODE[0] = mode
    ns["rig_hands"], S6.medal, S6.page_holes = rig_hands, medal, page_holes
    try:
        with ds.no_badges(), dl.don_legs(), dl.sofia_lib_hands(), dl.face_guard():
            g.reset()
            return D.s72_surface(t)
    finally:
        ns["rig_hands"], S6.medal, S6.page_holes = rig0, medal0, holes0
        MODE[0] = None


if __name__ == "__main__":
    from PIL import Image, ImageDraw
    tiles = []
    for name, t, mode in (("v8 0:25 (her hand at his face)", 1.22, None), ("NEW before 7.2i: pick", 1.05, "pick"),
                          ("v8 after", 2.05, None), ("NEW after 7.2i", 2.05, "after")):
        s = still(t, mode); s.write_to_png("/tmp/po/_m.png"); tiles.append((name, Image.open("/tmp/po/_m.png").convert("RGB")))
    print(INFO)
    sh = Image.new("RGB", (540 * 4, 990), "white"); d = ImageDraw.Draw(sh)
    for i, (n, im) in enumerate(tiles):
        sh.paste(im, (i * 540, 30)); d.text((i * 540 + 6, 8), n, fill="black")
    sh.save(sys.argv[1])
    z = Image.new("RGB", (4 * 480, 640), "white")
    for i, (n, im) in enumerate(tiles):
        z.paste(im.crop((60, 560, 420, 1040 - 0)).resize((480, 640), Image.LANCZOS), (i * 480, 0))
    z.save(sys.argv[1].replace(".png", "_zoom.png"))
