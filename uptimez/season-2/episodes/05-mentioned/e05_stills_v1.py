"""E05 Mentioned: the first stills of script v1 (23 Dec): 7 the forehead, 8 in love with the 1, 10c "Great lighting.", 10d the robot's frozen recording.
Hall split D and its marks; Don S2 (code rig, Gemini faces of the season plan: 57, 47, 96); the recording is E02's (e02_cctv_v1); lines in the series' bubbles.
  python3 e05_stills_v1.py <out dir>        needs a DITreneris/uptimez checkout (UPTIMEZ_CANON) and E02's folder"""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/e2/e05"; S2 = os.path.join(HERE, "..", "..")
sys.argv = [sys.argv[0], "/tmp/e2/sk"]; sys.path[:0] = [os.path.join(HERE, "..", "02-risen"), os.path.join(S2, "characters"), os.path.join(S2, "episodes/04-first-contract"), os.path.join(S2, "location-pack/dentist")]
import e02_sketches_v2 as E
import e02_bag_shot_v1 as BS, e02_cctv_v1 as CC
import cairo, cv2, numpy as np
import don_s2 as DS, gemini_arms_s2 as GA, speech, kit, robot_ps as rp
import e04_frames_v1 as F, dentist_props_on_plate_v1 as DP
NF = os.path.join(S2, "characters/new_faces_library/bodies_v2")
speech.series_look(); SP, CU, W, H = E.SP, E.CU, E.W, E.H; BS.KNEES[0] = BS.GRIP[0] = True
CUT = os.path.join(os.environ.get("UPTIMEZ_CANON", "/home/claude/uptimez"), "the-blueprint/rough_work/pic_hands/don_gemini/library_v2/faces/cut")
TV = SP.LAYOUTS["D"]["tv"]; HEAD = {}
AT, ZM = (360, 1050), 1.62      # the frozen screen: the bag and the banknotes
RED = (.80, .10, .14)


CALM = {75: (-.12, .13), 81: (-.12, .13)}; CALMED = {}


def calm(n, b):
    """the two heavy-lidded faces are painted squeezed: eyes and brows go up, the mouth down, to where his other faces have them (Tomas, 25 Dec); the library file stays as it is"""
    im = cairo.ImageSurface.create_from_png(os.path.join(CUT, "%d.png" % n))
    if n not in CALM: return im
    if n not in CALMED:
        o = cairo.ImageSurface(cairo.FORMAT_ARGB32, im.get_width(), im.get_height()); q = cairo.Context(o); q.set_source_surface(im, 0, 0); q.paint(); o.flush(); a = np.ndarray((o.get_height(), o.get_stride() // 4, 4), np.uint8, o.get_data()); R = b["w"] / 2; sk = np.array([round(v * 255) for v in DS.SKIN][::-1], int); up, dn = CALM[n]
        for y0, y1, x0, x1, d in ((.455, .78, -.45, .52, dn), (-.47, .445, -.72, .74, up)):
            i0, i1, j0, j1 = int(b["cy"] + y0 * R), int(b["cy"] + y1 * R), int(b["cx"] + x0 * R), int(b["cx"] + x1 * R); d = int(round(d * R)); p = a[i0:i1, j0:j1].copy(); m = ((np.abs(p[..., :3].astype(int) - sk).max(2) > 14) & (p[..., 3] > 200)).astype(np.uint8); m = cv2.dilate(m, np.ones((3, 3), np.uint8)) > 0
            w = a[i0:i1, j0:j1]; w[m] = (*sk, 255); w = a[i0 + d:i1 + d, j0:j1]; w[m[:len(w)]] = p[:len(w)][m[:len(w)]]
        o.mark_dirty(); CALMED[n] = o
    return CALMED[n]


def face_on(c, hx, hy, r, n):
    b = json.load(open(os.path.join(CUT, "faces.json")))[str(n)]["box"]; im = calm(n, b); z = 2 * r / b["w"]
    c.save(); c.translate(hx - b["cx"] * z, hy - b["cy"] * z); c.scale(z, z); c.set_source_surface(im, 0, 0); c.paint(); c.restore()


# lips and blinks (rules-lipsync, E02's method: Kokoro's phonemes over the take, the Day One mouth set), measured on the library faces, in head radii
LIPS = {81: (.03, .70, .80, .36), 96: (.04, .69, .86, .46), 99: (.01, .70, .36, .38), 114: (.04, .65, .66, .20)}                              # mouth centre, the old mouth to clear
EYE = {81: (-.36, .39, .09, .30), 96: (-.33, .44, .08, .31), 98: (-.36, .39, .04, .31), 99: (-.365, .39, .11, .31), 114: (-.34, .41, .135, .31), 118: (-.45, .42, .08, .34)}      # two eyes: x, x, y, radius


def speak(k, hx, hy, r, face, code, jaw):
    import iwry_mouths as IM
    c = k.c; x, y, w, h = LIPS[face]; c.save(); c.translate(hx + x * r, hy + y * r); c.save(); c.scale(w / 2 * r, h / 2 * r); c.new_path(); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(*DS.SKIN); c.fill()
    z = .0265 * r; c.scale(z, z * (jaw * (.62 if code in ("A", "O") else 1.0) if code != "M" else 1.0)); IM.mouth(k, 0, 0, code, DS.SKIN, lip_col=None, inner=(.40, .07, .08), erase=(8, 3), seed=11); c.restore()


def shut(c, hx, hy, r, face):
    x0, x1, y, a = EYE[face]
    for x in (x0, x1):
        c.new_path(); c.arc(hx + x * r, hy + y * r, a * r, 0, 7); c.set_source_rgb(*DS.SKIN); c.fill(); c.save(); c.translate(hx + x * r, hy + (y + .02) * r); c.scale(1, .55); c.new_path(); c.arc(0, 0, a * .82 * r, .30, math.pi - .30); c.restore(); c.set_source_rgb(*kit.INK); c.set_line_width(.062 * r); c.set_line_cap(1); c.stroke()


def don(face, x=158, feet=500, s=.60, pose="rest", mark=True, turn=(0, 0), say=None, wink=False, big=1.0):          # big: the stamp's size (the cover only)
    def layer(k):
        SP.R.contact(k, x, feet, 30 * s / .6); c = k.c; o = GA.don(k, x, feet, s, pose, face, CUT, turn); hx, hy = o["head"]; r = DS.HEAD_R * s; HEAD["at"] = (hx, hy, r)
        c.save(); c.translate(hx, hy + .70 * r); c.scale(1, .42); c.arc(0, 0, .46 * r, 0, 7); c.restore(); c.set_source_rgb(*DS.SKIN); c.fill()     # the rig's own mouth line under the library face
        face_on(c, hx, hy, r, face)
        if say and say[0]: speak(k, hx, hy, r, face, *say)
        if wink: shut(c, hx, hy, r, face)
        for j_ in range(int(mark)):                                                    # the stamp: a red frame and the word, pressed a little crooked, following the skull
            c.save(); c.translate(hx + .16 * r * j_, hy - (.74 - .06 * j_) * r); c.rotate(-.05 + .30 * j_); big != 1 and c.scale(big, big); w, h = 1.10 * r, .27 * r; c.set_source_rgb(*RED); c.set_line_width(.035 * r)
            if j_: c.rectangle(-w / 2, -h / 2, w, h); c.set_source_rgb(*DS.SKIN); c.fill(); c.set_source_rgb(*RED)          # the second blow prints over the first
            c.move_to(-w / 2, -h / 2 + .05 * r); c.curve_to(-w / 4, -h / 2 - .02 * r, w / 4, -h / 2 - .02 * r, w / 2, -h / 2 + .05 * r); c.line_to(w / 2, h / 2 + .04 * r); c.curve_to(w / 4, h / 2 - .03 * r, -w / 4, h / 2 - .03 * r, -w / 2, h / 2 + .04 * r); c.close_path(); c.stroke()
            c.select_font_face("Inter", 0, 1); c.set_font_size(.19 * r); e = c.text_extents("MENTIONED"); c.scale(.97 * r / e.width, 1); c.move_to(-e.width / 2 - e.x_bearing, 0.07 * r); c.show_text("MENTIONED"); c.restore()
    return layer


def robot(u=None, look=(-.6, -.3), at=(360, 560), zoom=1.0, pose="rest", back=0):
    """the robot; u: its face screen plays E02's recording at u seconds"""
    pic = None if u is None else CC.cctv(u, BS)
    if pic is not None and zoom > 1: pic[1160:1240, :204] = pic[1160:1240, 204:205] // 2 + pic[1040:1120, :204] // 2      # the frozen close view: no cut-off clock

    def layer(k):
        x, f, s = CU.ROBOT; f -= back; SP.R.contact(k, x, f, 26 * s / .48); o = GA.robot(k, x, f, s, pose, draw=lambda: rp.dq.rm.robot(k, x, f, s, (0.0, 0, 0, (-8, 0), (8, 0)), "eager", look, 1, badge=False, head_rot=0))
        if pic is None: return
        sx, sy = o["screen"]; r = 50 * s; c = k.c; crop = pic.copy(); a = np.dstack([crop, np.full(crop.shape[:2], 255, np.uint8)]).copy(); im = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_RGB24, 720, 1280)
        c.save(); c.translate(sx, sy); c.save(); c.scale(1, .86); c.arc(0, 0, r * 1.02, 0, 7); c.set_source_rgb(.10, .08, .07); c.fill(); c.arc(0, 0, r * .98, 0, 7); c.restore(); c.clip(); z = 2 * r / 720 * zoom; c.scale(z, z); c.set_source_surface(im, -at[0], -at[1]); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
        c.set_source_rgb(1, .22, .2); c.arc(sx - .50 * r, sy - .55 * r, .055 * r, 0, 7); c.fill(); HEAD["antenna"] = (sx, sy - 74 * s)
    return layer


MUTE = [False]                                                       # True: the pictures without their lines (the cold test)


def bubble(im, line, tip, row="below", dx=0):
    if MUTE[0]: return im
    a = np.dstack([im, np.full((H, W), 255, np.uint8)]).copy(); f = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_RGB24, W, H); c = cairo.Context(f); c.scale(2, 2); k = kit.Ctx(c, 0); mono = row == "antenna"; t = line.upper() if mono else line
    rows, size, font, bw, bh = speech._metrics(k, t, mono); x = min(max(tip[0] - bw / 2 + dx, 20), 466 - bw); y = tip[1] + 15 if row == "below" else tip[1] - 14 - bh; speech._paint(k, (x, y, x + bw, y + bh), tip, rows, size, font, mono); f.flush(); return a[..., :3].copy()


