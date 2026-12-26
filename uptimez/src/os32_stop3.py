"""One Star v32, stop 3 (Tomas 21 Dec 20:40, "proceed, žiūrim consistency, shot judėjimą"): every hand job in its
SHOT camera (os32_set.CAMS), the whole cast of the shot on its marks, so continuity and movement across cuts can be
read: who stands where, which hand holds what, screen direction, eyelines, the props from shot to shot.

Each posed person: the rig without hands (as the cut's base) + the prop, then the Gemini cut moved from its work
camera to the shot camera (both are pt_room.view: a scale and a shift, no turn). The rest of the cast: os32_cams._draw
(the canon rest hands: D-stand, K1, P-D1, S2). Rows that are not a Gemini paint (the canon cut-outs D-point, the gag,
the throw, 4.3a) show the frame they already have, labelled.

  python3 os32_stop3.py   ->  customer-success/stop3/S_<shot>.png, os32_stop3_board.png
"""
import os
import cairo
import numpy as np
from PIL import Image, ImageDraw, ImageFont

import kit
import pt_room as R
import os32_set as O
import os32_cams as OC
import os32_gemini_work as G
import os32_gemini_batch2 as B

HERE = os.path.dirname(__file__)
GEM = os.path.join(HERE, "..", "customer-success", "gemini32")
OUT = os.path.join(HERE, "..", "customer-success", "stop3")
HI = G.HI
W, H = 540 * HI, 960 * HI

B1 = {"OS-D4", "OS-D6", "OS-P2", "OS-C3", "OS-P1"}          # batch 1: cuts in gemini32/, the rest in batch2/

# (shot, camera, [(mark, pid or None for rest)], note)
SHOTS = [                      # (mark, pid or None, Don's face from os32_don_faces or None)
    ("1.1 open", "WIDE", [("sofia", "OS-S1"), ("robot", None), ("don", "OS-D1", 101)], "frame 0: phone, clipboard"),
    ("1.1 open", "DON", [("robot", None), ("don", "OS-D1", 101)], "101 at the phone"),
    ("1.1 gag", "FILE:OS-D4_check_relief.png", [], "stage 4: 105 > 114 > 115"),
    ("1.1 gag", "FILE:OS-D4_check_grip.png", [], "stage 4: horror (rig shock)"),
    ("1.4", "DON", [("robot", None), ("don", None, 75)], "Approved. 75-77 (D-point at st. 5)"),
    ("1.4b", "DON", [("robot", None), ("don", None, 90)], "reads the reply: 90"),
    ("2.1", "DON", [("robot", None), ("don", "OS-D1", 81)], "= OS-D1; 81-83 talk"),
    ("3.1", "DON", [("robot", None), ("don", "OS-D6", 75)], "Approved. again: 75-77"),
    ("3.2", "WIDE", [("sofia", "OS-S1"), ("robot", None), ("don", None)], "Sofía, clipboard at the hip"),
    ("3.3", "OTS", [("don_present", "OS-D7", 118), ("client", None)], "Recovered. 118"),
    ("3.4b", "CLIENT", [("client", "OS-C2")], ""),
    ("3.5", "CLIENT", [("client", "OS-C3")], "the throw: Runway take (7b v4)"),
    ("3.5b", "FILE:throw/t35b_2.png", [], "the hit (clip v1); faces 103 > 95 next"),
    ("4.1", "AT_DOOR", [("pam_door", "OS-P1"), ("client_stop", None)], ""),
    ("4.2b", "AT_DOOR", [("pam_door", "OS-P2"), ("client_stop", None)], "Client: K1, hand in the pocket"),
    ("4.3a", "FILE:batch2/c4seq/C4_02_al.png", [], "CLIENT_PIECE: Gemini frames"),
    ("4.3s", "CLIENT_PIECE", [("client", "OS-C5")], "the 7 up (was CLIENT_CU)"),
    ("4.4", "PAM_ROBOT", [("pam_door", None), ("client_stop", "OS-C8"), ("robot_step", None)], "robot steps; C: OS-C8"),
    ("5.1", "AT_DOOR", [("pam_door", "OS-P3"), ("client_stop", "OS-C6")], "both phones"),
    ("5.4d", "DON_CU", [("robot", None), ("don", None, 117)], "Customer success. 117"),
    ("6.1", "CLIENT_STOP", [("client_stop", "OS-C7")], "phone at his chest (OS-C7, grill 22 Dec)"),
    ("6.5", "SOFIA", [("sofia", "OS-S2")], ""),
    ("6.6a", "DON", [("robot", None), ("don", "OS-D8", 119)], "the clutch: 119"),
    ("6.6", "WIDE", [("sofia", "OS-S1"), ("robot", None), ("don", "OS-D1", 101)], "the end = frame 0"),
]


