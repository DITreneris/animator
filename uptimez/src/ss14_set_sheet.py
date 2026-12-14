"""Secret Santa v14 (Tomas, /grill-me 14 Dec): the 9:16 set sheet in the canon room. Stills only, no render.

Picks it follows: one pass (room + Christmas + quick fixes); Sofía and Pam stand at the counter (canon COUNTER);
Christmas as a canon switch drawn from Happy Compliance's own pieces (one banner, string lights low on the blind rail,
one tree, SECRET SANTA as the one sign; the paper chain goes); "He won't." as a push-in to a robot + Pam two-shot.

- The room: day1_bp_layers.py, the canon bp_set through its own functions, minus what arrives in later episodes
  (STORYLINE.md: Mom ep 8, 0 FOUND poster ep 8, OUR FIRST CLIENT ep 9, the ARCHIVE shredder ep 9). Episode 5.
- The Christmas pieces are drawn HERE for the sheet (xmas_set.banner / lights / tree, ss_set.santa_sign), not in the
  canon: bp_set changes only after Tomas approves this sheet.
- People are stand-ins at their marks (height from the canon home scales, head a third of the body), not rigs:
  the sheet decides where, the board decides how.
python3 ss14_set_sheet.py OUTDIR"""
import os
import sys
import math
import subprocess
import tempfile
import cairo
import kit
import xmas_set as xs
import ss_set as ss
import ss14_props as sp

POLISH = [True]                  # v14 props after the props audit (ss14_props); False draws props sheet v1

HERE = os.path.dirname(os.path.abspath(__file__))
LAYERS = os.path.join(HERE, "day1_bp_layers.py")
UPTIMEZ_SRC = os.environ.get("UPTIMEZ_SRC", "/home/claude/uptimez/src")
W, H = 540, 960
INK = (0.11, 0.11, 0.13)

# ---------------------------------------------------------------- the canon's numbers (bp_set, read, not changed)
F, MID, FRONT = 400, 458, 500
CX0, CX1, TOP_FRONT, DESK_FEET = 658, 846, 340, 448
GLASS = (650, 166, 206, 148)
CEO_DOOR = (888, 204, 44, 196)
# rig heights at 1.0 (day1_bp_room.H1) x canon home scales (bp_set: SOFIA 0.47 MID, PAM 0.50, DON 0.60 FRONT, ROBOT 0.48)
HT = {"SOFIA": 339 * 0.47, "PAM": 339 * 0.47, "DON": 354 * 0.60, "ROBOT": 371 * 0.48}
COL = {"SOFIA": (0.16, 0.55, 0.55), "PAM": (0.42, 0.27, 0.62), "DON": (0.16, 0.20, 0.36), "ROBOT": (0.92, 0.92, 0.92)}

# ---------------------------------------------------------------- the marks (room units)
# v2 (14 Dec, after the outside set audit, Tomas: "A) isimam, 2) priimu siulyma"): solved again with an 18 px
# frame margin, faces left of x 470, the eye lines of the audit's table; no tree (it arrives in episode 6, where
# it is censored); the robot left of nothing at the door (right of it, heads apart); the payoff robot BEHIND the
# counter, the gifts on the counter in front of it; Don's door plate deliberately out of the wide.
MARK = {
    "SOFIA": (470, 466),          # v3 (14 Dec): left of the coffee corner, so Pam's line at 16 s has a wall on her left
    "PAM": (640, 470),            # one mark all film: the opening, the payoff and the end are one place (the loop)
    "DON_DOOR": (880, 488),       # out of his own door (the door bangs open); Tomas 14 Dec "B": from 910, so his card (pinch, held out) fits
    "ROBOT_DOOR": (1030, 456),     # in after him, right of the door: heads apart, the plate whole between
    "DON": (725, 496),            # he comes to her: shots 4-5
    "ROBOT": (718, 474),          # the payoff: in front of the counter, her gift on the counter beside it (board v1:
                                  # behind the counter the gifts hid its screen on "He won't.")
    "DON_END": (830, 496),          # solved 14 Dec (board v1): the wide clears his door plate, the push-in clears him        # the payoff: by the counter's right end
}
# Drawn widths, measured off v13's rigs in the poses each mark uses (board v2, 14 Dec: the stand-ins' 0.15 x height
# made Don 4 units and the robot 12 units narrower than drawn, and Don's flung card arm was cut at the frame's edge).
EXT = {"SOFIA": (-43, 35), "PAM": (-31, 34), "DON": (-40, 39), "DON_END": (-40, 39), "DON_DOOR": (-73, 63),
       "ROBOT": (-42, 41), "ROBOT_DOOR": (-42, 41)}
