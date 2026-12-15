"""Approved. (E16): day vs night on six key stills (15 Dec test, Tomas). Night = the locked E16 night (rv_night_bp);
day = the same canon room still without the night layer (S.still + the cast). Nothing else changes.

  python3 rv_board4_daynight.py  ->  ../the-review/rv_daynight_v1.png
"""
import os

from PIL import Image, ImageDraw, ImageFont

import rv_board4_all as ALL                 # every act's shots registered
import rv_board4_act1 as A1
import rv_board4_act6 as A6
import rv_night_bp as N
import rv_set_bp as S
import rv_board4 as B
import kit

SIDS = ["1.1a", "1.4a", "3.7b", "5.10", "6.2d", "7.1b1"]


def s62d():                                    # 6.2 drawable (K2 v7 is a night file): 6.1's staging, APPROVER: CEO,
    sp = A6.s61()                              # Father's finger toward the screen as K2
    def draw(k):
        h = {"robot": A6.robot_throne(k, "APPROVER: CEO")}
        h["father"] = A6.father_stand(k, (-1, -0.4), pose=(-112, -30, -6, 0), hands=("point", "quiet"))
        h["don"] = A6.don(k, face="shock", look=(1, -0.5))["head"]
        return h
    sp["draw"] = draw; sp["hands"] = "father: point, quiet; don: quiet, quiet"
    return sp


A1.SHOTS["6.2d"] = s62d; A1.CAMS["6.2d"] = "W"
_night = N.night


def day(cam, before=None, robot=False):
    s = S.still(cam)
    k = kit.Ctx(__import__("cairo").Context(s), 0)
    k.c.save(); S.R.view(k.c, *cam)
    if before:
        before(k)
    k.c.restore()
    return s


def render(sid, mode):
    N.night = _night if mode == "night" else day
    try:
        im, f, n = A1.still(sid)
    finally:
        N.night = _night
    return im.convert("RGB"), f


if __name__ == "__main__":
    tw, th = 270, 480
    S_ = Image.new("RGB", (20 + len(SIDS) * (2 * tw + 30), 60 + th + 30), (246, 244, 238))
    d = ImageDraw.Draw(S_)
    fb = ImageFont.truetype("DejaVuSans-Bold.ttf", 16); f = ImageFont.truetype("DejaVuSans.ttf", 13)
    d.text((20, 14), "APPROVED. (E16) day vs night · six key stills at 270 px · left NIGHT (locked v6), right DAY (canon room)",
           fill=(0, 0, 0), font=fb)
    for i, sid in enumerate(SIDS):
        x = 20 + i * (2 * tw + 30)
        for j, mode in enumerate(("night", "day")):
            im, fl = render(sid, mode)
            im.save("/tmp/rv_dn_%s_%s.png" % (sid, mode))
            S_.paste(im.resize((tw, th), Image.LANCZOS), (x + j * (tw + 4), 44))
            print(sid, mode, fl or "none", flush=True)
        d.text((x, 44 + th + 6), "%s   night | day" % sid, fill=(0, 0, 0), font=f)
    out = os.path.join(B.EP, "rv_daynight_v1.png")
    S_.save(out); print("wrote", out)
