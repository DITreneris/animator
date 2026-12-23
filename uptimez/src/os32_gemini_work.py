"""One Star v32, stage 3: Gemini work frames, prompts and references (assets plan rules 1-6; E16's method,
rv_gemini_work.py, in the canon room by day). One paint per rig pose, on v32's own frame: the room through the shot's
camera pushed in, 2x, the cast at their marks, the pose's arms drawn by the rig with canon hands as the guide (Gemini
is never given a figure without hands). A self-contained prompt names its one work file and its one reference file.

  python3 os32_gemini_work.py OS-D4 [OUTDIR]   ->  <id>_work.png, <id>_prompt.txt, <ref>.png
"""
import os
import sys
import cairo
import kit
from PIL import Image

LIB = "/home/claude/uptimez/the-blueprint/rough_work/pic_hands"
HI = 2

DON_LOOK = ("the bald man with a headset, a navy vest over a white shirt and khaki trousers (a red stain on the "
            "shirt)")
DON_HANDS = ("ordinary male office hands, a little soft: a rounded palm, fingers of four different lengths, a thumb with "
             "one bend, short plain nails, no rings, no wrinkles, no hair. Not a fist-blob, not big and heavy. Each hand "
             "about as wide as his wrist where the wrist is widest; closed solid shapes, no gaps showing the background "
             "through a hand, no claws, no extra fingers. Simple and readable on a phone screen: outline first, few "
             "lines inside.")


PAM_LOOK = ("the woman with a brown bob, round glasses, a purple button cardigan, a green lanyard and beige trousers")
PAM_HANDS = ("practical, capable hands of a woman who cleans and fixes things: slim but strong fingers of four different "
             "lengths, a thumb with one bend, short plain unpainted nails, no rings, no wrinkles. Not elegant, not a "
             "blob. Each hand about as wide as her wrist where the wrist is widest; closed solid shapes, no gaps showing "
             "the background through a hand, no claws, no extra fingers. Simple and readable on a phone screen.")
CLIENT_LOOK = ("the big man with dark hair greying at the temples, stubble, an olive jacket with a brown collar over a "
               "white shirt, a gold watch and dark trousers")
CLIENT_HANDS = ("big, heavy, working man's hands: a broad palm, thick fingers of four different lengths with knuckles, a "
                "thumb with one bend, short nails, a little oil in the creases, no rings; the gold watch stays on his "
                "wrist. Not a fist-blob, not elegant or thin. Closed solid shapes, no gaps showing the background "
                "through a hand, no claws, no extra fingers. Simple and readable on a phone screen.")
LOOKS = {"don": (DON_LOOK, DON_HANDS), "pam": (PAM_LOOK, PAM_HANDS), "client": (CLIENT_LOOK, CLIENT_HANDS)}


def lib_cell(sheet, cell, out, crop=None):
    """one cell of a 4x4 library sheet, as its own reference file"""
    im = Image.open(sheet).convert("RGB")
    if crop:                                           # opt-in: a title band to drop first (Don E: "crop it off")
        im = im.crop((0, crop, im.size[0], im.size[1]))
    w, h = im.size[0] / 4, im.size[1] / 4
    r, c = (cell - 1) // 4, (cell - 1) % 4
    im.crop((int(c * w), int(r * h), int((c + 1) * w), int((r + 1) * h))).save(out)
    return out


POSES = {
    "OS-D4": dict(
        cam=(476, 352, 5.2), who="don", on_top=True, keep="the curl on top of his head, his headset, ", pose=(-120, -100, 120, 100), face="shock", hands=("palm", "palm"),
        ref=("FILE", "don_library_H_panic.png", "don_H6_ref.png"),   # Tomas's panic sheet (21 Dec 16:07), cell 6
        job="palm",
        face_px=(545, 765, 185, 205),                    # measured on the work frame (1080x1920)
        pose_text=("Do NOT move or bend his arms: each hand goes exactly where that arm ends now. Both arms are raised "
                   "with the elbows out to the sides, and both hands lie flat ON the upper sides of his bald head, in "
                   "FRONT of the head (we see the backs of the hands on the head, the fingers spread a little and "
                   "pointing up and in toward the top of his head, the thumbs toward his ears, not covering his eyes, "
                   "his ears' headset or his face). It is the gesture of 'oh no': horror, hands clutching the head. "
                   "Use don_H6_ref.png (the same man clutching his head, from his pose library) only for the hands: "
                   "how the fingers spread over the scalp, their size and skin. Do NOT copy anything else from it: not "
                   "its face, its eyebrows, its open mouth with teeth, its name badge, its line style or its proportions; "
                   "keep everything else from OS-D4_work.png."),
    ),
}