def to540(p, cam): return ((p[0] - cam[0]) * cam[2] + 270, (p[1] - cam[1]) * cam[2] + 480)


def stills():
    R = {}
    C1 = (158, 352, 5.4); R["7"] = SP.render(C1, TV, [don(57)])
    R["8"] = SP.render((158, 362, 4.6), TV, [don(47, pose="heart")])
    C2 = (199, 352, 3.55); im = SP.render(C2, TV, [robot(1.5, (-1, 0), (372, 900), 1.0), don(96, x=166)]); hx, hy, r = HEAD["at"]; q = to540((hx, hy + .90 * r), C2); R["10c"] = bubble(im, "Great lighting.", q)
    C3 = (236, 356, 4.2); im = SP.render(C3, TV, [robot(1.6, at=AT, zoom=ZM, pose="shrug")]); q = to540(HEAD["antenna"], C3); R["10d"] = bubble(im, "Recipient: unknown.", q, "antenna")
    R["4"] = found(); R["8b"] = mention(); R["12a"], R["12b"], R["12c"] = downstairs()
    R["1"] = thump(); R["2"] = door(); R["3"] = phone(); R["5"] = sticker(); R["6"] = blank(); R["9"] = looks_down(); R["11"] = again(); R["7a"] = hit(); R["6b"] = blank_cu(); R["8a"] = tap()
    im = SP.render(C2, TV, [robot(None, (-1, 0)), don(96, x=166)]); hx, hy, r = HEAD["at"]; R["10a"] = bubble(im, "Any more?", to540((hx, hy + .90 * r), C2)); R["10b"] = cv2.resize(CC.cctv(1.6, BS), (W, H), interpolation=cv2.INTER_CUBIC)
    return R


def contract(c, x, y, w, h, stamped=False, head=0.0):
    """the contract card: a title, lines, and an empty dashed box where a stamp should be"""
    import s2_contract as K
    c.save(); c.translate(x, y); c.set_source_rgb(*K.FRONT); c.rectangle(0, -head, w, h + head); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.set_line_width(1.3); c.stroke(); u = w / 40
    c.select_font_face("Inter", 0, 1); c.set_font_size(5.6 * u); e = c.text_extents("CONTRACT"); c.move_to(w / 2 - e.width / 2, 9 * u); c.show_text("CONTRACT"); c.set_source_rgb(*K.TEXT); c.set_line_width(1.2 * u)
    for i, l in enumerate((30, 26, 30)): c.move_to(5 * u, (15 + 5 * i) * u); c.line_to((5 + l) * u, (15 + 5 * i) * u); c.stroke()
    c.set_source_rgb(*kit.INK); c.set_line_width(.8 * u); c.set_dash([2 * u, 1.6 * u]); c.rectangle(9 * u, h - 17 * u, 22 * u, 11 * u); c.stroke(); c.set_dash([])
    import s2_guarantee_seal as GS; GS.seal(c, 33.6 * u, 25.6 * u, 5.6 * u, "dentist"); c.restore()          # the season's guarantee: his tooth, FOUND


def mug(c, x, y, s, col, rot=0.0, spill=True):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.set_line_join(1); c.set_line_width(1.6)
    c.arc(9, -8, 4.4, 0, 7); c.set_source_rgb(*kit.INK); c.set_line_width(4.4); c.stroke_preserve(); c.set_source_rgb(*col); c.set_line_width(1.8); c.stroke()
    c.move_to(-8, -17); c.line_to(8, -17); c.line_to(7, 0); c.line_to(-7, 0); c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.set_line_width(1.6); c.stroke()
    if spill:
        for dx, dy, r in ((-3, -25, 2.6), (3, -30, 2.0), (7, -23, 1.5)): c.arc(dx, dy, r, 0, 7); c.set_source_rgb(.36, .20, .10); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.set_line_width(.9); c.stroke()
    c.restore()


def laptop(c, x, y, s, line, n, col=(.86, .12, .14)):
    c.save(); c.translate(x, y); c.scale(s, s); c.set_line_join(1); c.rectangle(-27, -36, 54, 36); c.set_source_rgb(.16, .17, .21); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.set_line_width(1.8); c.stroke(); c.rectangle(-24, -33, 48, 30); c.set_source_rgb(.97, .98, 1); c.fill()
    c.move_to(-27, 0); c.line_to(27, 0); c.line_to(33, 7); c.line_to(-33, 7); c.close_path(); c.set_source_rgb(.55, .58, .64); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.stroke(); c.select_font_face("Inter", 0, 1)
    for t, z, yy, k in ((line, 7.0, -24.5, (.2, .2, .26)), (n, 20, -7, col)): c.set_font_size(z); e = c.text_extents(t); c.move_to(-e.width / 2 - e.x_bearing, yy); c.set_source_rgb(*k); c.show_text(t)
    c.restore()


