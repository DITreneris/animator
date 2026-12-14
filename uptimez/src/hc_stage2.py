"""Happy Compliance v12, stage 2: the sheets for stop 2 (happy-compliance/happy-compliance-plan-v1.md).

  python3 hc_stage2.py OUTDIR      writes
    hc_plan_v1.png        the top-down plan: set pieces, marks, the camera setups as the width each one sees
    hc_set_sheet_v1.png   the clean room (16:9), the room with its marks, and the 9:16 setups with the cast as black
                          silhouettes of their own xmas rigs on the marks (no hands drawn: the cast is stage 3)
    hc_props_v1.png       the Christmas props: the thing, its black silhouette, in a shot at 540 and at 270 px

Silhouettes, not drawings, on purpose: the cast and their hands come at stage 3 (canon edition 2026-12-13). The
heights are Day One v4's depth scale (day1_bp_room.REF, picked for that film; D6 A for this one), with each xmas rig
measured at scale 1. The robot's height (0.95 of Sofía) is a placeholder that stage 3 settles from the canon.
"""
import math
import sys
import cairo
import numpy as np
import kit
from kit import INK, text
import hc_room
import hc_room as HR
import sofia_xmas as sx
import don_xmas as dx
import pam_xmas3 as px
import santa_robot as sr

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
W, H = 540, 960
PAPER = (0.97, 0.96, 0.93)
RED = (0.78, 0.10, 0.12)

# ------------------------------------------------------------------------------------------- marks and setups
MARKS = {                           # who: (x, feet). Proposed for stop 2 (v1b, after the set audit)
    # v1b: solved as a linear programme over every setup's rules (/tmp/hc/solve.py, kept in hc_layout_solve.py):
    # the best layout has 0.5 room units (about 1 px) of slack. Spacing from the rigs' measured widths (hc_layout_check): in a x2.5 two-shot the right-hand face ends
    # at the rail (x 470) and the left-hand body starts at the 18 px margin, so two faces are at most ~105 apart;
    # and two faces must not overlap on screen (about 65-80 apart, by who)
    "SOFIA": (387.0, 458),            # right of the tree
    "PAM": (487.5, 458),              # right of Sofía, 105 apart; throws from here
    "ROBOT_TREE": (184.3, 458),       # left of the tree: it bars the tree's ornaments (P2)
    "ROBOT_END": (363.7, 458),        # beside the barred tree for "Happy compliance!" (P5), the women gone to Don
    "DON": (591.9, 500),              # in front, left of Pam's desk (desk 660-856)
    "ROBOT_SCAN": (664.4, 458),       # beside Don for the scan and "Violation resolved."
    "DON_DOOR": (905, 404),         # frame 0: Don in his own doorway
}
HR.TREE = (273, 406)                # against the wall between the ficus (to 227) and the logo's left end
HR.CABINET[0] = True                # the FILES cabinet stays on its locked mark (540)
HR.MARKS = {k: v for k, v in MARKS.items()}
HR.DON_DOOR = MARKS["DON_DOOR"]

RIG = {"SOFIA": lambda k, x, f, s: sx.sofia(k, x, f, s), "PAM": lambda k, x, f, s: px.pam(k, x, f, s, mask="up"),
       "DON": lambda k, x, f, s: dx.don(k, x, f, s), "ROBOT": lambda k, x, f, s: sr.robot(k, x, f, s)}
H1 = {}                             # each rig's height at scale 1, measured


def _measure():
    for who, fn in RIG.items():
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1200, 1200)
        k = kit.Ctx(cairo.Context(s), 0)
        fn(k, 600, 1000, 1.0)
        s.flush()
        a = np.frombuffer(s.get_data(), np.uint8).reshape(1200, 1200, 4)[:, :, 3]
        ys, _ = np.where(a > 0)
        H1[who] = 1000 - ys.min()