SLEEVES = {"don": ("His white shirt sleeves end above the wrist and the lower part of each forearm is bare skin: keep "
                    "that bare forearm exactly as it is (its length, width and skin colour); do not lengthen the sleeves."),
           "pam": ("Her purple cardigan sleeves end at the wrist: keep them exactly as they are; the hand starts at "
                   "the cuff."),
           "client": ("His olive jacket sleeves end over a white shirt cuff; the gold watch is on one wrist: keep "
                      "sleeves, cuffs and watch exactly as they are; the hand starts at the cuff.")}
PRON = {"don": ("his", "His"), "pam": ("her", "Her"), "client": ("his", "His")}


def _rig(who, k, x, feet, sc, p):
    import don_ps, pam_mf, client_ob
    if who == "don":
        return don_ps.don(k, x, feet, sc, pose=p["pose"], face=p.get("face", "neutral"), hands=p.get("hands"))
    if who == "pam" and p.get("mouth"):                    # opt-in (22 Dec, lip sync): the rig's own talking mouth
        return pam_mf.pam(k, x, feet, sc, pose=p["pose"], face=p.get("face", "neutral"), badge=False,
                          look=p.get("look", (0, 0)), mouth=p["mouth"])
    if who == "pam":
        if "look" in p:                                    # opt-in (22 Dec, review 4: Pam's eyes to his pocket)
            return pam_mf.pam(k, x, feet, sc, pose=p["pose"], face=p.get("face", "neutral"), badge=False, look=p["look"])
        return pam_mf.pam(k, x, feet, sc, pose=p["pose"], face=p.get("face", "neutral"), badge=False)
    if p.get("mouth"):                                     # opt-in (22 Dec, lip sync): the rig's own talking mouth
        return client_ob.client(k, x, feet, sc, pose=p["pose"], face=p.get("face", "plain"), badge=False,
                                look=p.get("look", (0, 0)), mouth=p["mouth"])
    if "look" in p:                                        # opt-in (22 Dec): the Client's eyes
        return client_ob.client(k, x, feet, sc, pose=p["pose"], face=p.get("face", "plain"), badge=False, look=p["look"])
    return client_ob.client(k, x, feet, sc, pose=p["pose"], face=p.get("face", "plain"), badge=False)


def cam_for(p):
    """the shot's solved camera pushed in on the subject's upper body (E16: 'the first shot, pushed in, 2x')"""
    if "cam" in p:
        return p["cam"]
    import os32_cams as OC
    sub = OC.subject(p["mark"])
    x0, x1, top, feet = sub["box"]
    h = feet - top
    z = 960 / (h * p.get("frame_h", 0.80))
    cy = top + h * p.get("frame_h", 0.80) / 2 - h * 0.04
    return (sub["x"] + p.get("dx", 0), cy, z)

def _ball_in_fist(k, o):
    import os32_printout as PO
    hx, hy = max(o["hands"], key=lambda h: -h[1])          # the raised hand (the higher one)
    import os32_siteplan as SP; SP.ball(k.c, hx, hy - 6, 7.5)   # stop 3: the one site-plan prop


def _roll_at_chest(k, o):
    import os32_printout as PO
    hx, hy = max(o["hands"], key=lambda h: h[1])           # the lower hand, at her chest
    c = k.c
    c.save(); c.translate(hx, hy); c.rotate(0.12)
    c.rectangle(-4.5, -30, 9, 44); c.set_source_rgb(*PO.PRINT_BLUE); c.fill_preserve()
    c.set_source_rgb(*kit.INK); c.set_line_width(1.2); c.stroke()
    c.new_path(); c.save(); c.translate(0, -30); c.scale(1, 0.4); c.arc(0, 0, 4.5, 0, 6.3); c.restore()
    c.set_source_rgb(*PO.BACK); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.stroke()
    c.restore()


