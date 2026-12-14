"""Row put_on (uptimez hands_v12_put_on), drawn in episode 15b's shot 7.2 with its own rigs: Pam puts the tape medal on
Don's bowed head. Old (her `palm` on his head) beside the row's three keys; colour and black silhouettes at 270 px.
Usage: python3 da_put_on_test.py OUT_DIR   (the module is read from an uptimez checkout: PUT_ON_SRC, until it is pulled)"""
import os
import sys
import math
sys.path.insert(0, ".")
sys.path.append(os.environ.get("PUT_ON_SRC", "/home/claude/uptimez/src"))
import numpy as np
from PIL import Image, ImageDraw
import da_split as D
D.CANON15[0] = True
D._setup()
import da_anim_s7 as S7
import da_anim_s6 as S6
import da_s8r as r8
import da_layouts as dl
import hands_v12_put_on as po
from da_layouts import ds

PUT = [None]                                   # None: the film as it is; "show" / "place" / "release"
fn = D._s72_fn()
ns = fn.__globals__
rig0, medal0 = ns["rig_hands"], S6.medal
INFO = {}


def rig_hands(k, draw, scale, jobs, sex="m", skin=dl.MALE):
    if PUT[0] is None or sex != "f" or 1 not in jobs:
        return rig0(k, draw, scale, jobs, sex=sex, skin=skin)
    on = dl.GROUND["on"][0]; dl.GROUND["on"][0] = False
    try:
        lg = r8._arm_log(lambda k_: draw(k_, (0, 0, 0, 0)))
    finally:
        dl.GROUND["on"][0] = on
    SR, l_ = lg[1][0], lg[1][1]
    w = 15 * 1.15 * 1.25 * scale
    T = jobs[1]["T"]
    top = (T[0] - S7.HAND_ON[0], T[1] - S7.HAND_ON[1])           # (the film: her wrist from the crown point)
    K = po.keys(SR, l_, l_, w, top, 13 * 1.0, 1)
    INFO[PUT[0]] = dict(short=K["place"]["short"], angle=K[PUT[0] if PUT[0] != "release" else "place"]["angle"])
    jobs = dict(jobs)
    if PUT[0] in ("show", "place"):
        key = K[PUT[0]]
        thing = lambda k_: medal0(k_, key["thing"][0], key["thing"][1], ang=0.0 if PUT[0] == "show" else 0.5, prop=True)
        jobs[1] = dict(T=key["wrist"], pose="PINCH", out=1, reach=True, contact="tip", behind=True,
                       obj=lambda k_, P, w_: thing(k_))
    else:
        wr, d = K["place"]["wrist"], K["place"]["d"]
        jobs[1] = dict(T=(wr[0] - d[0] * 0.5 * w - 4, wr[1] - d[1] * 0.5 * w - 10), pose="PALM", out=1, reach=True)
    return rig0(k, draw, scale, jobs, sex=sex, skin=skin)


def medal(k, x, y, ang=None, prop=False):
    if PUT[0] in ("show", "place") and prop:                    # (the row draws it, before the hand)
        return
    return medal0(k, x, y, ang=ang, prop=prop)


def still(t, put):
    import da_hand_gate as g
    PUT[0] = put
    ns["rig_hands"], S6.medal = rig_hands, medal
    try:
        with ds.no_badges(), dl.don_legs(), dl.sofia_lib_hands(), dl.face_guard():
            g.reset()
            s = D.s72_surface(t)
    finally:
        ns["rig_hands"], S6.medal = rig0, medal0
        PUT[0] = None
    p = "/tmp/po/_%s_%s.png" % (put, t); s.write_to_png(p)
    return Image.open(p).convert("RGB")


if __name__ == "__main__":
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    T = dict(show=float(os.environ.get("T_SHOW", 0.95)), place=1.22, release=1.36)
    tiles = [("old: palm on his head", still(T["place"], None)), ("1 show", still(T["show"], "show")),
             ("2 place", still(T["place"], "place")), ("3 release", still(T["release"], "release"))]
    for name, im in tiles:
        im.save(os.path.join(out, "put_on_%s.png" % name.split(":")[0].replace(" ", "_")))
    W = 540
    sh = Image.new("RGB", (W * 4, 960 + 30), "white"); d = ImageDraw.Draw(sh)
    for i, (name, im) in enumerate(tiles):
        sh.paste(im, (i * W, 30)); d.text((i * W + 6, 8), name, fill="black")
    sh.save(os.path.join(out, "put_on_7_2_full.png"))
    print(INFO)