DESK = 326                                                          # the desk top's middle line in the hall


def behind(cam, tv, back, front):
    return SP.render(cam, tv, front, behind=back)


def pam_at_desk(pose, x=708, face="stare", look=(0, 0)):
    s, f = .62, SP.bs.BACK; b = lambda k: (GA.armless_only(k, "pam", x, f, s, face, look), GA.lay(k, "pam", "none/rest", x, f, s)); return b, (lambda k: GA.lay(k, "pam", pose, x, f, s))


# The house's own mugs (Tomas, 23 Dec: "puodelių rig turim labai daug įvairių"): Don's CEO (on4_props), Mom's #1 MOM (mom_on), the blue one (da_cups). Pam's is the mustard one.
MUGS = (("mom", 699, 33, -.30), ("ceo", 795, 43, .20), ("blue", 821, 27, .36))      # who, x on the desk top (667..845), height at the top of the jump, tilt


def house_mug(k, who, x, y, rot):
    c = k.c; c.save(); c.translate(x, y); c.rotate(rot)
    if who == "ceo": import on4_props as P; P.don_mug(k, 0, 0, .50)
    elif who == "mom": import mom_on as M; c.translate(0, -11.5); M._mug(k, 0, 0, .64)
    else: import da_cups as D; D.mug(k, 0, 0, .74, kind="blue")
    c.restore()


def splash(c, x, y, rot, seed):
    """coffee thrown up out of the mouth: one tongue and its drops"""
    g = np.random.default_rng(seed); c.save(); c.translate(x, y); c.rotate(rot * .6)
    c.move_to(-6, 1); c.curve_to(-7, -6, -4, -8, -3, -13); c.curve_to(-1, -8, 1, -9, 2, -5); c.curve_to(4, -11, 6, -10, 7, -8); c.curve_to(5, -5, 7, -2, 6, 1); c.close_path(); c.set_source_rgb(.42, .24, .12); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.set_line_width(1.1); c.set_line_join(1); c.stroke()
    for dx, dy, r in ((-7, -14, 1.7), (3, -17, 2.1), (9, -13, 1.4)): c.arc(dx + g.uniform(-1, 1), dy, r, 0, 7); c.set_source_rgb(.42, .24, .12); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.set_line_width(1); c.stroke()
    c.restore()


def thump(up=1.0):
    """1: THUMP: every mug on the desk jumps; Pam's does not. The fall and the shatter are Runway's, from this key"""
    C = (756, 296, 2.95); b, a = pam_at_desk("mug/none", 752); TOP = {"ceo": 25, "mom": 23, "blue": 24}
    def jump(k):
        for i, (who, x, h, rot) in enumerate(MUGS):
            c = k.c; y = DESK + 6 - h * up; c.new_path(); c.save(); c.translate(x, DESK + 6); c.scale(1, .28); c.arc(0, 0, 9, 0, 7); c.restore(); c.set_source_rgba(0, 0, 0, .22); c.fill()
            if up > .3: splash(c, x + TOP[who] * math.sin(rot * up), y - TOP[who] * math.cos(rot * up), rot, i)
            house_mug(k, who, x, y, rot * up)
    return behind(C, (TV[0], TV[1] - 200, TV[2]), [b], [a, jump])


SMASH = None
def shards(k):
    """what the Runway take left on Pam's desk (its last frame, cut out), laid at the same place on the desk top"""
    global SMASH
    if SMASH is None:
        q = cv2.imread(os.path.join(HERE, "src_img/mugs_shards_desk.png"), -1).astype(np.uint32); al = q[..., 3:]; q[..., :3] = q[..., :3] * al // 255; b = q.astype(np.uint8).copy(); SMASH = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, b.shape[1], b.shape[0]), b
    if k is None: return
    c = k.c; z = .75 / 2.95; c.save(); c.translate(756 - 270 / 2.95, 296 + (670 * .75 - 480) / 2.95); c.scale(z, z); c.set_source_surface(SMASH[0], 0, 0); c.paint(); c.restore()


def door():
    """2: Dr. Otto in the glass door, both fists up: what is this banging? Don sees a customer"""
    C = (186, 322, 3.3); im = SP.render(C, (TV[0], TV[1] - 200, TV[2]), [don(118, x=226, feet=500, s=.60, mark=False, pose="rest")]); img, al = otto(23, sheet="otto_09-16_A.jpg", cell=7); z = 1.5; F.paste(im, img, al, 372, H + 6 - img.shape[0] * z, z); return im


def phone(up=0, zero=True, face=27, pose=(1, 1, 0)):
    """3: over the phone: FIND finds nobody, and the nobody stands beside it. Don's hand: E04's Gemini take 36a"""
    t = cv2.resize(cv2.imread(os.path.join(HERE, "src_img/don_phone_hand_e04_36a.jpg")), (W, H), interpolation=cv2.INTER_AREA); L = cv2.GaussianBlur(cv2.cvtColor(t, cv2.COLOR_BGR2GRAY), (0, 0), 1.2); n, lab = cv2.connectedComponents((L > 92).astype(np.uint8), connectivity=4); hand = np.zeros((H, W), np.uint8)
    for x, y in ((640, 1800), (640, 1610), (600, 1440), (230, 860), (264, 996), (276, 1104), (290, 1204), (812, 960), (700, 1740)):
        if lab[y, x]: hand |= (lab == lab[y, x]).astype(np.uint8)
    TL, TR, BL = np.float32([(246.6, 436), (684, 380), (356, 1340)]); BR = TR + BL - TL; q = np.int32([TL + (-26, -22), TR + (18, -30), BR + (26, 22), BL + (-18, 30)]); sb, cb = F.surf(); wb, hb = np.hypot(*(TR - TL)), np.hypot(*(BL - TL)); cb.transform(cairo.Matrix((TR[0] - TL[0]) / wb, (TR[1] - TL[1]) / wb, (BL[0] - TL[0]) / hb, (BL[1] - TL[1]) / hb, TL[0], TL[1])); F.U.rr(cb, -27, -27, wb + 54, hb + 54, 62); cb.set_source_rgb(1, 1, 1); cb.fill(); sb.flush(); body = (np.ndarray((H, W, 4), np.uint8, sb.get_data())[..., 3] > 127).astype(np.uint8)
    hand[:, 900:] = 0; hand = cv2.dilate(hand, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (17, 17))); hand = cv2.morphologyEx(hand, cv2.MORPH_CLOSE, np.ones((13, 13), np.uint8)); a = np.maximum(hand, body)
    C = (190, 330, 3.0); im = SP.render(C, (TV[0], TV[1] - 90, TV[2]), []); img, al = act(dusty(*otto(face)), *pose); z = 1.55; F.paste(im, img, al, 800, H + 6 - img.shape[0] * z, z)
    
    t = t.copy(); room = im; im = t
    s, c = F.surf(); w, h = np.hypot(*(TR - TL)), np.hypot(*(BL - TL)); c.transform(cairo.Matrix((TR[0] - TL[0]) / w, (TR[1] - TL[1]) / w, (BL[0] - TL[0]) / h, (BL[1] - TL[1]) / h, TL[0], TL[1])); F.U.rr(c, 8, 8, w - 16, h - 16, 30); c.clip(); F.U.full(c, 3, 3, w - 6, h - 6, lambda c_, h_: find_tooth(c_, h_, zero)); im = F.over(im, s)
    M = np.float32([[.86, 0, up * .12 - 40], [0, .86, up + H * .14]]); im = cv2.warpAffine(im, M, (W, H)); al = cv2.warpAffine(cv2.GaussianBlur((a * 255).astype(np.uint8), (0, 0), 1.2), M, (W, H))[..., None] / 255.; return (im * al + room * (1 - al)).astype(np.uint8)