POSES.update({
    "OS-D6": dict(
        who="don", mark="don", others=["robot"], pose=(-95, 0, 8, 0), face="neutral", hands=("point", "quiet"),
        job="point", ref=("don_gemini/library_v1/don_library_D_basic.png", 6, "don_D6_ref.png"),
        pose_text=("Do NOT move or bend his arms: each hand goes exactly where that arm ends now. The arm on the left "
                   "of the image is held out level toward the small white robot: at its end his hand points ONE straight "
                   "index finger at the robot, the other three fingers curled into the palm and the thumb over them, "
                   "like the hand in the attached don_D6_ref.png (his own pose library: pointing to the side). The "
                   "other hand hangs relaxed beside his thigh, a small gap from his body, the fingers loosely curled. "
                   "Use don_D6_ref.png only for the hands' shape and size; keep everything else from OS-D6_work.png.")),
    "OS-P2": dict(
        who="pam", mark="pam_door", others=["client_stop"], pose=(-8, 0, 22, 18), face="neutral",
        job="point", ref=("pam_gemini/library_v1/pam_library_D_basic.png", 7, "pam_D7_ref.png"), frame_h=0.85,
        pose_text=("Do NOT move or bend her arms: each hand goes exactly where that arm ends now. The arm on the right "
                   "of the image reaches down and out toward the big man's trouser pocket: at its end her hand points "
                   "ONE straight index finger down at his pocket, the other fingers curled, the thumb over them, like "
                   "the hand in the attached pam_D7_ref.png (her own pose library: pointing down). Her other hand "
                   "hangs relaxed at her side, the fingers loosely curled. Use pam_D7_ref.png only for the hands' "
                   "shape and size; keep everything else from OS-P2_work.png.")),
    "OS-C3": dict(cut_r=23, 
        who="client", mark="client", others=[], pose=(-8, 0, 135, 60), face="plain", prop=_ball_in_fist,
        job="fist", ref=("client_gemini/library_v1/client_library_D_basic.png", 4, "client_D4_ref.png"),
        keep="the crumpled paper ball in his raised hand (white paper, blue print, a square marked 3), ",
        pose_text=("Do NOT move or bend his arms: each hand goes exactly where that arm ends now. The arm on the right "
                   "of the image is raised, the elbow bent, the hand beside his head: that hand is a FIST closed round "
                   "the crumpled paper ball, the thick fingers wrapped over it and the thumb across the front, the ball "
                   "showing between his fingers and above them, the same ball, the same size and place. A fist like "
                   "the one in the attached client_D4_ref.png (his own pose library: a fist). His other hand hangs "
                   "relaxed by his thigh, heavy fingers loosely curled. Use client_D4_ref.png only for the hands' shape "
                   "and size; keep everything else from OS-C3_work.png.")),
    "OS-P1": dict(
        who="pam", mark="pam_door", others=["client_stop"], pose=(-40, -130, 22, -115), face="neutral",
        prop=_roll_at_chest, job="palm", ref=("pam_gemini/library_v1/pam_library_G_moods.png", 5, "pam_G5_ref.png"),
        frame_h=0.85, keep="the rolled blue paper at her chest, ",
        pose_text=("Do NOT move or bend her arms: each hand goes exactly where that arm ends now. The arm on the left of "
                   "the image is raised in front of her, the hand at shoulder height: that hand is a firm STOP palm, "
                   "open, the palm toward the viewer, the four fingers together and up, the thumb out to the side, like "
                   "the stop hand in the attached pam_G5_ref.png (her own pose library). Her other hand holds the "
                   "rolled blue paper upright against her chest: the fingers wrapped round the roll, the thumb on the "
                   "near side, the roll the same size and place. Use pam_G5_ref.png only for the stop hand's shape and "
                   "size; keep everything else from OS-P1_work.png.")),
})


