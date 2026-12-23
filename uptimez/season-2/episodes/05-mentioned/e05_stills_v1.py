"""E05 Mentioned: the first stills of script v1 (23 Dec): 7 the forehead, 8 in love with the 1, 10c "Great lighting.", 10d the robot's frozen recording.
Hall split D and its marks; Don S2 (code rig, Gemini faces of the season plan: 57, 47, 96); the recording is E02's (e02_cctv_v1); lines in the series' bubbles.
  python3 e05_stills_v1.py <out dir>        needs a DITreneris/uptimez checkout (UPTIMEZ_CANON) and E02's folder"""
import json, os, sys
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
AT, ZM = (372, 1050), 1.36      # the frozen screen: the bag and the banknotes
RED = (.80, .10, .14)


def face_on(c, hx, hy, r, n):
    b = json.load(open(os.path.join(CUT, "faces.json")))[str(n)]["box"]; im = cairo.ImageSurface.create_from_png(os.path.join(CUT, "%d.png" % n)); z = 2 * r / b["w"]
    c.save(); c.translate(hx - b["cx"] * z, hy - b["cy"] * z); c.scale(z, z); c.set_source_surface(im, 0, 0); c.paint(); c.restore()


def don(face, x=158, feet=500, s=.60, pose="rest", mark=True, tilt=0.0):
    def layer(k):
        SP.R.contact(k, x, feet, 30 * s / .6); c = k.c; o = GA.don(k, x, feet, s, pose, face, CUT); hx, hy = o["head"]; r = DS.HEAD_R * s; HEAD["at"] = (hx, hy, r)
        c.save(); c.translate(hx, hy + .70 * r); c.scale(1, .42); c.arc(0, 0, .46 * r, 0, 7); c.restore(); c.set_source_rgb(*DS.SKIN); c.fill()     # the rig's own mouth line under the library face
        face_on(c, hx, hy, r, face)
        if mark:                                                    # the stamp: a red frame and the word, pressed a little crooked, following the skull
            c.save(); c.translate(hx, hy - .74 * r); c.rotate(-.05); w, h = 1.10 * r, .27 * r; c.set_source_rgb(*RED); c.set_line_width(.035 * r)
            c.move_to(-w / 2, -h / 2 + .05 * r); c.curve_to(-w / 4, -h / 2 - .02 * r, w / 4, -h / 2 - .02 * r, w / 2, -h / 2 + .05 * r); c.line_to(w / 2, h / 2 + .04 * r); c.curve_to(w / 4, h / 2 - .03 * r, -w / 4, h / 2 - .03 * r, -w / 2, h / 2 + .04 * r); c.close_path(); c.stroke()
            c.select_font_face("Inter", 0, 1); c.set_font_size(.19 * r); e = c.text_extents("MENTIONED"); c.scale(.97 * r / e.width, 1); c.move_to(-e.width / 2 - e.x_bearing, 0.07 * r); c.show_text("MENTIONED"); c.restore()
    return layer


def robot(u=None, look=(-.6, -.3), at=(360, 560), zoom=1.0, pose="rest"):
    """the robot; u: its face screen plays E02's recording at u seconds"""
    pic = None if u is None else CC.cctv(u, BS)
    if pic is not None and zoom > 1: pic[1160:1240, :204] = pic[1160:1240, 204:205] // 2 + pic[1040:1120, :204] // 2      # the frozen close view: no cut-off clock

    def layer(k):
        x, f, s = CU.ROBOT; SP.R.contact(k, x, f, 26 * s / .48); o = GA.robot(k, x, f, s, pose, draw=lambda: rp.dq.rm.robot(k, x, f, s, (0.0, 0, 0, (-8, 0), (8, 0)), "eager", look, 1, badge=False, head_rot=0))
        if pic is None: return
        sx, sy = o["screen"]; r = 50 * s; c = k.c; crop = pic.copy(); a = np.dstack([crop, np.full(crop.shape[:2], 255, np.uint8)]).copy(); im = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_RGB24, 720, 1280)
        c.save(); c.translate(sx, sy); c.save(); c.scale(1, .86); c.arc(0, 0, r * 1.02, 0, 7); c.set_source_rgb(.10, .08, .07); c.fill(); c.arc(0, 0, r * .98, 0, 7); c.restore(); c.clip(); z = 2 * r / 720 * zoom; c.scale(z, z); c.set_source_surface(im, -at[0], -at[1]); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
        c.set_source_rgb(1, .22, .2); c.arc(sx - .50 * r, sy - .55 * r, .055 * r, 0, 7); c.fill(); HEAD["antenna"] = (sx, sy - 74 * s)
    return layer


def bubble(im, line, tip, row="below", dx=0):
    a = np.dstack([im, np.full((H, W), 255, np.uint8)]).copy(); f = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_RGB24, W, H); c = cairo.Context(f); c.scale(2, 2); k = kit.Ctx(c, 0); mono = row == "antenna"; t = line.upper() if mono else line
    rows, size, font, bw, bh = speech._metrics(k, t, mono); x = min(max(tip[0] - bw / 2 + dx, 20), 466 - bw); y = tip[1] + 15 if row == "below" else tip[1] - 14 - bh; speech._paint(k, (x, y, x + bw, y + bh), tip, rows, size, font, mono); f.flush(); return a[..., :3].copy()


def to540(p, cam): return ((p[0] - cam[0]) * cam[2] + 270, (p[1] - cam[1]) * cam[2] + 480)