def find_tooth(c, h, zero=True):
    U = F.U; U._base(c, h); U.status(c); U.txt(c, "FIND", 50, 23, 7.2, U.TXT, True, .5); c.set_source_rgb(*U.LINE); c.rectangle(0, 28, 100, .5); c.fill(); U.card(c, 8, 35, 84, 50, 8)
    p = cv2.imread(os.path.join(S2, "location-pack/dentist/props/poster_tooth.png"), -1); q_ = p.shape; p = p[int(q_[0] * .16):int(q_[0] * .87), int(q_[1] * .105):int(q_[1] * .895)]; p = np.ascontiguousarray(np.dstack([(p[..., :3] * (p[..., 3:] / 255.)).astype(np.uint8), p[..., 3]])); im = cairo.ImageSurface.create_for_data(p, cairo.FORMAT_ARGB32, p.shape[1], p.shape[0]); z = 46 / p.shape[0]
    c.save(); c.translate(50 - p.shape[1] * z / 2, 37); c.scale(z, z); c.set_source_surface(im, 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
    if zero: U.txt(c, "0", 50, 135, 42, U.RED, True, .5); U.txt(c, "RESULTS", 50, 157, 15, U.TXT, True, .5)


def sticker():
    """5: the FIND sticker onto his scrubs, under Don's finger"""
    C = (196, 311, 4.0); tv = (TV[0], TV[1] - 200, TV[2]); bare = SP.render(C, tv, []); full = SP.render(C, tv, [don(76, x=152, mark=False, pose="rest/press")]); im = bare.copy(); img, al = otto(27, sticker=True); z = 1.75; F.paste(im, img, al, 796, H + 6 - img.shape[0] * z, z)
    m = (np.abs(full.astype(int) - bare).max(2) > 6).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); im[m > 0] = full[m > 0]; return im


def blank():
    """6: the robot stamps the contract: THUMP. The page stays blank. MENTIONS 0"""
    C = (696, 318, 2.4); x, f, s = 612, 418, .68; b, a = pam_at_desk("mug/none", 790); rb = lambda k: GA.armless_only(k, "robot", x, f, s, None, (.8, .8), head_rot=.10, head_dx=6)
    def top(k):
        c = k.c; laptop(c, 731, DESK - 1, .80, "MENTIONS", "0"); c.save(); c.translate(680, DESK - 13); c.transform(cairo.Matrix(1, 0, -.30, .60, 0, 0)); contract(c, 0, 0, 34, 42); c.restore()
    return behind(C, (TV[0], TV[1] - 200, TV[2]), [b], [top, lambda k: wood_stamp(k.c, 696, DESK - 15, .55), rb, lambda k: GA.lay(k, "robot", "rest/~point", x, f, s), a])


def tap():
    """8a: Pam's fingertip makes the 1; nobody looks"""
    C = (716, 300, 3.3); x, f, s = 690, SP.bs.BACK, .62; b = lambda k: GA.armless_only(k, "pam", x, f, s, "stare", (.7, .6))
    return behind(C, (TV[0], TV[1] - 200, TV[2]), [b], [lambda k: laptop(k.c, 768, DESK + 2, .92, "MENTIONS", "1", (.10, .62, .38)), lambda k: GA.lay(k, "pam", "mug/press", x, f, s, turn=(0, .34))])


def wood_stamp(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); c.set_line_join(1); c.set_line_width(2.4)
    for pts, col in (([(-18, 5), (18, 5), (18, 0), (-18, 0)], (.80, .10, .14)), ([(-20, 0), (20, 0), (18, -11), (-18, -11)], (.55, .33, .18)), ([(-5, -11), (5, -11), (5, -30), (-5, -30)], (.72, .46, .26))): c.move_to(*pts[0]); [c.line_to(*q) for q in pts[1:]]; c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.stroke()
    c.arc(0, -34, 8, 0, 7); c.set_source_rgb(.72, .46, .26); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.stroke(); c.restore()


def looks_down():
    """9: the robot holds the contract and looks at the empty box"""
    C = (256, 366, 5.0); x, f, s = CU.ROBOT
    def pg(k): contract(k.c, x + 37, f - 60, 29, 37)
    b = lambda k: GA.armless_only(k, "robot", x, f, s, None, (.8, .95), head_rot=.16, head_dx=8); return SP.render(C, (TV[0], TV[1] - 200, TV[2]), [b, pg, lambda k: GA.lay(k, "robot", "rest/sheet", x, f, s)])


def fist(k, X, Y, ang, s):
    """Don's own Gemini fist (signing sheet, the stamp cell), its middle at (X, Y), the forearm coming in along ang"""
    (two, (cx, cf, cs), _) = GA.arms("don", "fist"); a = two[0].copy(); w_ = (a[..., :3].min(2) > 225).astype(np.uint8); w_ = cv2.dilate(w_, np.ones((9, 9), np.uint8)); a[w_ > 0] = 0; fx, fy, R = 137 * 8, 212 * 8, 30 * 8; im = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_ARGB32, a.shape[1], a.shape[0]); z = s / cs; c = k.c
    c.save(); c.translate(X, Y); c.rotate(ang - .278); c.scale(z, z); c.arc(0, 0, R, 0, 7); c.clip(); c.set_source_surface(im, -fx, -fy); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint(); c.restore()


def stamp_hit(face, mark, x=158, feet=500, s=.60, burst=True, tip=(-22, -327), sq=1.0):
    """7a and 11: the stamp hits his forehead; the arm is the rig's sleeve on two bones, the hand Gemini's"""
    def layer(k):
        c = k.c; c.save(); c.translate(x, feet); c.scale(2 - sq, sq); c.translate(-x, -feet); don(face, x=x, feet=feet, s=s, mark=mark, pose="none/rest")(k); c.restore(); P = lambda p: (x + p[0] * s, feet + p[1] * s); d = .24; F0 = (tip[0] - 24 * math.cos(d), tip[1] - 24 * math.sin(d)); S0 = (-40, -238); ln = 52
        vx, vy = F0[0] - S0[0], F0[1] - S0[1]; D = min(math.hypot(vx, vy), 2 * ln - .5); base = math.atan2(vy, vx); q = math.acos(D / (2 * ln)); E0 = (S0[0] + ln * math.cos(base - q), S0[1] + ln * math.sin(base - q)); fa = math.atan2(F0[1] - E0[1], F0[0] - E0[0])
        W0 = (F0[0] - 17 * math.cos(fa), F0[1] - 17 * math.sin(fa)); pts = [P(S0), P(E0), P(W0)]
        for w, col in ((21.5, kit.INK), (17.5, (.98, .985, .96))): c.set_line_width(w * s); c.set_line_cap(1); c.set_line_join(1); c.set_source_rgb(*col); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.stroke()
        T = P(tip); c.save(); c.translate(*T); c.rotate(d - math.pi / 2); wood_stamp(c, 0, -2, .62); c.restore(); X, Y = P(F0); fist(k, X, Y, fa, s)
        if burst:
            c.set_line_cap(1)
            for i in range(7): t = -2.5 + i * .37; c.move_to(T[0] + 15 * math.cos(t) + 3, T[1] - 4 + 13 * math.sin(t)); c.line_to(T[0] + 23 * math.cos(t) + 3, T[1] - 4 + 21 * math.sin(t)); c.set_source_rgb(.90, .16, .14); c.set_line_width(1.7); c.stroke()
    return layer