class _D1:
    """Day One v4's depth scale (day1_bp_room.REF and HORIZON, Tomas 9 Dec), copied by value: importing day1_bp_room
    sets the canon hands up as edition 2026-12-10 (Day One's), and v12 must get its own edition."""
    HORIZON = 37.0
    REF = {"DON": (221, 500), "SOFIA": (221 * 1.02 / 1.12, 500), "PAM": (221 * 1.02 / 1.12, 500), "ROBOT": (148, 500)}


d1 = _D1


EYE_LEVEL = ["SOFIA_UP"]    # stage 3 (Tomas 14 Dec: "A"): Sofía up to Pam's head (PAM_DOWN: option B; None: stage 2)
SOFIA_EYE_K = 150.4 / 139.4 # Pam's head / Sofía's head above the feet on one floor line, measured from the rigs


def height(who, feet):
    """World height on this floor line: Day One v4's REF and horizon. Pam = Sofía, Don x1.10 (D6 A)."""
    if who == "ROBOT":                                   # v11 drew the robot and Don at one scale: 348 / 355
        return 0.98 * height("DON", feet)
    h, y0 = d1.REF[who]
    if EYE_LEVEL[0] == "SOFIA_UP" and who == "SOFIA":    # stage 3: her nurse cap made her top tall, so she was drawn
        h *= SOFIA_EYE_K                                 # small; option A: her head up to Pam's
    if EYE_LEVEL[0] == "PAM_DOWN" and who == "PAM":      # option B: Pam's head down to Sofía's
        h /= SOFIA_EYE_K
    return h * (feet - d1.HORIZON) / (y0 - d1.HORIZON)


def figure(k, who, x, feet, alpha=0.88):
    s = height(who, feet) / H1[who]
    c = k.c
    c.push_group()
    RIG[who](k, x, feet, s)
    pat = c.pop_group()
    c.set_source_rgba(0.08, 0.07, 0.07, 1.0); c.mask(pat)


def cast(*names):
    out = []
    for n in names:
        who = n.split("_")[0]
        x, f = MARKS[n]
        out.append(lambda k, who=who, x=x, f=f: figure(k, who, x, f))
    return out


# a setup: name, size, (cx, cy), beats, cast on screen (marks), what the frame must hold
SETUPS = [
    ("S1", "x2.5", (868, 300), "frame 0, the 0:01 joke, 'Sorry...'", ("DON_DOOR",), "Don in his doorway, the bauble on the garland at his head"),
    ("S2", "x1.5", (393.0, 383), "the party, 'Eww.' (the one real wide)", ("SOFIA", "PAM"), "the tree, the women and the bunting; the logo out"),
    ("S3", "x2.5", (445.3, 360), "'Eww.', 'Get him.', the handoff, the mask", ("SOFIA", "PAM"), "the two women; the tree out"),
    ("S4", "x2.5", (545.8, 364), "'Nice balls.' (Pam's reaction in frame), the thumb", ("PAM", "DON"), "Don looks left past Pam to Sofía"),
    ("S5", "x2.5", (645.4, 360), "the scan, the tick, 'Violation resolved.'", ("DON", "ROBOT_SCAN"), "the robot and Don, the tick between them"),
    ("S6a", "x2.5", (236.5, 360), "the tree barred, ornament by ornament (P2)", ("ROBOT_TREE",), "the robot left of the tree; the tree whole"),
    ("S6b", "x3.5", (367.5, 343), "Sofía's two baubles barred (P3): the robot's arm in from the left", ("SOFIA",), "the robot at its tree mark, out of frame; only its arm comes in"),
    ("S7", "x2.5", (545.8, 364), "'Merry Christmas, Don.', the throw, the hit (P4)", ("PAM", "DON"), "Pam and Don in one frame: cause and effect"),
    ("S8", "x2.5", (330.3, 360), "'Happy compliance!' (P5); the bar leaves for the door", ("ROBOT_END",), "the barred tree and the robot; the women have gone to Don"),
]
PROPS_IN = {"S1": ("BAUBLE",), "S2": ("TREE", "BUNTING"), "S6a": ("TREE",), "S8": ("TREE",)}
TREE_DRESSING = ("S6b",)            # the tree carries no beat in these: set dressing, may be cut by the frame
PRESENT = {                         # who is on the set at that beat (the others are elsewhere or not yet in)
    "S1": ("DON_DOOR", "SOFIA", "PAM"), "S2": ("SOFIA", "PAM"), "S3": ("SOFIA", "PAM"),
    "S4": ("SOFIA", "PAM", "DON"), "S5": ("SOFIA", "PAM", "DON", "ROBOT_SCAN"),
    "S6a": ("SOFIA", "PAM", "DON", "ROBOT_TREE"), "S6b": ("SOFIA", "PAM", "DON", "ROBOT_TREE"),
    "S7": ("SOFIA", "PAM", "DON"), "S8": ("ROBOT_END",),
}
ZOOM = {"x1.5": 1.5, "x2.5": 2.5, "x3.5": 3.5}