EXT_SHOT = {(4, "PAM"): (-30, 57), (3, "ROBOT_DOOR"): (-41, 77)}   # glasses held out; the clipboard held out


def ext(n, num=None):
    return EXT_SHOT.get((num, n), EXT[n])


# Every sign with words on the wall (board v2, 14 Dec: the logo and BEST BOSS were cut at the frame's edge): whole in
# the frame or out of it (G3). Room units (x0, y0, x1, y1), from bp_set's own numbers.
BANNER_ON = [True]           # option B (14 Dec): the banner out of the set
BANNER_STRICT = [True]       # option A: the banner may run off the frame (bunting; its letters do not read at 270 px)


def signs():
    sx, sy, ss_ = SIGN
    out = {"UPTIMEZ FIND screen": (148, 34, 284, 120), "UPTIMEZ INC. logo": (330, 18, 510, 58),
            "BEST BOSS": (796, 96, 852, 138), "banner": (BANNER[0] - 10, BANNER[2] - 12, BANNER[1] + 10, BANNER[2] + 40),
            "SECRET SANTA sign": (sx - 80 * ss_, sy - 50 * ss_, sx + 80 * ss_, sy + 50 * ss_),
            "DON · CEO plate": (PLATE[0], 164, PLATE[1], 196)}
    if not (BANNER_ON[0] and BANNER_STRICT[0]):
        del out["banner"]
    return out


def sign_faults(cam):
    """Names of the signs this camera cuts: part in the frame, part out."""
    cx, cy, z = cam
    hw, hh = W / 2.0 / z, H / 2.0 / z
    fx0, fy0, fx1, fy1 = cx - hw, cy - hh, cx + hw, cy + hh
    cut = []
    for name, (x0, y0, x1, y1) in signs().items():
        whole = fx0 <= x0 and x1 <= fx1 and fy0 <= y0 and y1 <= fy1
        out = x1 <= fx0 or x0 >= fx1 or y1 <= fy0 or y0 >= fy1
        if not (whole or out):
            cut.append(name)
    return cut


BEHIND = set()                    # nobody behind the counter (board v1)
TREE = None                       # Tomas 14 Dec: out of episode 5
GIFTS = ((675, 336, 62, 48, (0.80, 0.16, 0.18), (0.96, 0.78, 0.22), None),            # Pam's, red with gold, between
         (826, 336, 40, 34, (0.20, 0.42, 0.70), (0.97, 0.97, 0.97), (0.95, 0.95, 0.98)))  # her and the robot; Don's behind him
GIFT_S = 0.5                      # ss_set.present at its own size (santa_table's 62 x 48 and 40 x 34), scaled whole
GIFTS_X = (656, 694)
SIGN = (740, 215, 0.38)           # taped on the blinds, above every head; v2: 10 % smaller (audit, cam 5)
BANNER = (620, 860, 42)           # x0, x1, y: high on the wall, over the glass and Don's door
LIGHTS = (652, 856, 168)          # along the blind rail
XMAS_S = 0.46                     # Happy Compliance world -> room (its Sofía ~ 345 tall, ours 159)
PLATE = (878, 942)                # bp_set._ceo_door's plate (x - 10, w + 20)
MARGIN = 18                       # frame px kept clear at the left and right edges


def eye(n):
    k = WHO.get(n, n)
    return MARK[n][1] - HT[k] + HT[k] / 6.0


def _cy(heads, z, kind):
    """The audit's eye lines (1080 x 1920): close-up 550-750, medium 650-850 -> at 540 x 960 the middles 325 and
    375; the floor never runs out (room bottom 540)."""
    target = 325.0 if kind == "CU" else 375.0
    e = sum(eye(h) for h in heads) / len(heads)        # two heights: the line between them
    return min(e + (480.0 - target) / z, 540 - 480.0 / z)