def whack(face, mark, tip, front=False, lean=0.0, sq=1.0, burst=False, x=158, feet=500, s=.60):
    """7: the whole body in the blow: lean about the feet, squash. front: the stamp is flat on his forehead, seen from behind: the block, then Don's own Gemini fist on its handle"""
    def layer(k):
        c = k.c; c.save(); c.translate(x, feet); c.rotate(lean); c.scale(2 - sq, sq); c.translate(-x, -feet)
        if not front: stamp_hit(face, mark, x, feet, s, burst=False, tip=tip)(k); c.restore(); return
        don(face, x=x, feet=feet, s=s, mark=mark, pose="none/rest")(k); P = lambda p: (x + p[0] * s, feet + p[1] * s); F0 = (tip[0] - 2, tip[1] + 3); S0 = (-40, -238); ln = 52
        vx, vy = F0[0] - S0[0], F0[1] - S0[1]; D = min(math.hypot(vx, vy), 2 * ln - .5); base = math.atan2(vy, vx); q = math.acos(D / (2 * ln)); E0 = (S0[0] + ln * math.cos(base - q), S0[1] + ln * math.sin(base - q)); fa = math.atan2(F0[1] - E0[1], F0[0] - E0[0])
        X, Y = P(tip); c.save(); c.translate(X, Y); c.rotate(-.05); c.scale(s, s); c.set_line_join(1)
        for w, h, y, col in ((55, 21, 2.2, (.80, .10, .14)), (54, 20, 0, (.55, .33, .18)), (44, 11, -.6, (.63, .39, .22))): c.new_path(); F.U.rr(c, -w / 2, -h / 2 + y, w, h, 3); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.set_line_width(2.6 if w > 50 else 1.0); c.stroke()
        c.restore(); W0 = (F0[0] - 17 * math.cos(fa), F0[1] - 17 * math.sin(fa)); pts = [P(S0), P(E0), P(W0)]
        for w, col in ((21.5, kit.INK), (17.5, (.98, .985, .96))): c.set_line_width(w * s); c.set_line_cap(1); c.set_line_join(1); c.set_source_rgb(*col); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.stroke()
        X, Y = P(F0); fist(k, X, Y, fa, s)
        if burst:
            c.set_line_cap(1); X, Y = P(tip)
            for i in range(9): t = -3.0 + i * .36; c.move_to(X + 21 * math.cos(t), Y + 13 * math.sin(t)); c.line_to(X + 30 * math.cos(t), Y + 21 * math.sin(t)); c.set_source_rgb(.90, .16, .14); c.set_line_width(1.9); c.stroke()
        c.restore()
    return layer


def act(o, sx=1.0, sy=1.0, sh=0.0):
    """a painted figure acts with the whole body: squash, stretch and lean about its foot line (sh: how far the top goes, in widths)"""
    img, al = o; h, w = img.shape[:2]; px, py = int(w * .16), int(h * .14); a = al if al.ndim == 2 else al[..., 0]
    im = cv2.copyMakeBorder(img, py, 0, px, px, cv2.BORDER_REPLICATE); a = cv2.copyMakeBorder(a, py, 0, px, px, cv2.BORDER_CONSTANT, value=0); H_, W_ = a.shape; k = sh * w / h; M = np.float32([[sx, -k * sy, W_ / 2 * (1 - sx) + k * sy * H_], [0, sy, H_ * (1 - sy)]])
    a = cv2.warpAffine(a, M, (W_, H_), flags=cv2.INTER_LINEAR); im = cv2.warpAffine(im, M, (W_, H_), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); return im, (a if al.ndim == 2 else np.dstack([a] * al.shape[2]))


def hit(): return SP.render((150, 350, 4.9), (TV[0], TV[1] - 200, TV[2]), [stamp_hit(31, False)])
def again(): return SP.render((150, 350, 4.9), (TV[0], TV[1] - 200, TV[2]), [stamp_hit(104, True)])


def spilt(c):
    """the same coffee and a piece of the CEO mug (the Runway cut-out), seen in the insert too"""
    for g_ in (((10, 790, 92), (92, 762, 58), (150, 800, 40), (70, 862, 48), (178, 838, 13)), ((540, 720, 74), (500, 786, 42), (548, 640, 34), (462, 812, 12))):
        for d, col in ((5, kit.INK), (0, (.42, .27, .16))):
            for x, y, r in g_: c.save(); c.translate(x, y); c.scale(1.25, .8); c.arc(0, 0, r + d, 0, 7); c.restore(); c.set_source_rgb(*col); c.fill()
    shards(None) if SMASH is None else None; b = SMASH[1][38:118, 412:506].copy(); sf = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, b.shape[1], b.shape[0], b.strides[0]) if b.flags["C_CONTIGUOUS"] else None
    c.save(); c.translate(26, 742); c.rotate(-.2); c.scale(1.35, 1.35); c.set_source_surface(sf, 0, 0); c.paint(); c.restore()


def blank_cu(lift=1.0, lines=True):
    """6b: from above: the stamp lifts, the box is still empty"""
    sf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(sf); c.scale(2, 2); k = kit.Ctx(c, 0); c.set_source_rgb(.93, .89, .80); c.paint(); c.set_source_rgb(.88, .83, .73); c.set_line_width(2)
    for i in range(6): c.move_to(0, 90 + i * 170); c.curve_to(180, 80 + i * 170, 360, 104 + i * 170, 540, 88 + i * 170); c.stroke()
    spilt(c)
    c.save(); c.translate(424, 232); c.rotate(.06); laptop(c, 0, 0, 3.1, "MENTIONS", "0"); c.restore()
    c.save(); c.translate(182, 330); c.rotate(-.05); c.set_source_rgba(0, 0, 0, .16); c.rectangle(8, 10, 300, 400); c.fill(); contract(c, 0, 0, 300, 400); u = 7.5; bx, by = 20 * u, 400 - 11.5 * u
    for i in range(12 if lines else 0):
        t = i * math.pi / 6; ex, ey = math.cos(t), math.sin(t); c.move_to(bx + 104 * ex, by + 62 * ey); c.line_to(bx + 126 * ex, by + 78 * ey); c.set_source_rgb(*kit.INK); c.set_line_width(3.4); c.set_line_cap(1); c.stroke()
    c.restore(); dx, dy = 152 * (1 - lift) - 44 * lift, 176 * (1 - lift); c.save(); c.translate(186 + dx, 452 + dy); c.rotate(-.16 * lift); wood_stamp(c, 0, 0, 2.7); c.restore(); c.save(); c.translate(-70 + dx, 392 + dy); c.rotate(-.02); c.scale(3.0, 3.0); c.translate(-46, 147); GA.lay(k, "robot", "none/~point", 0, 0, 1.0); c.restore(); sf.flush()
    return np.ndarray((H, W, 4), np.uint8, sf.get_data())[..., :3].copy()


TURN = -2.15
STAR = {49: 8, 50: 7, 51: 9}