def frame(setup, censored=(), door_barred=False, app=True, guides=True, extra=()):
    name, size, (cx, cy), beats, who, holds = setup
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    c.set_source_rgb(1, 1, 1); c.paint()
    k = kit.Ctx(c, 0)
    c.save(); HR.view(c, cx, cy, ZOOM[size])
    HR.room(k, censored=censored, door_barred=door_barred, front=cast(*who) + list(extra))
    c.restore()
    if guides:
        c.set_source_rgba(*RED, 0.9); c.set_line_width(1.5)
        c.move_to(0, 720); c.line_to(W, 720); c.stroke()
        c.rectangle(470, 380, 69, 480); c.stroke()
    if app:
        mock_app(c)
    return s


def mock_app(c):
    """A plain mock of the apps' controls (TikTok, Reels, Shorts together): top bar, the rail, the caption block."""
    c.set_source_rgba(0, 0, 0, 0.18); c.rectangle(0, 0, W, 96); c.fill()
    c.set_source_rgba(1, 1, 1, 0.75)
    for i in range(5):
        c.arc(505, 420 + i * 86, 17, 0, 2 * math.pi); c.fill()
    c.set_source_rgba(0, 0, 0, 0.22); c.rectangle(0, 760, 470, 200); c.fill()
    c.set_source_rgba(1, 1, 1, 0.8)
    for i, w in enumerate((220, 330, 260)):
        c.rectangle(24, 790 + i * 28, w, 12); c.fill()


def paste(dst, src, x, y, w=None):
    if w is not None and w != src.get_width():
        f = w / src.get_width()
        dst.save(); dst.translate(x, y); dst.scale(f, f); dst.set_source_surface(src, 0, 0)
        dst.get_source().set_filter(cairo.FILTER_GOOD); dst.paint(); dst.restore()
    else:
        dst.set_source_surface(src, x, y); dst.paint()


def label(c, s, x, y, size=18, col=INK, bold=True, left=True):
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size); c.set_source_rgb(*col)
    if not left:
        e = c.text_extents(s); x -= e.width / 2
    c.move_to(x, y); c.show_text(s)