# ---------------------------------------------------------------- the cameras (cx, cy, z); 9:16 needs z >= 1.78
WHO = {"DON_DOOR": "DON", "ROBOT_DOOR": "ROBOT", "DON_END": "DON"}
CAMS = [
    ("1 CU Pam", "0:00, 21, 26, 34, the end (tag drops)", (629, _cy(["PAM"], 5.0, "CU"), 5.0),
     ("PAM",)),
    ("2 Sofia + Pam", "1.3 lipstick, 'On your lips', mirror", (560, _cy(["SOFIA", "PAM"], 1.85, "MED"), 1.85),
     ("SOFIA", "PAM")),
    ("3 Don's door", "8.4 'Secret Santa! HR-approved!' + THUNK", (972, _cy(["DON_DOOR", "ROBOT_DOOR"], 1.85, "MED"), 1.85),
     ("DON_DOOR", "ROBOT_DOOR")),
    ("4 Pam + Don", "11.1 glasses off, 15.5 'what would you like'", (684, _cy(["PAM", "DON"], 2.6, "MED"), 2.6),
     ("PAM", "DON")),
    ("5 CU Don", "17.9 'Sofia.' / 'Or a full-length mirror.'", (732, _cy(["DON"], 4.2, "CU"), 4.2), ("DON",)),
    ("6 CU robot", "26.9 'Personal data detected.' (static)", (983, _cy(["ROBOT_DOOR"], 4.2, "CU"), 4.2), ("ROBOT_DOOR",)),
    ("7 Wide, gifts", "35.3 line-up; 41.2 the last wide", (672, _cy(["ROBOT", "PAM"], 2.6, "MED"), 2.6),
     ("ROBOT", "PAM")),   # board v2: simplified (Tomas 27 Nov rule), Don out by his door
    ("8 Push-in", "37.5 push from 7, stops before 'He won't.'", (685.4, 310.0, 3.2),
     ("ROBOT", "PAM")),
]
USED = {4, 7}   # option A: 2 and 3 dropped (a sign cut at every size); board v2: the reaction shots without text; 1 is v13's CU, 5 6 8 became line shots (set sheet v3)
_EARLY = ("SOFIA", "PAM", "DON_DOOR", "ROBOT_DOOR")
_MID = ("SOFIA", "PAM", "DON", "ROBOT_DOOR")
_LATE = ("SOFIA", "PAM", "ROBOT", "DON_END")
PRESENT = {1: _EARLY + _MID + _LATE, 2: _EARLY, 3: _EARLY, 4: _MID, 5: _MID, 6: _MID, 7: _LATE, 8: _LATE}
GIFTS_IN = {1: True, 7: True, 8: True, 4: False, 5: False}   # the gifts are on the counter from the tag on (late shots)


def layers(cams):
    d = tempfile.mkdtemp(prefix="ss14_")
    args = ["python3", LAYERS, d, str(W), str(H), "1"]
    for cx, cy, z in cams:
        args += [str(cx), str(cy), str(z)]
    subprocess.run(args, check=True, env=dict(os.environ, UPTIMEZ_SRC=UPTIMEZ_SRC), capture_output=True)
    return [(cairo.ImageSurface.create_from_png(os.path.join(d, "back_%d.png" % i)),
             cairo.ImageSurface.create_from_png(os.path.join(d, "desk_%d.png" % i))) for i in range(len(cams))]


def cam(c, cx, cy, z, w=W, h=H):
    c.translate(w / 2.0, h / 2.0); c.scale(z, z); c.translate(-cx, -cy)


def in_xmas(c, x, y, s):
    c.translate(x, y); c.scale(s, s)


def wall_dressing(k):
    c = k.c
    if BANNER_ON[0]:
        c.save(); in_xmas(c, 0, 0, 1)
        (sp.banner if POLISH[0] else xs.banner)(k, BANNER[0], BANNER[1], BANNER[2]); c.restore()
    c.save(); c.translate(LIGHTS[0], LIGHTS[2]); c.scale(XMAS_S, XMAS_S)
    xs.lights(k, 0, (LIGHTS[1] - LIGHTS[0]) / XMAS_S, 0, sag=22); c.restore()
    c.save(); in_xmas(c, SIGN[0], SIGN[1], SIGN[2]); ss.santa_sign(k, 0, 0, -0.05); c.restore()


def tree(k):
    if TREE:
        c = k.c
        c.save(); in_xmas(c, TREE[0], TREE[1], TREE[2]); xs.tree(k, 0, 0, 1.12); c.restore()


def gifts(k):
    c = k.c
    for x, y, w, h, paper, ribbon, stripes in GIFTS:          # scaled whole: the bow keeps its size to the box
        c.save(); c.translate(x, y); c.scale(GIFT_S, GIFT_S)
        (sp.present if POLISH[0] else ss.present)(k, 0, 0, w, h, paper, ribbon, 960, stripes=stripes)
        c.restore()