def _surf():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s); c.scale(HI, HI)
    return s, c, kit.Ctx(c, 0)


def _img(s):
    s.flush()
    return Image.frombuffer("RGBA", (W, H), bytes(s.get_data()), "raw", "BGRA", 0, 1).convert("RGBA")


def _who(mark):
    return mark.split("_")[0]


def _scale(mark):
    x, feet, sc = O.MARKS[mark]
    who = _who(mark)
    return sc if mark in OC.MARK_SCALE or who in OC.MARK_SCALE else OC.scale(who, feet)


def _work_cam(pid):
    p = G.POSES[pid]
    if "cam" in p:
        return p["cam"]
    if "_cam" not in p:
        G.work(pid, os.path.join(GEM, "" if pid in B1 else "batch2"), hands=False)
    return p["_cam"]


def _moved_cut(pid, cam, mark=None):
    """the cut from its work camera into cam; mark (opt-in, 22 Dec): a pose cut on another mark of the same person
    is moved and scaled about the feet as the rig is (r = the marks' scale ratio)"""
    cut = Image.open(os.path.join(GEM, "" if pid in B1 else "batch2", "%s_cut.png" % pid)).convert("RGBA")
    fc = G.POSES[pid].get("face_clear")              # opt-in (22 Dec, lip sync): the face is the rig's, so the hand's
    if fc:                                           # hull must not carry Gemini's closed lips over a talking mouth
        import numpy as np
        a = np.asarray(cut).copy()
        yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
        a[((xx - fc[0]) / fc[2]) ** 2 + ((yy - fc[1]) / fc[3]) ** 2 < 1, 3] = 0
        cut = Image.fromarray(a, "RGBA")
    so = G.POSES[pid].get("skin_only_left")          # opt-in (V33g, Tomas 23 Dec "0:15 robot ženkliukas plaukioja"):
    if so:                                           # left of x (work frame px) keep only the hand's skin and its ink,
        import numpy as np                           # not the robot's chest, bow and badge Gemini painted round it
        from scipy import ndimage
        a = np.asarray(cut).copy(); g = a[..., :3].astype(int)
        skin = (g[..., 0] > 200) & (g[..., 1] > 150) & (g[..., 2] > 110) & (g[..., 0] - g[..., 2] > 45)
        skin = ndimage.binary_fill_holes(ndimage.binary_closing(skin, iterations=3))
        keep = ndimage.binary_dilation(skin, iterations=5)
        zone = np.zeros(skin.shape, bool); zone[:, :so] = True
        a[zone & ~keep, 3] = 0
        cut = Image.fromarray(a, "RGBA")
    c1x, c1y, z1 = _work_cam(pid)
    c2x, c2y, z2 = cam
    pm = G.POSES[pid]["mark"]
    if mark is None or mark == pm:
        k = z2 / z1
        bx = HI * (270 + (c1x - c2x) * z2) - 270 * HI * k
        by = HI * (480 + (c1y - c2y) * z2) - 480 * HI * k
    else:
        xp, fp, _ = O.MARKS[pm]; xm, fm, _ = O.MARKS[mark]
        r = _scale(mark) / _scale(pm)
        k = z2 * r / z1
        bx = HI * 270 + HI * z2 * (xm - xp * r - c2x) + HI * z2 * r * (c1x - 270 / z1)
        by = HI * 480 + HI * z2 * (fm - fp * r - c2y) + HI * z2 * r * (c1y - 480 / z1)
    out = cut.transform((W, H), Image.AFFINE, (1 / k, 0, -bx / k, 0, 1 / k, -by / k), Image.BICUBIC)
    hf = G.POSES[pid].get("half_from")              # opt-in (V33, 23 Dec): one side of the picture from another pose's
    if hf:                                          # approved cut (the arm that did not change), the other from this one
        import numpy as np
        side, other = hf
        sx = HI * (270 + (O.MARKS[pm][0] - c2x) * z2)
        a = np.asarray(out).copy(); b = np.asarray(_moved_cut(other, cam, mark)).copy()
        xx = np.arange(a.shape[1])[None, :]
        keep_b = (xx >= sx) if side == "right" else (xx < sx)
        a[np.broadcast_to(keep_b, a.shape[:2])] = b[np.broadcast_to(keep_b, a.shape[:2])]
        out = Image.fromarray(a, "RGBA")
    return out


MOUTH = {}                                        # opt-in (22 Dec, lip sync): who -> the rig's own mouth code


PID_OVER = {}                                     # opt-in (V33, 23 Dec): mark -> another pose pid for this draw