# ------------------------------------------------------------------------------------------- the set sheet
def set_sheet(path):
    cols = 5
    fw, fh = 324, 576                           # each 9:16 frame at 324 x 576 on the sheet
    gap = 70
    rows = (len(SETUPS) + cols - 1) // cols
    sheet = cairo.ImageSurface(cairo.FORMAT_ARGB32, 2000, 110 + 1080 + 40 + rows * (fh + 140) + 20)
    c = cairo.Context(sheet)
    c.set_source_rgb(*PAPER); c.paint()
    label(c, "HAPPY COMPLIANCE v12 · SET SHEET v2 · the Blueprint office, episode 6 state, Christmas", 40, 52, 30)
    label(c, "Proposed for stop 2. Black shapes are the cast's own xmas rigs on their marks (no hands: stage 3). "
             "Red: y 720 and the button rail. Grey: a mock of the app's controls.", 40, 84, 17, bold=False)
    wide = HR.still("/tmp/_hc_wide.png", 1920, 1080, front=cast("SOFIA", "PAM", "DON"), marks=True)
    paste(c, wide, 40, 110)
    c.set_source_rgb(*INK); c.set_line_width(2); c.rectangle(40, 110, 1920, 1080); c.stroke()
    pal = [(0.10, 0.35, 0.75), (0.10, 0.55, 0.30), (0.75, 0.40, 0.05), (0.55, 0.15, 0.55)]
    for i, st in enumerate(SETUPS):
        name, size, (cx, cy), *_ = st
        z = ZOOM[size]
        x0, x1 = cx - 270 / z, cx + 270 / z
        y0, y1 = cy - 480 / z, cy + 480 / z
        f = 2.0
        c.set_source_rgba(*pal[i % 4], 0.85)
        c.set_line_width(3)
        c.rectangle(40 + x0 * f, 110 + max(0, y0) * f, (x1 - x0) * f, (min(540, y1) - max(0, y0)) * f); c.stroke()
        label(c, name, 40 + x0 * f + 6, 110 + max(0, y0) * f + 22 + (i % 3) * 22, 18, pal[i % 4])
    y = 110 + 1080 + 40
    for i, st in enumerate(SETUPS):
        r, col = divmod(i, cols)
        x = 40 + col * (fw + gap)
        yy = y + r * (fh + 140)
        fr = frame(st, censored=range(8) if st[0] in ("S8", "S6b") else ())
        fr.write_to_png(f"{OUT}/hc_setup_{st[0]}.png")
        paste(c, fr, x, yy + 52, fw)
        c.set_source_rgb(*INK); c.set_line_width(1.5); c.rectangle(x, yy + 52, fw, fh); c.stroke()
        label(c, f"{st[0]}  {st[1]}", x, yy + 20, 18)
        label(c, st[3][:52], x, yy + 42, 13, bold=False)
        label(c, st[5][:52], x, yy + 52 + fh + 22, 13, bold=False)
    sheet.write_to_png(path)


