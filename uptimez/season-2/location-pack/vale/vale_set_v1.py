"""Mr. Vale's place, work frames v1 (grill 22 Dec, vale-studio-grill-v1.md): two rooms of one flat, 1080x1920.
Guests are dropped in from the waist up: the table's front hides the cut, so a rest pose needs no hands drawn.

    import vale_set_v1 as V
    img = V.scene("podcast", [("vale", V.VALE), ("g1", cutout)], tv=picture)       # one guest: "solo"; two: "g1", "g2"
    img = V.scene("living", people, tv=picture, stage=6)                            # stage 1 (empty) .. 6 (full)
    V.cam(img, "two" | "vale" | "solo")            # closer framings: build them with close=True (no TV, plain wall for bubbles)
    python3 vale_set_v1.py   -> work/ (plates, people tests, sheet; exits 1 if a face is in a dead zone)

Layers, back to front: room, TV, chairs, people, table (+ what stands on it), microphones.
"""
import math, os, sys
import cairo, cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); S2 = os.path.join(H, "..", "..")
for p in (os.path.join(S2, "split"), os.path.join(S2, "..", "src"), os.path.join(S2, "episodes", "inserts", "word-of-mouth")):
    sys.path.insert(0, p)
import s2_tv
OUT = os.path.join(H, "work")
W, HH = 1080, 1920
INK = (0.16, 0.11, 0.09)
TABLE_Y = 1392                       # the table's back edge: bodies are cut below it
SEAT_H = 530                         # crown to cut line of a seated half figure
MARKS = {"vale": 190, "solo": 660, "g1": 522, "g2": 840}       # centre x; Vale never moves, so his clips fit every film
CAMS = {"wide": (540, 960, 1.0), "two": (440, 1160, 1.23), "vale": (290, 1240, 1.75), "solo": (660, 1240, 1.75)}
FACE = (92, 930, 1190)              # half width, top, bottom of a seated face
RAIL_X, RAIL_Y, CAPTION_Y = 940, (760, 1720), 1440


# ------------------------------------------------------------------ drawing helpers
def surf(img=None):
    b = np.zeros((HH, W, 4), np.uint8) if img is None else cv2.cvtColor(img, cv2.COLOR_BGR2BGRA)
    s = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, W, HH)
    c = cairo.Context(s); c.set_line_join(1); c.set_line_cap(1)
    return b, s, c


def fs(c, col, w=5, ink=INK):
    c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(w); c.stroke()


def rr(c, x, y, w, h, r=14):
    c.new_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()


def glow(c, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0)
    c.set_source(g); c.arc(x, y, r, 0, 7); c.fill()


