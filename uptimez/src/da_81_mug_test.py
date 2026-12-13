"""15b 7.3 wide / 8.1h (13 Dec; hand jobs 15b v2): Pam's mug by its handle, the canon's way: the hand ON the end of her
own arm (hands_v4.wrist_anchor_v5b: the arm runs into the wrist), the forearm level across her chest (the grip's line
is across an upright handle), "back", the mug, "front" (handle_grip v5b). v8: the grip set by the handle, the arm sent
to the old wrist: palm, fingers and forearm apart. Variant A: held before her chest. A still.
Usage: python3 da_81_mug_test.py OUT.png"""
import sys
import math
sys.path.insert(0, ".")
import cairo
import kit
import da_73_test as T73                                  # (sets the canon up; the Client's wide pose)
import da_split as D
import da_s8 as s8
import da_s8r as r8
import da_layouts as dl
import da_hand_gate as g
import da_cups as cu
import hand_lib_v4 as hl
import hands_v4 as hv
import os as _os
sys.path.append(_os.environ.get("PUT_ON_SRC", "/home/claude/uptimez/src"))

ON = [False]
WRIST_Y = [-28.0]       # from the desk's far edge: the mug held up clear of the plan's top (cups sheet v2: CUP_GRIP)
DROP = [1.0]            # her wrist below the shoulder, in bone lengths: the upper arm hangs, the forearm level
IN = [0.92]             # and toward her middle
GRIP_W = 0.80
GRIP = ["canon"]        # "canon": hands_v4.handle_grip_v5b as canon_hands routes it (edition 2026-12-13: v6 at film size)         # "v6": uptimez hands_v13_handle (attempt, 13 Dec), read from PUT_ON_SRC until pulled
REF_W = 15.0            # the width the canon's handle_grip sheet draws it at (female 15)
S_MUG = [1.0]
REACH = [0.90]          # her wrist out from the shoulder, in arm lengths
rh0 = dl.rig_hands
INFO = {}


def rig_hands(k, draw, scale, jobs, sex="m", skin=dl.MALE):
    if not (ON[0] and sex == "f" and 1 in jobs and (jobs[1].get("pose") == "CUP_GRIP")):
        return rh0(k, draw, scale, jobs, sex=sex, skin=skin)
    on = dl.GROUND["on"][0]; dl.GROUND["on"][0] = False
    try:
        lg = r8._arm_log(lambda k_: draw(k_, (0, 0, 0, 0)))
    finally:
        dl.GROUND["on"][0] = on
    SR, l_ = lg[1][0], lg[1][1]
    yw = s8.DESK_TOP_Y + WRIST_Y[0]                                   # her wrist just over the desk's far edge
    dy = min(max(yw - SR[1], 0.0), 0.98 * l_)
    Tw = (SR[0] + REACH[0] * 2 * l_, yw)                            # out to her side, the elbow under the line
    INFO["S"] = (round(SR[0]), round(SR[1]), round(l_))
    jobs = dict(jobs)
    jobs[1] = dict(T=Tw, pose="CUP_GRIP", out=1, elbow="down", near=True)
    keep = hl.draw_lr

    def draw_lr(k_, pose, x, y, d, w, skin_, arm, obj=None, back_obj=None, reach=None):
        if pose != "CUP_GRIP":
            return keep(k_, pose, x, y, d, w, skin_, arm, obj=obj, back_obj=back_obj, reach=reach)
        hw = GRIP_W * w
        P = (x + 0.98 * hw, y)                                   # the handle's middle inside her fist; her wrist at (x, y)
        s_ = S_MUG[0]
        base = (P[0] + cu.HC * s_, P[1] + 15 * s_)               # the mug stands on the desk, its handle toward her
        c_ = k_.c; f_ = hw / REF_W                               # (the grip drawn at the canon sheet's own width, scaled
        c_.save(); c_.translate(*P); c_.scale(f_, f_)            # down with its outlines: at 11 units with 2-unit outlines
        if GRIP[0] == "canon":
            c_.restore()
            hv.handle_grip_v5b(c_, P[0], P[1], hw, math.pi / 2, skin_, arm=1, part="back")
            c_.save()
        elif GRIP[0] == "v6":
            import hands_v13_handle as h13
            c_.restore()
            h13.handle_grip_v6(c_, P[0], P[1], hw, math.pi / 2, skin_, arm=1, part="back")
            c_.save()
        else:
            hv.handle_grip_v5b(c_, 0, 0, REF_W, math.pi / 2, skin_, arm=1, part="back")   # the fingers were all ink)
        c_.restore()
        keepL = cu.LABEL[0]; cu.LABEL[0] = "PAM"                 # (the episode's prop: her mug with PAM on it)
        cu.mug(k_, base[0], base[1], s_, handle=-1, kind="mustard", state="held", name="big mug")
        cu.LABEL[0] = keepL
        c_.save(); c_.translate(*P); c_.scale(f_, f_)
        if GRIP[0] == "canon":
            c_.restore()
            hv.handle_grip_v5b(c_, P[0], P[1], hw, math.pi / 2, skin_, arm=1, part="front")
            c_.save()
        elif GRIP[0] == "v6":
            c_.restore()
            h13.handle_grip_v6(c_, P[0], P[1], hw, math.pi / 2, skin_, arm=1, part="front")
            c_.save()
        else:
            hv.handle_grip_v5b(c_, 0, 0, REF_W, math.pi / 2, skin_, arm=1, part="front")
        c_.restore()
        s8.HOLD_GOT["base"] = base; s8.HOLD_GOT["handle"] = -1
        INFO["d"] = tuple(round(v, 2) for v in d); INFO["wrist"] = (round(x), round(y)); INFO["base"] = (round(base[0]), round(base[1]))
        return math.atan2(d[1], d[0]), arm
    hl.draw_lr = draw_lr
    try:
        return rh0(k, draw, scale, jobs, sex=sex, skin=skin)
    finally:
        hl.draw_lr = keep


def still(t, on):
    ON[0] = on
    dl.rig_hands = rig_hands
    s8.L_ = None
    T73.MODE[0] = "wide"
    try:
        return T73.still(t, True)
    finally:
        dl.rig_hands = rh0; ON[0] = False


if __name__ == "__main__":
    from PIL import Image, ImageDraw
    tiles = []
    for name, on in (("v8 mug hand (the Client already new)", False), ("NEW: handle_grip on her own arm's end", True)):
        s = still(3.3, on); s.write_to_png("/tmp/po/_mug.png"); tiles.append((name, Image.open("/tmp/po/_mug.png").convert("RGB")))
    print(INFO)
    sh = Image.new("RGB", (550 * 2 + 700, 990), "white"); d = ImageDraw.Draw(sh)
    for i, (n, im) in enumerate(tiles):
        sh.paste(im, (i * 550, 30)); d.text((i * 550 + 6, 8), n, fill="black")
        sh.paste(im.crop((150, 470, 390, 700)).resize((600, 575), Image.LANCZOS), (1100, 30)) if i == 1 else None
    sh.paste(tiles[0][1].crop((150, 470, 390, 700)).resize((300, 288), Image.LANCZOS), (1100, 640))
    sh.save(sys.argv[1])