# ------------------------------------------------------------------------------------------- the plan
def plan(path):
    W2, H2 = 2000, 1250
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2)
    c = cairo.Context(s)
    c.set_source_rgb(*PAPER); c.paint()
    label(c, "HAPPY COMPLIANCE v12 · TOP-DOWN PLAN v2 · seen from above, the back wall at the top", 40, 52, 30)
    label(c, "x in the room's units (0-960). Depth: the wall, Pam's desk (back 418), the room (mid 458), the front (500). "
             "Each setup is drawn as the width it sees at that depth.", 40, 84, 17, bold=False)
    X = lambda x: 120 + (x + 40) * 1.75
    Y = {"wall": 150, "back": 330, "mid": 520, "front": 700}
    for nm, yy in Y.items():
        c.set_source_rgba(0.6, 0.55, 0.5, 0.5); c.set_line_width(1); c.move_to(X(-40), yy); c.line_to(X(1000), yy); c.stroke()
        label(c, {"wall": "WALL (F 400)", "back": "BACK 418 · Pam's desk", "mid": "MID 458 · the room",
                  "front": "FRONT 500 · Don"}[nm], 20, yy - 8, 14, bold=False)
    c.set_source_rgb(0.35, 0.30, 0.26); c.set_line_width(8); c.move_to(X(-40), Y["wall"]); c.line_to(X(1000), Y["wall"]); c.stroke()
    def box(x0, x1, y0, y1, name, col=(0.80, 0.76, 0.70)):
        c.set_source_rgb(*col); c.rectangle(X(x0), y0, X(x1) - X(x0), y1 - y0); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(2); c.stroke()
        label(c, name, (X(x0) + X(x1)) / 2, (y0 + y1) / 2 + 6, 15, left=False)
    box(18, 134, 120, 180, "FRONT DOOR")
    box(160, 216, 150, 220, "ficus", (0.62, 0.75, 0.62))
    box(230, 316, 150, 240, "TREE", (0.55, 0.78, 0.55))
    box(650, 856, 120, 180, "OFFICE GLASS")
    box(660, 860, 260, 330, "PAM'S DESK")
    box(888, 932, 110, 190, "CEO DOOR", (0.85, 0.72, 0.50))
    box(540, 597, 150, 210, "FILES cabinet", (0.80, 0.80, 0.84))
    label(c, "logo + bunting on the wall (330-500)", X(300), 112, 14, bold=False)
    label(c, "garland + red bauble on the CEO door's head", X(700), 100, 14, bold=False)
    yrow = {"458": Y["mid"], "500": Y["front"], "404": Y["wall"] + 40, "440": Y["mid"] - 70}
    for n, (x, f) in MARKS.items():
        yy = yrow[str(f)]
        c.set_source_rgb(*RED); c.arc(X(x), yy, 12, 0, 2 * math.pi); c.fill()
        dy = 34 + (36 if n in ("ROBOT_END",) else 0)
        label(c, n.replace("_", " "), X(x), yy + dy, 15, RED, left=False)
        label(c, f"x {x}", X(x), yy + dy + 18, 13, RED, bold=False, left=False)
    # Don's and the robot's paths
    c.set_source_rgba(0.1, 0.1, 0.1, 0.6); c.set_line_width(2.5); c.set_dash([10, 7])
    c.move_to(X(905), yrow["404"]); c.curve_to(X(860), Y["front"], X(700), Y["front"], X(592), Y["front"]); c.stroke()
    c.move_to(X(915), yrow["404"] + 10); c.curve_to(X(880), Y["mid"], X(760), Y["mid"], X(664), Y["mid"]); c.stroke()
    c.move_to(X(664), Y["mid"] - 14); c.curve_to(X(600), Y["mid"] - 130, X(280), Y["mid"] - 130, X(184), Y["mid"] - 14); c.stroke()
    c.set_dash([])
    label(c, "Don: his door to his mark", X(760), Y["front"] + 70, 14, bold=False)
    label(c, "robot: out of Don's door after him, scans him (664), rolls past him and upstage of the women to the tree's",
          X(250), Y["mid"] - 150, 14, bold=False)
    label(c, "left (184), bars the tree, then reaches Sofía's baubles with its arm from there (S6b, Tomas B); at the end beside the tree (364)",
          X(250), Y["mid"] - 132, 14, bold=False)
    label(c, "Pam throws from her mark: Don is 104 to her right", X(250), Y["front"] + 4, 14, bold=False)
    # the setups' widths
    yb = 820
    for i, (name, size, (cx, cy), beats, who, holds) in enumerate(SETUPS):
        z = ZOOM[size]
        x0, x1 = cx - 270 / z, cx + 270 / z
        yy = yb + i * 48
        col = [(0.10, 0.35, 0.75), (0.10, 0.55, 0.30), (0.75, 0.40, 0.05), (0.55, 0.15, 0.55)][i % 4]
        c.set_source_rgb(*col); c.set_line_width(6); c.move_to(X(x0), yy); c.line_to(X(x1), yy); c.stroke()
        label(c, f"{name} {size}", X(x0) - 110, yy + 6, 15)
        if X(x1) + 14 + 9 * len(beats) > W2:
            label(c, beats, X(x0) - 130 - 8 * len(beats), yy + 6, 14, bold=False)
        else:
            label(c, beats, X(x1) + 14, yy + 6, 14, bold=False)
    s.write_to_png(path)