def work(pid, outdir, hands=True):
    import os32_set as O
    import os32_cams as OC
    import pt_room as R
    import hands_ps as hp
    import canon_enforce
    p = POSES[pid]
    who = p.get("who", "don")
    mark = p.get("mark", who)
    canon_enforce.job(p["job"])
    OC._measure(); OC.hands_setup()
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540 * HI, 960 * HI)
    c = cairo.Context(s); c.scale(HI, HI)
    k = kit.Ctx(c, 0)
    cam = cam_for(p)
    if "cam" not in p:                                 # frame the whole gesture: the head, every hand and the prop,
        x, feet, _ = O.MARKS[mark]                     # with a margin (a hand off the edge cannot be painted)
        sc = O.MARKS[mark][2] if mark in OC.MARK_SCALE else OC.scale(who, feet)
        ds = cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4)
        o0 = _rig(who, kit.Ctx(cairo.Context(ds), 0), x, feet, sc, p)
        sub = OC.subject(mark)
        hx_, hy_, hr_ = sub["head"]
        xs = [hx_ - hr_ * 1.2, hx_ + hr_ * 1.2] + [h[0] for h in o0["hands"]]
        ys = [hy_ - hr_ * 1.6, feet - (feet - sub["box"][2]) * 0.38] + [h[1] for h in o0["hands"]]
        if "pad_r" in p:                               # opt-in (22 Dec, OS-D7b): a prop held out beside him
            xs.append(max(xs) + p["pad_r"])
        for other in p.get("frame_with", []):
            ob = OC.subject(other)["box"]; xs += [ob[0], ob[1]]
        m = 22
        x0, x1, y0, y1 = min(xs) - m, max(xs) + m, min(ys) - m, max(ys) + m
        z = min(540 / (x1 - x0), 960 / (y1 - y0))
        cam = ((x0 + x1) / 2, min((y0 + y1) / 2, 540 - 480 / z), z)
        p["_cam"] = cam
    c.save(); R.view(c, *cam); O.room(k)
    for other in p.get("others", ["robot"] if who == "don" else []):   # the rest of the shot's cast, at rest
        ox, ofeet, _ = O.MARKS[other]
        ow = other.split("_")[0]
        osc = O.MARKS[other][2] if other in OC.MARK_SCALE else OC.scale(ow, ofeet)
        OC._draw(ow, k, ox, ofeet, osc)
    x, feet, _ = O.MARKS[mark]
    sc = O.MARKS[mark][2] if mark in OC.MARK_SCALE else OC.scale(who, feet)
    OC._shadow(k, who, x, feet, sc)
    if hands:
        o = _rig(who, k, x, feet, sc, p)
        if p.get("prop_first") and p.get("prop"):      # opt-in (batch 2): the prop under the guide hands
            p["prop"](k, o)
        if p.get("on_top"):
            for hx, hy in o["hands"]:                  # the guide hands on top (a head drawn over them): Gemini is
                hp.redraw_at(k, hx, hy)                # never given a hidden hand
    else:                                              # the same frame without the rig's hands: the cut's base
        import ctm_big_hands as BH
        with BH.no_hands():
            o = _rig(who, k, x, feet, sc, p)
    if p.get("prop") and not (hands and p.get("prop_first")):
        p["prop"](k, o)
    c.restore()
    if not hands:
        return s, o
    os.makedirs(outdir, exist_ok=True)
    wp = os.path.join(outdir, "%s_work.png" % pid); s.write_to_png(wp)
    sheet, cell, name = p["ref"][:3]
    if sheet == "FILE":                                  # a cell already cut from a sheet in this folder
        rp = os.path.join(outdir, name)
    else:
        rp = lib_cell(os.path.join(LIB, sheet), cell, os.path.join(outdir, name),
                      p["ref"][3] if len(p["ref"]) > 3 else None)
    look, hands_t = LOOKS[who]
    pr, Pr = PRON[who]
    text = ("Edit the attached image %s_work.png: one frame of a bright day office in a flat paper cut-out cartoon "
            "style. Change ONLY the two hands of %s. %s Keep everything else exactly as it is: the same flat paper "
            "cut-out style, the same thick dark-brown outlines, no shading, the same skin colour as %s face, %s head, "
            "hair, face and expression, %s clothes and sleeves, %severy other figure and object, the wall, the floor, "
            "the framing and the size. No new objects, no text.\n\n%s hands: %s\n\nThe pose: %s Return one picture "
            "the size and framing of %s_work.png.\n"
            % (pid, look, SLEEVES[who], pr, pr, pr, p.get("keep", ""), Pr, hands_t, p["pose_text"], pid))
    tp = os.path.join(outdir, "%s_prompt.txt" % pid)
    open(tp, "w").write(text)
    return wp, rp, tp


SUFFIX = [""]