def shown(img, tv=TV):
    """the hall TV with another picture on it"""
    keep = SP.ruby_16x9; SP.ruby_16x9 = lambda: img
    return keep


def otto(face=None, cell=0, sticker=False, sheet="otto_01-08.jpg", wink=False):
    """a body cell of Dr. Otto; face: another library head laid exactly on his own (fitted on head 01, which is the cell's face)"""
    img, al = F.cell(os.path.join(NF, sheet), cell); img, al = img.copy(), al.copy(); al = cv2.erode(al, np.ones((3, 3), np.uint8))          # the sheet's grey rim off
    a1 = al if al.ndim == 2 else al[..., 0]; bg = np.abs(img.astype(int) - (224, 211, 208)).max(2) < 20; o_ = cv2.copyMakeBorder((bg | (a1 < a1.max() * .1)).astype(np.uint8), 1, 1, 1, 1, cv2.BORDER_CONSTANT, value=1); _, lb = cv2.connectedComponents(o_); al[(lb[1:-1, 1:-1] == lb[0, 0]) & bg] = 0
    if face:
        def lib(n):
            if n in STAR:                                      # starstruck: 43's shining eyes on a grin, an open mouth, a small one
                q_ = cv2.imread(os.path.join(NF, "../otto/%02d.png" % STAR[n]), -1); z_ = cv2.resize(cv2.imread(os.path.join(NF, "../otto/43.png"), -1), q_.shape[1::-1]); h_ = q_.shape[0]; b_ = (slice(int(.40 * h_), int(.635 * h_)), slice(int(.16 * h_), int(.84 * h_))); q_[b_] = z_[b_]; return q_
            q_ = cv2.imread(os.path.join(NF, "../otto/%02d.png" % n), -1)
            if wink and n == face: z_ = cv2.imread(os.path.join(NF, "../otto/05.png"), -1); h_ = q_.shape[0]; q_[int(.43 * h_):int(.645 * h_), int(.14 * h_):int(.86 * h_)] = cv2.resize(z_, q_.shape[1::-1])[int(.43 * h_):int(.645 * h_), int(.14 * h_):int(.86 * h_)]      # a blink: face 05's shut eyes, his own mouth
            return q_
        lib_ = lambda n: cv2.imread(os.path.join(NF, "../otto/%02d.png" % n), -1); h1 = lib(1); best = (-1,); top = img[:330]
        for w in range(230, 330, 2):
            t = cv2.resize(h1, (w, w), interpolation=cv2.INTER_AREA)
            if w >= min(top.shape[:2]): break
            m = (t[..., 3] > 200).astype(np.uint8); v = cv2.matchTemplate(top, t[..., :3], cv2.TM_CCORR_NORMED, mask=cv2.merge([m] * 3)); v[~np.isfinite(v)] = 0; _, q, _, at = cv2.minMaxLoc(v)
            if q > best[0]: best = (q, w, at)
        q, w, (x, y) = best; t = cv2.resize(lib(face), (w, w), interpolation=cv2.INTER_AREA); a = t[..., 3:] / 255.; img[y:y + w, x:x + w] = (t[..., :3] * a + img[y:y + w, x:x + w] * (1 - a)).astype(np.uint8); print("otto head fit %.3f w %d" % (q, w), at)
    if sticker:
        s_ = cairo.ImageSurface(cairo.FORMAT_ARGB32, img.shape[1], img.shape[0]); c = cairo.Context(s_); c.translate(img.shape[1] * .43, 327); c.rotate(.14)      # DRAFT of the season's FIND sticker (D9)
        c.arc(5, 8, 47, 0, 7); c.set_source_rgba(.10, .20, .36, .45); c.fill()
        c.arc(0, 0, 47, 0, 7); c.set_source_rgb(.98, .80, .25); c.fill_preserve(); c.set_source_rgb(.15, .11, .10); c.set_line_width(4.5); c.stroke(); c.arc(0, 0, 40, 0, 7); c.set_source_rgba(1, 1, 1, .7); c.set_line_width(2); c.stroke()
        c.select_font_face("Lilita One"); c.set_font_size(34); e = c.text_extents("FIND"); c.move_to(-e.width / 2 - e.x_bearing, e.height / 2 - 5); c.set_source_rgb(.15, .11, .10); c.show_text("FIND"); c.set_source_rgb(.10, .62, .38); c.set_line_width(4); c.set_line_join(1); c.move_to(-24, 24); [c.line_to(*q) for q in ((-9, 24), (-4, 15), (3, 32), (8, 24), (24, 24))]; c.stroke()
        c.new_path(); c.move_to(45, 13); c.line_to(13, 45); c.curve_to(14, 32, 18, 22, 22, 20); c.curve_to(28, 16, 36, 13, 45, 13); c.close_path(); c.set_source_rgb(1, .93, .66); c.fill_preserve(); c.set_source_rgb(.15, .11, .10); c.set_line_width(3.4); c.stroke(); s_.flush(); img = F.over(img, s_)          # the edge peels: it is stuck on, not printed
    return img, al


def chunk(c, x, y, r, seed, lw=5, rot=0.0):
    """a broken piece of the ceiling's plaster: a hard-edged slab, its thick side in shade"""
    g = np.random.default_rng(seed); n = 4 + seed % 2; P = []
    for i in range(n): a = 2 * math.pi * i / n + g.uniform(-.34, .34) + .4 * seed; q = r * g.uniform(.72, 1.22); P.append((q * math.cos(a), q * .74 * math.sin(a)))
    c.save(); c.translate(x, y); c.rotate(rot); d = r * .30; c.set_line_join(1); c.set_source_rgb(.15, .11, .10); c.set_line_width(min(lw, 1.6 + r * .13))
    for i in range(n):
        p, q = P[i], P[(i + 1) % n]
        if p[0] > q[0]: c.new_path(); c.move_to(*p); c.line_to(*q); c.line_to(q[0], q[1] + d); c.line_to(p[0], p[1] + d); c.close_path(); c.set_source_rgb(.70, .68, .64); c.fill_preserve(); c.set_source_rgb(.15, .11, .10); c.stroke()
    c.new_path(); [c.line_to(*p) for p in P]; c.close_path(); c.set_source_rgb(.93, .92, .89); c.fill_preserve(); c.set_source_rgb(.15, .11, .10); c.stroke(); c.restore()


def puff(c, x, y, r, q, seed=0):
    """a small flat cloud of plaster dust, q 0..1: born, spread, gone"""
    if not 0 <= q < 1: return
    g = np.random.default_rng(seed); al = .85 * (1 - q) ** .7
    c.push_group()
    for i in range(9): a = 2 * math.pi * i / 9 + g.uniform(-.2, .2); d = r * (.35 + .9 * q) * g.uniform(.7, 1.1); c.arc(x + d * 1.25 * math.cos(a), y + d * .55 * math.sin(a), r * g.uniform(.28, .46) * (1 - .35 * q), 0, 7); c.set_source_rgb(.90, .88, .84); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(al)