# ------------------------------------------------------------------------------------------- the props
def props(path):
    rows = [
        ("TREE, plain", lambda k: HR.tree2(k), (HR.TREE[0], 320, 3.2), "S2"),
        ("TREE, censored (bars at 0.62 of the hero)", lambda k: HR.tree2(k, censored=range(8)), (HR.TREE[0], 320, 3.2), "S8"),
        ("DOOR BAUBLE + GARLAND", lambda k: (HR.garland2(k), HR.door_bauble2(k)), (906, 214, 9.0), "S1"),
        ("DOOR BAUBLE, barred (0:01, the hero bar)", lambda k: (HR.garland2(k), HR.door_bauble2(k, True)), (906, 214, 9.0), "S1"),
        ("CENSORED BAR: the hero (52 x 15)", lambda k: HR.bar(k, 0, 0, *HR.BAR_HERO, 0.08, 1431), (0, 0, 7.0), "S6b"),
        ("BUNTING + LIGHTS", lambda k: (HR.lights2(k, 120, 318, 6, 2, 6), HR.bunting2(k)), (414, 80, 1.6), "S2"),
    ]
    rw, rh = 2200, 330
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, rw, 110 + len(rows) * rh)
    c = cairo.Context(s)
    c.set_source_rgb(*PAPER); c.paint()
    label(c, "HAPPY COMPLIANCE v12 · PROPS v2 · the thing · its black silhouette · in the shot at 540 · at 270 px", 40, 52, 28)
    label(c, "v2: the dressing redrawn at the room's scale (lights, bunting, garland, door bauble), the tree v11's on the room's "
             "contact shadows; one CENSORED bar in two sizes. Razor, foam and the cardboard mask are on the approved costume sheets.",
          40, 84, 16, bold=False)
    setups = {st[0]: st for st in SETUPS}
    for i, (name, fn, (cx, cy, z), shot) in enumerate(rows):
        y = 110 + i * rh
        label(c, name, 40, y + 30, 20)
        for j, sil in enumerate((False, True)):
            p = cairo.ImageSurface(cairo.FORMAT_ARGB32, 560, 270)
            pc = cairo.Context(p); pc.set_source_rgb(*PAPER); pc.paint()
            k = kit.Ctx(pc, 0)
            pc.save(); pc.translate(280, 135); pc.scale(z * 0.5, z * 0.5); pc.translate(-cx, -cy)
            if sil:
                pc.push_group(); fn(k); pat = pc.pop_group()
                pc.set_source_rgb(0, 0, 0); pc.mask(pat)
            else:
                fn(k)
            pc.restore()
            paste(c, p, 40 + j * 590, y + 45)
        st = setups[shot]
        extra = ()
        if name.startswith("CENSORED BAR"):                # a bar where Sofía's baubles are (her hips), at the 0:01 size
            sx_, sf_ = MARKS["SOFIA"]
            extra = (lambda k: HR.bar(k, sx_, sf_ - 0.43 * height("SOFIA", sf_), *HR.BAR_HERO, 0.08, 1433),)
        fr = frame(st, censored=range(8) if "censored" in name else (), door_barred="barred" in name, app=False,
                   guides=False, extra=extra)
        crop = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 270)
        cc = cairo.Context(crop); cc.set_source_surface(fr, 0, -_crop_y(name)); cc.paint()
        paste(c, crop, 1220, y + 45)
        small = cairo.ImageSurface(cairo.FORMAT_ARGB32, 270, 480)
        sc_ = cairo.Context(small); sc_.scale(0.5, 0.5); sc_.set_source_surface(fr, 0, 0)
        sc_.get_source().set_filter(cairo.FILTER_GOOD); sc_.paint()
        cs = cairo.ImageSurface(cairo.FORMAT_ARGB32, 270, 270)
        ccs = cairo.Context(cs); ccs.set_source_surface(small, 0, -_crop_y(name) / 2); ccs.paint()
        paste(c, cs, 1800, y + 45)
        label(c, f"in {shot} at 540 (a 540x270 crop)", 1220, y + 330 - 8, 13, bold=False)
        label(c, "at 270 px", 1800, y + 330 - 8, 13, bold=False)
    s.write_to_png(path)


def _crop_y(name):
    return {"TREE, plain": 280, "TREE, censored (bars at 0.62 of the hero)": 250, "DOOR BAUBLE + GARLAND": 60,
            "DOOR BAUBLE, barred (0:01, the hero bar)": 60, "CENSORED BAR: the hero (52 x 15)": 330,
            "BUNTING + LIGHTS": 60}[name]


if __name__ == "__main__":
    _measure()
    plan(f"{OUT}/hc_plan_v1.png")
    set_sheet(f"{OUT}/hc_set_sheet_v1.png")
    props(f"{OUT}/hc_props_v1.png")
    print("H1", H1)