def stills():
    R = {}
    C1 = (158, 352, 5.4); R["7"] = SP.render(C1, TV, [don(57)])
    R["8"] = SP.render((158, 362, 4.6), TV, [don(47, pose="heart")])
    C2 = (199, 352, 3.55); im = SP.render(C2, TV, [robot(1.5, (-1, 0), (372, 900), 1.0), don(96, x=166)]); hx, hy, r = HEAD["at"]; q = to540((hx, hy + .90 * r), C2); R["10c"] = bubble(im, "Great lighting.", q)
    C3 = (236, 356, 4.2); im = SP.render(C3, TV, [robot(1.6, at=AT, zoom=ZM, pose="shrug")]); q = to540(HEAD["antenna"], C3); R["10d"] = bubble(im, "Recipient: unknown.", q, "antenna")
    R["4"] = found(); R["8b"] = mention(); R["12"] = downstairs()
    return R


def shown(img, tv=TV):
    """the hall TV with another picture on it"""
    keep = SP.ruby_16x9; SP.ruby_16x9 = lambda: img
    return keep


def otto(face=None, cell=0, sticker=False):
    """a body cell of Dr. Otto; face: another library head laid exactly on his own (fitted on head 01, which is the cell's face)"""
    img, al = F.cell(os.path.join(NF, "otto_01-08.jpg"), cell); img, al = img.copy(), al.copy(); al = cv2.erode(al, np.ones((3, 3), np.uint8))          # the sheet's grey rim off
    if face:
        lib = lambda n: cv2.imread(os.path.join(NF, "../otto/%02d.png" % n), -1); h1 = lib(1); best = (-1,); top = img[:330]
        for w in range(230, 330, 2):
            t = cv2.resize(h1, (w, w), interpolation=cv2.INTER_AREA)
            if w >= min(top.shape[:2]): break
            m = (t[..., 3] > 200).astype(np.uint8); v = cv2.matchTemplate(top, t[..., :3], cv2.TM_CCORR_NORMED, mask=cv2.merge([m] * 3)); v[~np.isfinite(v)] = 0; _, q, _, at = cv2.minMaxLoc(v)
            if q > best[0]: best = (q, w, at)
        q, w, (x, y) = best; t = cv2.resize(lib(face), (w, w), interpolation=cv2.INTER_AREA); a = t[..., 3:] / 255.; img[y:y + w, x:x + w] = (t[..., :3] * a + img[y:y + w, x:x + w] * (1 - a)).astype(np.uint8); print("otto head fit %.3f w %d" % (q, w), at)
    if sticker:
        s_ = cairo.ImageSurface(cairo.FORMAT_ARGB32, img.shape[1], img.shape[0]); c = cairo.Context(s_); c.translate(img.shape[1] * .66, 400); c.rotate(.14)      # DRAFT of the season's FIND sticker (D9)
        c.arc(0, 0, 47, 0, 7); c.set_source_rgb(.98, .80, .25); c.fill_preserve(); c.set_source_rgb(.15, .11, .10); c.set_line_width(4.5); c.stroke(); c.arc(0, 0, 40, 0, 7); c.set_source_rgba(1, 1, 1, .7); c.set_line_width(2); c.stroke()
        c.select_font_face("Lilita One"); c.set_font_size(34); e = c.text_extents("FIND"); c.move_to(-e.width / 2 - e.x_bearing, e.height / 2); c.set_source_rgb(.15, .11, .10); c.show_text("FIND"); s_.flush(); img = F.over(img, s_)
    return img, al


def found():
    """4: Don's kind hand on Dr. Otto's shoulder"""
    C = (208, 296, 3.0); tv = (TV[0], TV[1] - 60, TV[2]); layer = [don(82, x=150, mark=False, pose="rest/~palm")]; bare = SP.render(C, tv, []); full = SP.render(C, tv, layer)       # tv: a cheat, just above this closer frame
    hx, hy, r = HEAD["at"]
    im = bare.copy(); img, al = otto(); z = 1.6; F.paste(im, img, al, 872, H + 6 - img.shape[0] * z, z)
    m = (np.abs(full.astype(int) - bare).max(2) > 6).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); im[m > 0] = full[m > 0]
    return bubble(im, "Want to be found?", to540((hx + .35 * r, hy - .86 * r), C), "over", dx=40)


def mention():
    """8b: the hall TV: UPTIMEZ: FIRST MENTION; Don under it, the robot reports"""
    keep = shown(DP.ruby_still("E05"))
    try: C = (163, 243, 2.18); im = SP.render(C, TV, [robot(None, (-1, -.5), pose="point"), don(98, x=88, pose="heart")])
    finally: SP.ruby_16x9 = keep
    return bubble(im, "Mentioned: Don.", to540((236, 308.2), C), "antenna", dx=30)


def downstairs():
    """12: Dr. Otto's surgery, one THUMP later: the first crack, the diploma, his sticker; he looks up"""
    b = cv2.resize(DP.build(DP.STATES[0]), (W, H), interpolation=cv2.INTER_AREA); img, al = otto(17, sticker=True); F.paste(b, img, al, 300, H + 6 - img.shape[0] * 1.5, 1.5); return b


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); R = stills(); print(HEAD)
    for n, f in R.items(): cv2.imwrite(os.path.join(OUT, "e05_%s.png" % n), f)
    cv2.imwrite(os.path.join(OUT, "e05_all.jpg"), np.hstack([cv2.resize(f, (540, 960), interpolation=cv2.INTER_AREA) for f in R.values()]))