def dusty(img, al):
    """his ceiling stays on Dr. Otto's head: from the surgery to the sticker. Broken slabs, not a cap (the outside review: "an egg")"""
    P = 90; img = cv2.copyMakeBorder(img, P, 0, 0, 0, cv2.BORDER_REPLICATE); al = cv2.copyMakeBorder(al, P, 0, 0, 0, cv2.BORDER_CONSTANT, value=0); h, w = al.shape[:2]; m = al if al.ndim == 2 else al[..., 0]; hi = m.max(); top = int(np.argmax((m > hi * .6).sum(1) > 20)); xs = np.where(m[top + 45] > hi * .6)[0]
    xs = max(np.split(xs, np.where(np.diff(xs) > 3)[0] + 1), key=len); cx, hw = (xs[0] + xs[-1]) / 2, (xs[-1] - xs[0]) / 2; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(s); g = np.random.default_rng(4)
    for i in range(16): u = g.uniform(-.8, .85); c.arc(cx + hw * u, top + 12 + 34 * abs(u) + g.uniform(0, 26), g.uniform(2, 5), 0, 7); c.set_source_rgb(.90, .88, .84); c.fill()          # powder in his hair
    for dx, dy, r, sd, ro in ((.50, 12, 25, 8, .30), (-.42, 8, 24, 3, -.25), (.02, -4, 41, 5, -.10), (.20, -36, 24, 9, .55)): chunk(c, cx + hw * dx, top + dy, r, sd, 4.2, ro)
    s.flush(); a = np.ndarray((h, w, 4), np.uint8, s.get_data())[..., 3]; add = (a / 255. * hi).astype(al.dtype); return F.over(img.copy(), s), np.maximum(al, add if al.ndim == 2 else add[..., None])


def cower(img, al, q=1.0, neck=None):
    """the blow: his head goes down between his shoulders and tilts. The whole head moves over his own body, nothing is redrawn"""
    m = al if al.ndim == 2 else al[..., 0]; hi = m.max(); wd = (m > hi * .6).sum(1); top = int(np.argmax(wd > 20)); cut = top + 288 if neck is None else neck; h, w = m.shape; xs = np.where(m[top + 60] > hi * .6)[0]; cx = float(xs.mean())
    hd = m.copy(); hd[cut:] = 0; body = m.copy(); body[:cut - 40] = 0; hw = (xs[-1] - xs[0]) / 2; hd[cut - 48:, :int(cx - .70 * hw)] = 0; hd[cut - 48:, int(cx + .70 * hw):] = 0; M = cv2.getRotationMatrix2D((cx, cut), 7 * q, 1.0); M[1, 2] += 30 * q; H_ = cv2.warpAffine(img, M, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); A_ = cv2.warpAffine(hd, M, (w, h)); a = (A_.astype(np.float32) / hi)[..., None]
    out = (H_ * a + img * (1 - a)).astype(np.uint8); na = np.maximum(body, A_); return out, (na if al.ndim == 2 else np.dstack([na] * al.shape[2]))


def drill(c, spin=0, loose=False):
    """the drill, its grip at 0,0, the bit up; loose: out of his hand, its handle whole"""
    ink = (.15, .11, .10); c.set_line_join(1); c.set_line_cap(1)
    def part(pts, col): c.new_path(); [c.line_to(*p) for p in pts]; c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(3.2); c.stroke()
    part(((-8, -92), (8, -92), (11, -176), (0, -204), (-11, -176)), (.90, .93, .96)); [(c.move_to(-9.5, y), c.line_to(9.5, y - 13), c.set_line_width(3.4), c.stroke()) for y in range(-98 - 5 * (spin % 4), -176, -20)]
    if loose: part(((-10, 0), (10, 0), (9, 46), (-9, 46)), (.72, .77, .82)); part(((-15, 40), (15, 40), (15, 50), (-15, 50)), (.90, .93, .96))
    part(((-14, 4), (14, 4), (14, -26), (25, -36), (25, -80), (12, -96), (-12, -96), (-25, -80), (-25, -36), (-14, -26)), (.98, .78, .20)); part(((-25, -52), (25, -52), (25, -66), (-25, -66)), (.13, .55, .55)); c.set_source_rgba(1, 1, 1, .8); c.set_line_width(4); c.move_to(-16, -40); c.line_to(-16, -48); c.stroke(); c.set_source_rgb(*ink); c.set_line_width(4)
    for sd in () if loose else (-1, 1):
        for j, r in enumerate((24, 38)): d = 4 * (spin % 2); c.move_to(sd * (r + d), -128 - 8 * j); c.curve_to(sd * (r + d + 9), -146, sd * (r + d + 9), -162, sd * (r + d), -180 + 8 * j); c.stroke()


def drilling(face=None, spin=0):
    """he tries his drill, up: Gemini cell 15's own hand; its syringe becomes the drill (barrel and needle only)"""
    img, al = otto(face, cell=6, sheet="otto_09-16_A.jpg"); P = 60; img = cv2.copyMakeBorder(img, P, 0, P, P, cv2.BORDER_REPLICATE); al = cv2.copyMakeBorder(al, P, 0, P, P, cv2.BORDER_CONSTANT, value=0); h, w = img.shape[0] - P, img.shape[1]; k = DR; hi = al.max()
    a1 = al if al.ndim == 2 else al[..., 0]; bg = (np.abs(img.astype(int) - (224, 211, 208)).max(2) < 17); _, lb = cv2.connectedComponents((bg | (a1 < hi * .1)).astype(np.uint8)); al[(lb == lb[0, 0]) & bg] = 0          # what is left of the sheet's grey
    cut = np.zeros((h + P, w), np.uint8); cv2.fillPoly(cut, [np.int32([k(*p) for p in ((478, 520), (512, 425), (585, 300), (612, 310), (582, 455), (532, 545), (497, 580), (470, 572))])], 1); keep = (cv2.cvtColor(img, cv2.COLOR_BGR2HSV)[..., 0] < 18) & (img[..., 2] > 200) & (img[..., 0] < 190); al[(cut > 0) & ~keep] = 0
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h + P); c = cairo.Context(sf); c.translate(*k(480, 583)); c.rotate(.385); ink = (.15, .11, .10); c.set_line_join(1); c.set_line_cap(1)
    drill(c, spin)
    sf.flush(); a = np.ndarray((h + P, w, 4), np.uint8, sf.get_data())[..., 3]; m = a / 255.
    # his fingers stay in front of the barrel
    fr = np.zeros((h + P, w), np.uint8); cv2.fillPoly(fr, [np.int32([k(*p) for p in ((499, 578), (516, 566), (560, 570), (566, 660), (515, 660), (514, 612), (500, 600))])], 1); src = img.copy(); out = F.over(img.copy(), sf); out[fr > 0] = src[fr > 0]; add = (m * hi).astype(al.dtype); add[fr > 0] = 0; return out, np.maximum(al, add if al.ndim == 2 else add[..., None])


DR = lambda x, y: (x / 2 + 192, y / 2 + 32)          # cell 15's own pixels
SEQ = os.path.join(HERE, "../../../the-big-bang/gemini/blast_seq_src_%02d.jpg"); NEWS = {}; CRACK = {14: 1.0, 11: 1.15, 9: 1.35, 8: 1.55, 6: 1.75}          # his own drill does it, before the blast on the TV
def news(i, say=""):
    """his surgery (no crack) with Ruby's report on the TV: The Big Bang's own blast sequence, picture i (15 quiet .. 0 the blast)"""
    key = (i, say)
    if key not in NEWS:
        sys.path.insert(0, os.path.join(HERE, "../../location-pack/dentist/tv")); import tv_stills_v1 as TS
        import e05_tv_v1 as TV2; f = cv2.imread(SEQ % i)[150:1250, 1060:2464]; w = TS.ruby.shape[1]; rb = TS.ruby.copy()
        if say: m_ = cv2.imread(os.path.join(HERE, "src_img/ruby_paid/mouth_%s.png" % say), -1).astype(np.float32); z_ = w / 1080; m_ = cv2.warpAffine(m_, np.float32([[z_, 0, 120 * z_], [0, z_, -300 * z_]]), (w, 470), flags=cv2.INTER_AREA); rb = (rb * (1 - m_[..., 3:] / 255) + m_[..., :3] * m_[..., 3:] / 255).astype(np.uint8)          # she says her line on his TV too
        pic = TV2.blast(f, rb)
        put, still, n = DP.put, DP.ruby_still, [0]
        def put2(base, rgba, quad):
            n[0] += 1
            if n[0] == 1: m = np.mean(quad, 0); quad = [m + (np.float32(p) - m) * CRACK.get(i, 1.9) + (0, 60) for p in quad]
            put(base, rgba, quad)
        DP.put, DP.ruby_still = put2, lambda ep: pic
        try: NEWS[key] = cv2.resize(DP.build(DP.STATES[0]), (W, H), interpolation=cv2.INTER_AREA)
        finally: DP.put, DP.ruby_still = put, still
    return NEWS[key]