def person(mark, pid, cam, face=None, look=None):
    import contextlib
    import os32_don_faces as DF
    pid = PID_OVER.get(mark, pid)
    mo = MOUTH.get(_who(mark))
    if _who(mark) in ("client", "pam", "sofia") and pid and (isinstance(face, str) or look is not None or mo):
        p = G.POSES[pid]; keep = dict(p)                 # opt-in (22 Dec, review 4-5): the rig's face and eyes
        if isinstance(face, str):
            p["face"] = face
        if look is not None:
            p["look"] = look
        if mo:
            p["mouth"] = mo
        try:
            return _person(mark, pid, cam)
        finally:
            p.clear(); p.update(keep)
    with (DF.face(face) if face else contextlib.nullcontext()):
        return _person(mark, pid, cam)


HEADS = []                                        # opt-in log (22 Dec, stage 5 bubbles): every rig's head as drawn, 540 space


def _log_head(c, who, o, sc):
    """the head the rig drew, in frame space (540 x 960), with its radius (cs_say.K) and, for the robot, its screen"""
    try:
        hi = c.get_target().get_width() / 540.0
        hx, hy = c.user_to_device(*o["head"])
        m = c.get_matrix()
        z = (abs(m.xx * m.yy - m.xy * m.yx)) ** 0.5 / hi
        K = {"don": 50.0, "robot": 52.0, "client": 54.0, "pam": 44.0, "sofia": 44.0}
        scr = None
        if "screen" in o and o["screen"]:
            scr = tuple(v / hi for v in c.user_to_device(*o["screen"]))
        HEADS.append(dict(who=who, x=hx / hi, y=hy / hi, r=K.get(who, 46.0) * sc * z, screen=scr))
    except Exception:
        pass


def _person(mark, pid, cam):
    import ctm_big_hands as BH
    s, c, k = _surf()
    c.save(); R.view(c, *cam)
    x, feet, _ = O.MARKS[mark]
    sc = _scale(mark)
    if pid is None:
        o = OC._draw(_who(mark), k, x, feet, sc)
        _log_head(c, _who(mark), o, sc)
        c.restore()
        return [_img(s)]
    p = G.POSES[pid]
    OC._shadow(k, p.get("who", "don"), x, feet, sc)
    with BH.no_hands():
        o = G._rig(p.get("who", "don"), k, x, feet, sc, p)
    if p.get("prop") and not p.get("prop_in_cut"):     # opt-in (22 Dec, OS-C7): the prop is Gemini's, in the cut
        p["prop"](k, o)
    _log_head(c, p.get("who", "don"), o, sc)
    if p.get("who") == "client":                       # review 22 Dec point 4 (opt-in, os32_pocket.ON)
        import os32_pocket as PK
        if PK.ON[0]:
            PK.draw(k, x, feet, sc)
    c.restore()
    return [_img(s), _moved_cut(pid, cam, mark)]


def shot(name, cam_name, cast, day=None):
    if cam_name.startswith("FILE:"):
        return Image.open(os.path.join(GEM, cam_name[5:])).convert("RGBA").resize((W, H))
    cam = O.CAMS[cam_name][0]
    s, c, k = _surf()
    c.save(); R.view(c, *cam); O.room(k, day=day); c.restore()     # day: opt-in (22 Dec, review 7a), default THU
    im = _img(s)
    for m in sorted(cast, key=lambda m: O.MARKS[m[0]][1]):         # further back (feet higher) first
        for lay in person(m[0], m[1], cam, m[2] if len(m) > 2 else None, m[3] if len(m) > 3 else None):
            im.alpha_composite(lay)
    return im


def board(tiles):
    w, h, cap = 270, 480, 54
    cols = 6
    rows = (len(tiles) + cols - 1) // cols
    sh = Image.new("RGB", (w * cols, (h + cap) * rows), "white")
    d = ImageDraw.Draw(sh)
    try:
        f = ImageFont.truetype("DejaVuSans.ttf", 13)
    except OSError:
        f = ImageFont.load_default()
    for i, (lab, cam, note, im) in enumerate(tiles):
        x, y = (i % cols) * w, (i // cols) * (h + cap)
        sh.paste(im.convert("RGB").resize((w, h)), (x, y + cap))
        d.text((x + 4, y + 4), "%s  %s" % (lab, cam if not cam.startswith("FILE:") else "(file)"), fill=(0, 0, 0), font=f)
        d.text((x + 4, y + 22), note[:40], fill=(90, 60, 30), font=f)
    p = os.path.join(OUT, "os32_stop3_board.png")
    sh.save(p)
    return p


if __name__ == "__main__":
    OC._measure(); OC.hands_setup()
    B.install()
    os.makedirs(OUT, exist_ok=True)
    tiles = []
    for i, (name, cam, cast, note) in enumerate(SHOTS):
        im = shot(name, cam, cast)
        im.convert("RGB").save(os.path.join(OUT, "S%02d_%s.png" % (i, name.replace(" ", "_").replace("/", "-"))))
        tiles.append((name, cam, note, im))
    print(board(tiles))