def cut(pid, gem, outdir):
    """the paint's hands where it changed against the same frame drawn without the rig's hands (ctm_big_hands'
    method), kept only round the rig's hand points; tone matched on what both share"""
    import numpy as np
    from scipy import ndimage
    pp = POSES[pid]; _prop = pp.get("prop")
    if pp.get("prop_in_cut"):                         # opt-in (22 Dec, OS-C7): the base has no prop, so the
        pp["prop"] = None                               # paint's prop is cut out with the hand (one prop, one hold)
    try:
        base_s, o = work(pid, outdir, hands=False)
    finally:
        pp["prop"] = _prop
    W, H = 540 * HI, 960 * HI
    base = np.ndarray((H, base_s.get_stride() // 4, 4), np.uint8, base_s.get_data())[:, :W, :3][..., ::-1].astype(np.int16)
    full = np.asarray(Image.open(os.path.join(outdir, "%s_work.png" % pid)).convert("RGB")).astype(np.int16)
    g = np.asarray(Image.open(gem).convert("RGB").resize((W, H), Image.LANCZOS)).astype(np.float32)
    bg = np.abs(g - full).max(axis=2) < 24
    for ch in range(3):
        gs, ws = g[..., ch][bg], full[..., ch][bg].astype(np.float32)
        a_ = ws.std() / max(1e-3, gs.std()); b_ = ws.mean() - a_ * gs.mean()
        g[..., ch] = np.clip(a_ * g[..., ch] + b_, 0, 255)
    d = np.abs(g.astype(np.int16) - base).max(axis=2)
    gi = g.astype(np.int16)
    skin = (gi[..., 0] > 200) & (gi[..., 1] > 150) & (gi[..., 2] > 110) & (gi[..., 0] - gi[..., 2] > 45)
    near = np.zeros((H, W), bool)
    p = POSES[pid]
    import pt_room as R
    cx, cy, z = p.get("_cam") or cam_for(p)
    for hx, hy in o["hands"]:                          # world -> frame (pt_room.view's matrix), a box round each
        fx = (270 + (hx - cx) * z) * HI; fy = (480 + (hy - cy) * z) * HI
        r = 26 * z * HI / 5.2 * 5.2 / 2.6
        near[max(0, int(fy - r)):int(fy + r), max(0, int(fx - r)):int(fx + r)] = True
    if p.get("face_px"):                               # the face (eyes, brows, mouth) is the rig's: a paint that
        fx0, fy0, frx, fry = p["face_px"]                # changed it must not grow the hands' hull into it
        yy, xx = np.mgrid[0:H, 0:W]
        d = np.where(((xx - fx0) / frx) ** 2 + ((yy - fy0) / fry) ** 2 < 1, 0, d)
    from scipy.spatial import ConvexHull
    from PIL import ImageDraw
    m = np.zeros((H, W), bool)                         # a hand on skin differs only in its ink: take the convex
    for hx, hy in o["hands"]:                          # hull of the changed pixels round each hand point (E16 hull)
        fx = (270 + (hx - cx) * z) * HI; fy = (480 + (hy - cy) * z) * HI
        r = p.get("cut_r", 17) * z * HI           # a pose may widen it (OS-C3: fist above the arm end)
        box = np.zeros((H, W), bool)
        box[max(0, int(fy - r)):int(fy + r), max(0, int(fx - r)):int(fx + r)] = True
        ch = ndimage.binary_opening((d > 40) & box, iterations=1)
        ys, xs = np.nonzero(ch)
        if len(xs) < 50:
            continue
        hull = ConvexHull(np.c_[xs, ys])
        im_ = Image.new("L", (W, H), 0)
        ImageDraw.Draw(im_).polygon([(int(xs[v]), int(ys[v])) for v in hull.vertices], fill=255)
        m |= np.asarray(im_) > 0
    m = ndimage.binary_dilation(m, iterations=3)
    al = ndimage.gaussian_filter(m.astype(np.float32), 0.8)
    rgba = np.dstack([g.astype(np.uint8), (np.clip(al, 0, 1) * 255).astype(np.uint8)])
    out = os.path.join(outdir, "%s_cut%s.png" % (pid, SUFFIX[0]))
    Image.fromarray(rgba, "RGBA").save(out)
    comp = Image.fromarray(base.astype(np.uint8)); comp.paste(Image.fromarray(rgba, "RGBA"), (0, 0), Image.fromarray(rgba, "RGBA"))
    comp.save(os.path.join(outdir, "%s_check%s.png" % (pid, SUFFIX[0])))
    return out, int(m.sum())


if __name__ == "__main__":
    if len(sys.argv) > 3 and sys.argv[2] == "cut":
        print(cut(sys.argv[1], sys.argv[3], os.path.join(os.path.dirname(__file__), "..", "customer-success", "gemini32")))
        sys.exit()
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(__file__), "..", "customer-success", "gemini32")
    print(work(sys.argv[1], out))