def on_air(im):
    """Don in the hall, on Ruby's show: her half and the red band as in news(), LIVE"""
    sys.path.insert(0, os.path.join(HERE, "../../location-pack/dentist/tv")); import tv_stills_v1 as TS
    pic = TS.bg.copy(); w = TS.ruby.shape[1]; pic[:470, 480:1080] = cv2.resize(im[130:976], (600, 470), interpolation=cv2.INTER_AREA); pic[:470, 14:14 + w] = TS.ruby; cv2.rectangle(pic, (472, -10), (479, 470), (92, 184, 219), -1); pic = TS.band(pic, "PAID MENTION", 470)
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 608); c = cairo.Context(sf); c.rectangle(496, 16, 140, 66); c.set_source_rgb(.78, .06, .15); c.fill(); c.select_font_face("Inter", 0, 1); c.set_font_size(46); e = c.text_extents("LIVE"); c.set_source_rgb(1, 1, 1); c.move_to(566 - e.width / 2 - e.x_bearing, 65); c.show_text("LIVE"); sf.flush(); return F.over(pic, sf)
def surgery(pic, crack):
    """his surgery without him, any picture on the TV, the crack at any size"""
    put, still, n = DP.put, DP.ruby_still, [0]
    def put2(base, rgba, quad):
        n[0] += 1
        if n[0] == 1: m = np.mean(quad, 0); quad = [m + (np.float32(p) - m) * crack + (0, 60) for p in quad]
        put(base, rgba, quad)
    DP.put, DP.ruby_still = put2, lambda ep: pic
    try: return cv2.resize(DP.build(DP.STATES[0]), (W, H), interpolation=cv2.INTER_AREA)
    finally: DP.put, DP.ruby_still = put, still


LOB = {}
def lobby(lit=0):
    """the ground floor: 0: his DENTIST door and the lift; 1-6: the lift's floor lights, close"""
    if not LOB:
        q = cv2.imread(os.path.join(HERE, "../../location-pack/dentist/gemini/27a_lobby_door_glass_lit.jpg")); k = q.shape[1] / 700.
        for n, (x, y, w) in ((0, (128, 400, 512)), (1, (436, 440, 250))): LOB[n] = cv2.resize(q[int(y * k):int((y + w * 16 / 9) * k), int(x * k):int((x + w) * k)], (W, H), interpolation=cv2.INTER_CUBIC)
    if not lit: return LOB[0].copy()
    s, c = F.surf(); c.translate(540, 330); c.rotate(-.055); c.scale(1.9, 1.9); c.rectangle(-226, -56, 452, 112); c.set_source_rgb(.12, .10, .11); c.fill_preserve(); c.set_source_rgb(.15, .11, .10); c.set_line_width(6); c.stroke(); c.select_font_face("Inter", 0, 1); c.set_font_size(62)
    for i in range(1, 7):
        x = -186 + 74.5 * (i - 1); e = c.text_extents(str(i))
        if i == lit: c.rectangle(x - 34, -44, 68, 88); c.set_source_rgb(1, .80, .30); c.fill()
        c.set_source_rgb(*((.12, .10, .11) if i == lit else (.62, .60, .60))); c.move_to(x - e.width / 2 - e.x_bearing, 23); c.show_text(str(i))
    s.flush(); return F.over(LOB[1].copy(), s)


def found():
    """4: Don's kind hand on Dr. Otto's shoulder"""
    C = (208, 296, 3.0); tv = (TV[0], TV[1] - 60, TV[2]); layer = [don(82, x=150, mark=False, pose="rest/~palm")]; bare = SP.render(C, tv, []); full = SP.render(C, tv, layer)       # tv: a cheat, just above this closer frame
    hx, hy, r = HEAD["at"]
    im = bare.copy(); img, al = otto(); z = 1.6; F.paste(im, img, al, 842, H + 6 - img.shape[0] * z, z)
    m = (np.abs(full.astype(int) - bare).max(2) > 6).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); im[m > 0] = full[m > 0]
    return bubble(im, "Want to be found?", to540((hx + .35 * r, hy - .86 * r), C), "over", dx=40)


def mention():
    """8b: the hall TV: UPTIMEZ: FIRST MENTION; Don under it, the robot reports"""
    keep = shown(DP.ruby_still("E05"))
    try: C = (163, 243, 2.18); im = SP.render(C, TV, [robot(None, (-1, -.5), pose="point"), don(98, x=88, pose="heart")])
    finally: SP.ruby_16x9 = keep
    return bubble(im, "Mentioned: Don.", to540((236, 308.2), C), "antenna", dx=30)


def rooms():
    """his surgery at 1080 without him: [the small crack Word of Mouth #1 left, the crack grown]"""
    R = []; put = DP.put; n = [0]
    for crack in (0, 1):
        n[0] = 0
        def put2(base, rgba, quad):
            n[0] += 1
            if n[0] == 1: m = np.mean(quad, 0); quad = [m + (np.float32(p) - m) * (1.9, 2.9)[crack] + (0, 60) for p in quad]      # cold test: 3 of 3 nearly missed it at phone size
            put(base, rgba, quad)
        DP.put = put2; R.append(cv2.resize(DP.build(DP.STATES[0]), (W, H), interpolation=cv2.INTER_AREA)); DP.put = put
    return R


def downstairs():
    """12: Dr. Otto's surgery, one THUMP later: the first crack, the diploma, his sticker; he looks up"""
    R = []; put = DP.put; n = [0]
    for face, crack in ((29, 0), (25, 0), (17, 1)):
        n[0] = 0
        def put2(base, rgba, quad):
            n[0] += 1
            if n[0] == 1: m = np.mean(quad, 0); quad = [m + (np.float32(p) - m) * (1.9, 2.9)[crack] + (0, 60) for p in quad]      # cold test: 3 of 3 nearly missed it at phone size
            if n[0] > 1 or crack: put(base, rgba, quad)                # the first thing DP.build lays is the ceiling crack: it is born with the THUMP
        DP.put = put2; b = cv2.resize(DP.build(DP.STATES[0]), (W, H), interpolation=cv2.INTER_AREA); DP.put = put; img, al = otto(face, sticker=True); F.paste(b, img, al, 300, H + 6 - img.shape[0] * 1.5, 1.5); R.append(b)
    return R


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); R = stills(); print(HEAD)
    for n, f in R.items(): cv2.imwrite(os.path.join(OUT, "e05_%s.png" % n), f)
    cv2.imwrite(os.path.join(OUT, "e05_all.jpg"), np.hstack([cv2.resize(f, (540, 960), interpolation=cv2.INTER_AREA) for f in R.values()]))