def stand_in(c, who, x, feet, label=True):
    """A stand-in: height from the canon, head a third of the body, the costume colour, the name."""
    h = HT[who]
    col = COL[who]
    hr = h / 6.0
    c.save()
    c.set_source_rgba(0.506, 0.455, 0.388, 0.35); c.save(); c.translate(x, feet); c.scale(h * 0.22, 5); c.arc(0, 0, 1, 0, 6.2832)
    c.restore(); c.fill()
    bw = h * 0.30
    c.rectangle(x - bw / 2, feet - h + 2 * hr, bw, h - 2 * hr)
    c.set_source_rgba(*col, 0.88); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.6); c.stroke()
    c.arc(x, feet - h + hr, hr, 0, 6.2832)
    c.set_source_rgba(0.98, 0.86, 0.72, 0.95) if who != "ROBOT" else c.set_source_rgba(0.12, 0.14, 0.22, 0.95)
    c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
    if label:
        c.select_font_face("Inter", 0, 1); c.set_font_size(max(7.0, h * 0.075)); e = c.text_extents(who)
        c.move_to(x - e.x_advance / 2, feet - h * 0.45); c.set_source_rgb(1, 1, 1) if who != "ROBOT" else c.set_source_rgb(*INK)
        c.show_text(who)
    c.restore()


def people(c, names, behind=None):
    for n in sorted(names, key=lambda n: MARK[n][1]):
        if behind is None or (n in BEHIND) == behind:
            stand_in(c, WHO.get(n, n), *MARK[n])


def dead_zones(c, w=W, h=H):
    """The series' G3 dead zones (uptimez/CLAUDE.md, at 540 x 960): the title bar (y < 96), the caption band
    (y > 720) and the button rail (x > 470 between y 380 and 860)."""
    c.save(); c.scale(w / 540.0, h / 960.0)
    c.set_source_rgba(0.90, 0.15, 0.15, 0.22)
    c.rectangle(0, 0, 540, 96); c.fill()
    c.rectangle(0, 720, 540, 240); c.fill()
    c.rectangle(470, 380, 70, 340); c.fill()
    c.restore()


def frame(i, lay, zones=True):
    name, _, (cx, cy, z), who = CAMS[i]
    back, desk = lay
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s); k = kit.Ctx(c, 0)
    c.set_source_surface(back, 0, 0); c.paint()
    c.save(); cam(c, cx, cy, z); wall_dressing(k); people(c, who, behind=True); c.restore()
    c.set_source_surface(desk, 0, 0); c.paint()
    c.save(); cam(c, cx, cy, z)
    if any(n in BEHIND for n in who):
        gifts(k)
    tree(k); people(c, who, behind=False); c.restore()
    if zones:
        dead_zones(c)
    return s


def room_plan():
    """The whole room (episode 5) with the Christmas pieces, the marks and every camera's 9:16 box."""
    rw, rh = 1360, 540
    cx, cy, z = 600, 270, 1.0
    d = tempfile.mkdtemp(prefix="ss14r_")
    subprocess.run(["python3", LAYERS, d, str(rw), str(rh), "1", str(cx), str(cy), str(z)], check=True,
                   env=dict(os.environ, UPTIMEZ_SRC=UPTIMEZ_SRC), capture_output=True)
    back = cairo.ImageSurface.create_from_png(os.path.join(d, "back_0.png"))
    desk = cairo.ImageSurface.create_from_png(os.path.join(d, "desk_0.png"))
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, rw, rh)
    c = cairo.Context(s); k = kit.Ctx(c, 0)
    c.set_source_surface(back, 0, 0); c.paint()
    c.save(); cam(c, cx, cy, z, rw, rh); wall_dressing(k)
    for n in BEHIND:
        stand_in(c, WHO.get(n, n), *MARK[n])
    c.restore()
    c.set_source_surface(desk, 0, 0); c.paint()
    c.save(); cam(c, cx, cy, z, rw, rh); tree(k); gifts(k)
    for n in sorted((n for n in MARK if n not in BEHIND), key=lambda n: MARK[n][1]):
        stand_in(c, WHO.get(n, n), *MARK[n])
        c.select_font_face("Inter", 0, 0); c.set_font_size(9); c.set_source_rgb(*INK)
        c.move_to(MARK[n][0] - 22, MARK[n][1] + 14); c.show_text(n.lower())
    cols = [(0.85, 0.2, 0.2), (0.2, 0.45, 0.85), (0.15, 0.6, 0.3), (0.85, 0.5, 0.1),
            (0.6, 0.2, 0.7), (0.1, 0.6, 0.65), (0.3, 0.3, 0.3), (0.8, 0.1, 0.5)]
    for (name, _, (x, y, zz), _), col in zip(CAMS, cols):
        bw, bh = W / zz, H / zz
        c.set_source_rgba(*col, 0.9); c.set_line_width(2.2); c.set_dash([7, 4])
        c.rectangle(x - bw / 2, y - bh / 2, bw, bh); c.stroke()
        c.set_dash([]); c.select_font_face("Inter", 0, 1); c.set_font_size(12)
        c.move_to(x - bw / 2 + 4, y - bh / 2 + 14); c.show_text(name.split()[0])
    c.restore()
    return s