def over(base, rgba):                # premultiplied BGRA over BGR
    a = rgba[..., 3:4].astype(np.uint16)
    return (rgba[..., :3] + (base.astype(np.uint16) * (255 - a) + 127) // 255).clip(0, 255).astype(np.uint8)


def neon(c, s, x, y, size, col=(1.0, 0.45, 0.62)):
    c.select_font_face("Lilita One"); c.set_font_size(size); e = c.text_extents(s)
    for w, a in ((26, 0.08), (15, 0.16), (7, 0.55)):
        c.move_to(x, y); c.text_path(s); c.set_source_rgba(*col, a); c.set_line_width(w); c.stroke()
    c.move_to(x, y); c.text_path(s); c.set_source_rgb(1, 0.90, 0.94); c.fill()
    return e.x_advance


def mic(c, x, k=1.0):
    """a desk microphone beside the speaker's chin, never over the mouth."""
    y0, top = TABLE_Y + 26, 1262
    c.save(); c.translate(x, y0); c.scale(k, k); c.new_path(); c.arc(0, 0, 40, math.pi, 0); c.close_path(); fs(c, (0.20, 0.20, 0.23)); c.restore()
    for w, col in ((17, INK), (9, (0.36, 0.36, 0.40))):
        c.move_to(x, y0 - 34); c.line_to(x, top + 34); c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
    rr(c, x - 27, top - 52, 54, 88, 27); fs(c, (0.27, 0.27, 0.31))
    for i in range(3):
        c.move_to(x - 19, top - 28 + i * 14); c.line_to(x + 19, top - 28 + i * 14); c.set_source_rgb(0.45, 0.45, 0.50); c.set_line_width(3); c.stroke()
    c.rectangle(x - 28, top + 6, 56, 11); c.set_source_rgb(0.12, 0.62, 0.62); c.fill()


# ------------------------------------------------------------------ the podcast room
def podcast_back(close=False):
    b, s, c = surf(); c.set_source_rgb(0.17, 0.14, 0.22); c.paint()
    for r, yy in enumerate(range(0, 1500, 118)):                                   # acoustic panels, staggered
        for xx in range(-118 if r % 2 else 0, W, 236):
            rr(c, xx + 6, yy + 6, 224, 106, 10); c.set_source_rgb(*((0.215, 0.18, 0.275) if (xx // 118 + r) % 3 else (0.24, 0.20, 0.30))); c.fill()
    if close:
        s.flush(); return b[..., :3].copy()
    # the glass partition: the living room beyond it, small and still
    c.rectangle(962, 150, 118, 1300); c.set_source_rgb(0.44, 0.32, 0.27); c.fill()
    c.rectangle(962, 1010, 118, 440); c.set_source_rgb(0.33, 0.23, 0.20); c.fill()
    glow(c, 1046, 700, 190, (1.0, 0.80, 0.50), 0.75)
    c.move_to(1020, 700); c.line_to(1072, 700); c.line_to(1060, 640); c.line_to(1032, 640); c.close_path(); fs(c, (1.0, 0.86, 0.60), 4)
    c.move_to(1046, 702); c.line_to(1046, 1010); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    c.set_source_rgba(0.75, 0.90, 1, 0.10); c.move_to(975, 150); c.line_to(1035, 150); c.line_to(990, 1450); c.line_to(962, 1450); c.close_path(); c.fill()
    c.rectangle(950, 138, 16, 1320); fs(c, (0.24, 0.24, 0.27), 4)
    # neon title and the ON AIR lamp, between the TV and the heads
    glow(c, 420, 780, 330, (1.0, 0.40, 0.58), 0.18)
    neon(c, "WORD OF MOUTH", 158, 812, 76)
    rr(c, 772, 752, 158, 66, 10); fs(c, (0.86, 0.13, 0.15), 5)
    c.select_font_face("Lilita One"); c.set_font_size(42); e = c.text_extents("ON AIR")
    c.move_to(851 - e.width / 2 - e.x_bearing, 800); c.set_source_rgb(1, 0.95, 0.90); c.show_text("ON AIR")
    s.flush(); return b[..., :3].copy()


def podcast_front(marks):
    b, s, c = surf()
    c.rectangle(-10, TABLE_Y + 46, W + 20, HH); fs(c, (0.30, 0.21, 0.17))
    for x in range(90, W, 180):
        rr(c, x - 78, TABLE_Y + 96, 156, 600, 8); c.set_source_rgb(0.26, 0.18, 0.145); c.fill()
    rr(c, -30, TABLE_Y, W + 60, 56, 20); fs(c, (0.50, 0.35, 0.25))
    mic(c, MARKS["vale"] + 136)                                                         # his; the guests share one
    if "solo" in marks:
        mic(c, MARKS["solo"] - 138)
    if "g1" in marks:
        mic(c, (MARKS["g1"] + MARKS["g2"]) // 2)
    s.flush(); return b


# ------------------------------------------------------------------ the living room, evening; what stands in it by stage
GIFTS = {2: "Otto's candy jar", 3: "Flora's roses", 4: "Benny's bagels and a real table", 5: "a lion lamp from the club", 6: "everything"}


def living_back(stage, close=False):
    b, s, c = surf(); c.set_source_rgb(0.40, 0.29, 0.27); c.paint()
    c.rectangle(0, 1130, W, 400); c.set_source_rgb(0.33, 0.235, 0.215); c.fill()
    c.rectangle(0, 1124, W, 12); c.set_source_rgb(0.24, 0.165, 0.15); c.fill()
    if close:
        glow(c, 950, 850, 420, (1.0, 0.80, 0.48), 0.35); s.flush(); return b[..., :3].copy()
    # left: the glass, the podcast room dark behind it with its neon
    c.rectangle(0, 150, 118, 1300); c.set_source_rgb(0.15, 0.12, 0.20); c.fill()
    glow(c, 30, 760, 170, (1.0, 0.40, 0.58), 0.60)
    c.set_source_rgba(0.75, 0.90, 1, 0.09); c.move_to(30, 150); c.line_to(90, 150); c.line_to(40, 1450); c.line_to(0, 1450); c.close_path(); c.fill()
    c.rectangle(114, 138, 16, 1320); fs(c, (0.24, 0.24, 0.27), 4)
    # right: the evening window
    c.rectangle(962, 170, 140, 800); fs(c, (0.13, 0.15, 0.30), 6)
    for x, y, w in ((975, 560, 46), (1026, 480, 60)):
        c.rectangle(x, y, w, 965 - y); c.set_source_rgb(0.09, 0.10, 0.20); c.fill()
        for i in range(12):
            if (i * 7 + x) % 3:
                c.rectangle(x + 8 + (i % 2) * 20, y + 24 + (i // 2) * 60, 11, 18); c.set_source_rgb(1, 0.82, 0.45); c.fill()
    c.arc(1040, 260, 24, 0, 7); c.set_source_rgb(0.96, 0.93, 0.80); c.fill()
    if stage >= 6:                                                                     # curtain, two frames
        c.move_to(1080, 160); c.line_to(1000, 160); c.curve_to(1022, 420, 990, 700, 1012, 1010); c.line_to(1080, 1010); c.close_path(); fs(c, (0.10, 0.48, 0.49))
        for x, col in ((160, (0.12, 0.55, 0.56)), (300, (0.86, 0.66, 0.30))):
            c.rectangle(x, 745, 112, 88); fs(c, (0.93, 0.89, 0.80)); c.rectangle(x + 17, 761, 78, 56); c.set_source_rgb(*col); c.fill()
    if stage < 5:                                                                      # one bare bulb
        c.move_to(946, 0); c.line_to(946, 752); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
        glow(c, 946, 772, 150, (1.0, 0.86, 0.55), 0.55); c.arc(946, 772, 20, 0, 7); fs(c, (1.0, 0.93, 0.70), 4)
    else:
        glow(c, 958, 850, 260, (1.0, 0.80, 0.48), 0.60)
        c.move_to(958, 890); c.line_to(958, 1420); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke()
        c.move_to(890, 892); c.line_to(1026, 892); c.line_to(1000, 780); c.line_to(916, 780); c.close_path(); fs(c, (1.0, 0.85, 0.55))
    s.flush(); return b[..., :3].copy()


def lion(c, x, y, k):
    c.save(); c.translate(x, y); c.scale(k, k)
    for i in range(12):
        a = i * math.pi / 6; c.arc(33 * math.cos(a), 33 * math.sin(a), 15, 0, 7); fs(c, (0.74, 0.50, 0.16), 3)
    c.arc(0, 0, 34, 0, 7); fs(c, (0.95, 0.76, 0.32), 3)
    c.set_source_rgb(*INK)
    for sx in (-1, 1):
        c.arc(12 * sx, -5, 4, 0, 7); c.fill()
    c.move_to(-7, 8); c.line_to(7, 8); c.line_to(0, 16); c.close_path(); c.fill(); c.restore()


def living_front(stage, marks):
    b, s, c = surf(); T = TABLE_Y
    if stage < 4:                                                                      # moving boxes and a board
        for x, w in ((-20, 380), (364, 352), (720, 390)):
            c.rectangle(x, T + 46, w, 600); fs(c, (0.72, 0.54, 0.36)); c.rectangle(x + w / 2 - 26, T + 46, 52, 600); c.set_source_rgb(0.83, 0.69, 0.50); c.fill()
        c.rectangle(-30, T + 8, W + 60, 40); fs(c, (0.80, 0.66, 0.48))
    else:
        c.rectangle(-10, T + 40, W + 20, HH); fs(c, (0.93, 0.89, 0.82))
        for x in range(60, W, 150):
            c.move_to(x, T + 74); c.curve_to(x + 16, T + 240, x - 16, T + 380, x, HH); c.set_source_rgb(0.84, 0.79, 0.71); c.set_line_width(7); c.stroke()
        rr(c, -30, T, W + 60, 52, 18); fs(c, (0.97, 0.94, 0.88))
        c.rectangle(-30, T + 62, W + 60, 9); c.set_source_rgb(0.12, 0.55, 0.56); c.fill()
    two = "g1" in marks
    xs = (684, 352) if two else (392, 470)                                              # free spots between the seats
    if stage >= 2:                                                                     # candy jar
        x = xs[0] - (0 if two else 10); rr(c, x - 33, T - 62, 66, 84, 14); fs(c, (0.78, 0.88, 0.90))
        for i, col in enumerate(((0.90, 0.25, 0.28), (0.98, 0.78, 0.25), (0.20, 0.62, 0.60), (0.95, 0.55, 0.65), (0.90, 0.25, 0.28), (0.98, 0.78, 0.25))):
            c.arc(x - 18 + (i % 3) * 18, T + 6 - (i // 3) * 19, 9, 0, 7); c.set_source_rgb(*col); c.fill()
        rr(c, x - 37, T - 78, 74, 20, 8); fs(c, (0.86, 0.30, 0.30), 4)
    if stage >= 3:                                                                     # roses, one crooked
        x = xs[1] + (0 if two else 14)
        for dx, dy, bend in ((-22, -112, 0), (2, -132, 0), (30, -92, 22)):
            c.move_to(x, T - 30); c.curve_to(x + dx * .3, T - 70, x + dx, T + dy + 40, x + dx + bend, T + dy); c.set_source_rgb(0.20, 0.45, 0.25); c.set_line_width(6); c.stroke()
            c.arc(x + dx + bend, T + dy, 17, 0, 7); fs(c, (0.86, 0.14, 0.20), 4)
            c.arc(x + dx + bend, T + dy, 7, 0, 5); c.set_source_rgb(0.60, 0.06, 0.12); c.set_line_width(3); c.stroke()
        c.move_to(x - 20, T - 40); c.line_to(x + 20, T - 40); c.line_to(x + 27, T + 22); c.line_to(x - 27, T + 22); c.close_path(); fs(c, (0.62, 0.76, 0.80))
    if stage >= 4:                                                                     # bagels
        x = 940; c.save(); c.translate(x, T + 20); c.scale(1, 0.24); c.arc(0, 0, 92, 0, 7); c.restore(); fs(c, (0.98, 0.98, 0.96))
        for dx, dy in ((-38, 0), (38, 0), (0, -26)):
            c.save(); c.translate(x + dx, T + 2 + dy); c.scale(1, 0.62); c.arc(0, 0, 35, 0, 7); c.restore(); fs(c, (0.86, 0.58, 0.28), 4)
            c.save(); c.translate(x + dx, T + 0 + dy); c.scale(1, 0.55); c.arc(0, 0, 9, 0, 7); c.restore(); fs(c, (0.52, 0.31, 0.14), 3)
    if stage >= 5:                                                                     # the club's gold lion
        lion(c, 66, T - 22, 0.78)
    s.flush(); return b


def chairs(room, marks, stage):
    b, s, c = surf()
    for i, m in enumerate(marks):
        if room == "living" and stage < 4 and m != "vale":
            continue                                                                    # nothing for guests to lean on yet
        x = MARKS[m]; col = (0.12, 0.42, 0.44) if room == "podcast" else (0.12, 0.50, 0.50) if stage >= 4 else (0.66, 0.50, 0.34)
        rr(c, x - 152, 1128, 304, 330, 60); fs(c, col, 6)
    s.flush(); return b


# ------------------------------------------------------------------ people: half figures
def half(rgba, cut):
    """a standing cut-out from the crown to the cut (a share of its height), scaled so every seat has one height."""
    r = rgba[:int(rgba.shape[0] * cut)]
    k = SEAT_H / r.shape[0]
    return cv2.resize(r, (int(r.shape[1] * k), SEAT_H), interpolation=cv2.INTER_AREA)


def seat(base, rgba, mark, tint=None, k=1.0):
    h = int(rgba.shape[0] * k); w = int(rgba.shape[1] * k); r = cv2.resize(rgba, (w, h), interpolation=cv2.INTER_AREA)
    if tint:
        r = r.copy(); r[..., :3] = (r[..., :3] * np.array(tint[::-1])).clip(0, 255).astype(np.uint8)
    x0, y0 = int(MARKS[mark] - w / 2), TABLE_Y + 30 - h
    if y0 < 0:
        raise ValueError("the figure is taller than the frame")
    a0, a1 = max(0, x0), min(W, x0 + w); src = r[:, a0 - x0:a1 - x0]; a = src[..., 3:4] / 255.0
    base[y0:y0 + h, a0:a1] = (src[..., :3] * a + base[y0:y0 + h, a0:a1] * (1 - a)).astype(np.uint8)
    return base


def scene(room, people=(), tv=None, stage=6, marks=None, close=False):
    marks = marks or [m for m, _ in people]
    img = podcast_back(close) if room == "podcast" else living_back(stage, close)
    if tv is not None and not close:
        img = s2_tv.on_plate(img, tv, hang=True)
    img = over(img, chairs(room, marks, stage))
    for m, rgba in people:
        seat(img, rgba, m, tint=(0.97, 0.90, 0.84) if room == "living" else (0.96, 0.94, 0.98))
    return over(img, podcast_front(marks) if room == "podcast" else living_front(stage, marks))


def cam(img, name):
    cx, cy, z = CAMS[name]; w, h = W / z, HH / z
    x = min(max(cx - w / 2, 0), W - w); y = min(max(cy - h / 2, 0), HH - h)
    return cv2.resize(img[int(y):int(y + h), int(x):int(x + w)], (W, HH), interpolation=cv2.INTER_CUBIC)


def faults(marks=None):
    """seated faces and the marks: none in the app's button rail or caption zone, no two faces touching."""
    m = marks or MARKS; hw, t, b = FACE; f = []
    for k, x in m.items():
        if x + hw > RAIL_X and b > RAIL_Y[0]:
            f.append(f"{k}: the face is under the buttons ({x + hw} > {RAIL_X})")
        if x - hw < 0:
            f.append(f"{k}: the face is cut by the frame")
    for a, bb in (("vale", "solo"), ("vale", "g1"), ("g1", "g2")):
        if abs(m[a] - m[bb]) < 2 * hw + 40:
            f.append(f"{a} and {bb}: faces too close")
    if b > CAPTION_Y:
        f.append("faces in the caption zone")
    return f


# ------------------------------------------------------------------ the test cast
def clean(r):
    """drop hair-thin streaks a cut leaves beside the figure."""
    a = cv2.morphologyEx(r[..., 3], cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)); a = cv2.min(cv2.dilate(a, np.ones((3, 3), np.uint8)), r[..., 3])
    x, y, w, h = cv2.boundingRect(a); r = r.copy(); r[..., 3] = a; return r[y:y + h, x:x + w]


def shrink(r, k):
    return cv2.resize(r, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)


def cast():
    import wom_board_v1 as B
    L = os.path.join(S2, "characters", "new_faces_library")
    v2 = lambda f: os.path.join(L, "bodies_v2", f)
    d = dict(vale=half(B.cell(v2("vale_01-08.jpg"), 2, 4, 0), 0.70), otto=half(B.cell(v2("otto_01-08.jpg"), 2, 4, 0), 0.68),
             benny=half(B.cell(v2("benny_01-08.jpg"), 2, 4, 0), 0.74), flora=half(B.cell(os.path.join(L, "bodies", "flora_D_basic24.jpg"), 4, 6, 0), 0.70),
             ruby=half(clean(B.cell_ruby("R11")), 0.60))
    d["flora"] = shrink(d["flora"], 0.93); d["benny"] = shrink(d["benny"], 0.95)
    return d


def card():
    import bld_dentist as D
    p = np.full((720, 1280, 3), (226, 243, 250), np.uint8); b = cv2.cvtColor(p, cv2.COLOR_BGR2BGRA)
    s = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_RGB24, 1280, 720); c = cairo.Context(s)
    c.select_font_face("Lilita One"); c.set_font_size(82); e = c.text_extents("Today's sponsor:")
    c.move_to(640 - e.width / 2, 170); c.set_source_rgb(*INK); c.show_text("Today's sponsor:")
    sg = D.sign_img(); k = 1000 / sg.get_width(); c.translate(140, 270); c.scale(k, k); c.set_source_surface(sg, 0, 0); c.paint(); s.flush()
    return cv2.cvtColor(b, cv2.COLOR_BGRA2BGR)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); P = cast(); C = card()
    ruby_tv = cv2.imread(os.path.join(S2, "location-pack", "dentist", "tv", "tv_ruby_mention.png"))
    blank = np.full((720, 1280, 3), (205, 190, 178), np.uint8)
    F = {
        "P0_podcast_empty": scene("podcast", (), blank, marks=["vale", "g1", "g2"]),
        "P1_podcast_vale": scene("podcast", [("vale", P["vale"])], C),
        "P2_podcast_one_guest": scene("podcast", [("vale", P["vale"]), ("solo", P["otto"])], C),
        "P3_podcast_two_guests": scene("podcast", [("vale", P["vale"]), ("g1", P["flora"]), ("g2", P["benny"])], C),
        "L0_living_stage1_empty": scene("living", (), blank, stage=1, marks=["vale"]),
        "L1_living_stage1": scene("living", [("vale", P["vale"]), ("solo", P["ruby"])], ruby_tv, stage=1),
        "L6_living_stage6_empty": scene("living", (), blank, stage=6, marks=["vale", "g1", "g2"]),
        "L6_living_stage6_two": scene("living", [("vale", P["vale"]), ("g1", P["ruby"]), ("g2", P["flora"])], ruby_tv, stage=6),
    }
    F["P2_close"] = cam(scene("podcast", [("vale", P["vale"]), ("solo", P["otto"])], close=True), "two")
    F["P1_close"] = cam(scene("podcast", [("vale", P["vale"])], close=True), "vale")
    F["L3_living_stage3_one"] = scene("living", [("vale", P["vale"]), ("solo", P["benny"])], ruby_tv, stage=3)
    for n, im in F.items():
        cv2.imwrite(os.path.join(OUT, n + ".png"), im)
    def sheet(names, out):
        t = [np.hstack([cv2.resize(F[n], (405, 720), interpolation=cv2.INTER_AREA), np.full((720, 10, 3), 255, np.uint8)]) for n in names]
        cv2.imwrite(os.path.join(OUT, out), np.hstack(t)[:, :-10])
    sheet(["P0_podcast_empty", "P1_podcast_vale", "P2_podcast_one_guest", "P3_podcast_two_guests", "P2_close"], "sheet_podcast.png")
    sheet(["L0_living_stage1_empty", "L1_living_stage1", "L3_living_stage3_one", "L6_living_stage6_empty", "L6_living_stage6_two"], "sheet_living.png")
    planted = faults(dict(MARKS, g2=900)) and faults(dict(MARKS, g1=300))
    f = faults(); print("marks:", f or "0 faults", "| planted faults caught:", bool(planted)); sys.exit(1 if f or not planted else 0)