def text(c, s, x, y, size, bold=False, col=INK):
    c.select_font_face("Inter", 0, 1 if bold else 0); c.set_font_size(size); c.set_source_rgb(*col)
    c.move_to(x, y); c.show_text(s)


def sheet(out, frames, plan):
    tw, th = 270, 480
    pad, cols = 24, 4
    plan_w = 2 * pad + cols * (tw + pad) - pad
    ps = (plan_w - 2 * pad) / plan.get_width()
    top = 100
    plan_h = plan.get_height() * ps
    grid_y = top + plan_h + 70
    rows = math.ceil(len(frames) / cols)
    Hs = int(grid_y + rows * (th + 64) + 200)
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, plan_w, Hs)
    c = cairo.Context(s)
    c.set_source_rgb(0.97, 0.96, 0.93); c.paint()
    text(c, "SECRET SANTA v14  ·  THE BLUEPRINT, 9:16  ·  SET SHEET v2", pad, 44, 26, True)
    text(c, "Episode 5's room (no Mom, 0 FOUND, OUR FIRST CLIENT or ARCHIVE shredder: they arrive in 8-9).", pad, 66, 13)
    text(c, "Christmas from Happy Compliance: one banner, lights on the blind rail, SECRET SANTA the one sign. No tree: it arrives in 6.",
         pad, 84, 13)
    c.save(); c.translate(pad, top); c.scale(ps, ps); c.set_source_surface(plan, 0, 0); c.paint(); c.restore()
    text(c, "The room with the marks and every camera's 9:16 box (dashed).  People are stand-ins at canon height.",
         pad, top + plan_h + 22, 13)
    text(c, "THE CAMERAS AT PHONE SIZE (270 px).  Red: Shorts / TikTok overlays (top bar, caption band, buttons).",
         pad, grid_y - 14, 15, True)
    for i, f in enumerate(frames):
        x = pad + (i % cols) * (tw + pad)
        y = grid_y + (i // cols) * (th + 64)
        c.save(); c.translate(x, y); c.scale(tw / W, th / H); c.set_source_surface(f, 0, 0); c.paint(); c.restore()
        c.set_source_rgb(*INK); c.set_line_width(1); c.rectangle(x, y, tw, th); c.stroke()
        text(c, CAMS[i][0], x, y + th + 20, 14, True)
        text(c, CAMS[i][1], x, y + th + 38, 10.5)
    ny = grid_y + rows * (th + 64) + 10
    for j, line in enumerate((
        "v2 after the outside set audit: 18 px margins, faces left of x 470, eye lines CU 325 / medium 375 (of 960), no tree.",
        "The robot follows Don out of his door, right of it (heads apart, plate whole). For the payoff it stands BEHIND the counter,",
        "the two gifts on the counter in front of it (Pam's red, Don's blue). Don's door plate is out of the wide on purpose.",
        "Pick 7: in the last CU Pam lets the barred tag drop out of frame, then the new tag rises (a hand job: the hand sheet first).",
        "8 Push-in: the move from 7 that stops before 'He won't.' (pick 4). Inserts stay on paper. Stand-ins, not rigs:",
        "the CU Pam monitor tangent is checked again with the real Pam rig.  Open: the coffee corner (x 512-580) is not drawn.",
    )):
        text(c, line, pad, ny + 22 * j, 12.5, j == 3)
    s.write_to_png(out)


def main(d):
    os.makedirs(d, exist_ok=True)
    lays = layers([cm[2] for cm in CAMS])
    frames = []
    for i in range(len(CAMS)):
        f = frame(i, lays[i])
        f.write_to_png(os.path.join(d, "ss14_cam%d.png" % (i + 1)))
        frames.append(f)
    plan = room_plan()
    plan.write_to_png(os.path.join(d, "ss14_room_plan.png"))
    sheet(os.path.join(d, "ss14_set_sheet_v2.png"), frames, plan)
    full = cairo.ImageSurface(cairo.FORMAT_RGB24, 4 * W, 2 * H)
    c = cairo.Context(full)
    for i, f in enumerate(frames):
        c.set_source_surface(f, (i % 4) * W, (i // 4) * H); c.paint()
    full.write_to_png(os.path.join(d, "ss14_cams_full_v2.png"))





def check():
    """v2: every listed person whole with MARGIN px clear at both edges, everyone else out; faces under the title bar
    and left of x 470; the sign whole or out; the gifts whole in the payoff shots; Don's plate out of the wide; the
    banner whole in the wide. Prints the faults; exit 1 on any."""
    bad = []
    for name, _, (cx, cy, z), who in CAMS:
        num = int(name.split()[0])
        if num not in USED:
            continue
        hw = W / 2.0 / z
        mg = MARGIN / z
        for n in set(PRESENT[num]):
            x, feet = MARK[n]
            k = WHO.get(n, n)
            lo, hi = ext(n, num)
            inside = cx - hw + mg <= x + lo and x + hi <= cx + hw - mg
            out = x + hi <= cx - hw or x + lo >= cx + hw
            if n in who:
                if not inside:
                    bad.append((name, n, "not whole (margin)"))
                fy = (eye(n) - cy) * z + H / 2
                fr = (x + HT[k] / 6.0 - cx) * z + W / 2
                if fy - HT[k] / 6.0 * z < 96:
                    bad.append((name, n, "head under the title bar"))
                if fr > 470:
                    bad.append((name, n, "face past x 470"))
            elif not out:
                bad.append((name, n, "cut at the edge"))
        things = [("sign", (SIGN[0] - 80 * SIGN[2], SIGN[0] + 80 * SIGN[2]))]
        if num in (7, 8):
            things.append(("gifts", GIFTS_X))
        if num == 7 and cy - H / 2.0 / z < BANNER[2] + 30:          # only where its height is in the frame
            things.append(("banner", (BANNER[0] - 10, BANNER[1] + 10)))
        for what, (x0, x1) in things:
            ins = cx - hw <= x0 and x1 <= cx + hw
            out = x1 <= cx - hw or x0 >= cx + hw
            if not (ins or out):
                bad.append((name, what, "cut at the edge"))
        hh = H / 2.0 / z                                 # the sign up and down: whole or out, never over a head
        sy0, sy1 = SIGN[1] - 50 * SIGN[2], SIGN[1] + 50 * SIGN[2]
        sx_out = SIGN[0] + 80 * SIGN[2] <= cx - hw or SIGN[0] - 80 * SIGN[2] >= cx + hw
        if not sx_out and not ((cy - hh <= sy0 and sy1 <= cy + hh) or sy1 <= cy - hh or sy0 >= cy + hh):
            bad.append((name, "sign", "cut at the top or bottom"))
        for n in who:
            k = WHO.get(n, n)
            top = MARK[n][1] - HT[k]
            if top < sy1 + 4 and abs(MARK[n][0] - SIGN[0]) < 80 * SIGN[2] + HT[k] / 6.0:
                bad.append((name, n, "head over the sign"))
        if num == 7 and not (PLATE[1] <= cx - hw or PLATE[0] >= cx + hw):
            bad.append((name, "Don's plate", "not out of the wide"))
        if num == 3 and not (cx - hw <= PLATE[0] and PLATE[1] <= cx + hw):
            bad.append((name, "Don's plate", "not whole at the door"))
    for name, _, cam, who in CAMS:
        if int(name.split()[0]) in USED:
            for n in sign_faults(cam):
                bad.append((name, n, "sign cut at the frame's edge"))
    for b in bad:
        print("FAULT", *b)
    print("faults:", len(bad))
    return len(bad)


if __name__ == "__main__":
    if sys.argv[1:2] == ["check"]:
        sys.exit(1 if check() else 0)
    main(sys.argv[1] if len(sys.argv) > 1 else "../secret-santa")
