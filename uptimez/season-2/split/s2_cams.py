"""Season 2: the camera map (22 Dec, Tomas "darom"; after Approved's camera audit v1: one set of numbers per setup, or the
same wide exists in seven versions and people jump at the cuts).

One place for every season-2 camera, by place. A shot names its setup; within one setup the numbers never change. A cut
between two setups changes size by >= 1.4x or changes subject (Approved's rule, checked by rv_cut_gate).

  HALL    the canon room (The Blueprint world, pt_room): (cx, cy, z), as rv_set_bp / rv_cams / bb_cams / split_s2_v1
  OFFICE  the CEO office from inside (office_s2_v2, V1, LOCKED 20 Dec): 540x960 frame units, (cx, cy, z) a crop of it
  STUDIO  Ruby's studio at DOWNTIME (studio_downtime_s2, v3 "C", approved): 540x960 frame units, (cx, cy, z) a crop
  GLASS   the reaction close-ups through the office glass (reactions/reaction_library_v2, approved 22 Dec)

A planning module: it draws each setup as a still with stand-in cast (season-1 rigs where the S2 look is a Gemini
still) and writes the sheet. No film shot is drawn from it; the scene files import # Camera character per thread (22 Dec review, taken): STUDIO symmetric and clean (TV perfection); OFFICE asymmetric,
# through glass and past foreground (watched from hiding); HALL static, held, deadpan (Mom and the robot).
SETUPS.
  python3 s2_cams.py <out dir>
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.join(HERE, "..", "..")
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/s2_cams"
STILL = os.path.join(HERE, "..", "runway", "p5_key_gemini_v1.png")       # Ruby's show on every TV (E01's P5 key)
sys.argv = [sys.argv[0], STILL, OUT]
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(REPO, "src"))
import office_s2_v2 as OF                                  # rv_poses first, then split_s2_v1 (CE.setup), as set_sheets_s2
import split_s2_v1 as SP
import bp_set as bs
import cv2, numpy as np

# ---------------------------------------------------------------------------------------------------------------------
# THE MAP. name: (place, (cx, cy, z), its job, where it comes from)
SETUPS = {
    # HALL (the canon room). Kept exactly as approved; new ones only where no approved camera does the job.
    "H-D":  ("HALL", (165, 254.2, 1.75), "the hall master: the TV over the glass door, four watcher marks", "split D, LOCKED 20 Dec"),
    "H-B":  ("HALL", (168, 283, 2.10), "the same corner closer: two or three watchers big under the TV", "split B (20 Dec draft)"),
    "H-R":  ("HALL", (218, 350, 2.15), "the robot's corner: its station, the glass door, the ficus", "Approved R (CAMS_V3)"),
    "H-W":  ("HALL", (450, 332, 1.80), "the room master: the portrait, the middle of the floor", "Approved W (CAMS_V3)"),
    "H-E":  ("HALL", (705, 330, 1.82), "the desk end: a visitor at the desk, Pam's face behind", "Approved E (CAMS_V3)"),
    "H-DK": ("HALL", (735, 262, 2.00), "the desk: Pam's place, her monitor, the machine, the mug", "Saved to Cloud CAM_DESK, Approved D (locked)"),
    "H-BD": ("HALL", (150, 330, 1.70), "the glass door alone (an entrance, an exit)", "The Big Bang BD"),
    "H-RCU": ("HALL", (236, 352, 6.40), "the robot's screen (RESTORED / RECORDING states: s2_closeups_v1)", "new (22 Dec)"),
    "H-PCU": ("HALL", (160, 358, 4.80), "Mom close, eyes at a third (the twist device's notice / judgment)", "new (22 Dec)"),
    # OFFICE (frame units of the locked V1 frame)
    "K1":   ("OFFICE", (270, 480, 1.00), "the office master: the TV, the Client in the CEO chair, Father, mark 3", "office V1, LOCKED 20 Dec"),
    "K2":   ("OFFICE", (200, 560, 2.00), "the Client and Father, waist up, the desk's front edge low (a bag in the foreground)", "v1b: reframed (camera review: K2 was all furniture)"),
    "K4":   ("OFFICE", (110, 520, 3.20), "Father close (lids only, D66)", "new: a crop of V1 (camera review)"),
    "K5":   ("OFFICE", (282, 505, 3.20), "the Client close (his fall for Ruby, E02 3b)", "new: a crop of V1 (camera review)"),
    "K3":   ("OFFICE", (270, 300, 1.45), "the TV and the two heads under it: what they watch, and that they watch", "new: a crop of V1"),
    # STUDIO (frame units of the v3 "C" frame)
    "ST-W": ("STUDIO", (270, 480, 1.00), "the wide: the whole set, the floor, the crew's side", "studio v3 C, approved"),
    "ST-C": ("STUDIO", (270, 617, 1.40), "the broadcast crop: host and guest, the halo behind Don, signs out, both chairs cut equally, the guest's face above the rail", "new: a crop of v3 C (set page v1, 22 Dec)"),
    "ST-1": ("STUDIO", (418, 560, 2.00), "a single on the guest's chair (Don, the halo behind him)", "new: a crop of v3 C"),
}

# Planned (concept v6, E2-39): new angles drawn as their own backgrounds, not crops; no numbers until drawn.
PLANNED = {
    "ST-2":   "Ruby single, left, looking right (a crop)",
}
# New angles drawn as their own backgrounds (not crops): each module draws its still.
DRAWN = {
    "ST-BTS": "s2_bts_v2.py (the paper studio in the DOWNTIME cafe)",
    "K-SIDE": "s2_kside_v1.py (the office from the side: the TV, chair D, the desk's kneehole, the bag at the Client's feet)",
    "H-DOOR": "s2_hdoor_v1.py (the hall through the raised office blinds: Mom's eyeline)",
}

# E02 Risen (concept v6): every shot names its setup.
E02 = [
    ("1", "ST-C", "slip 1: Don under the halo, Ruby asks"),
    ("2", "K1", "3a: Keep him? He sells. (the TV shows Don)"),
    ("3", "ST-C", "slip 2: the halo behind Ruby; Risen."),
    ("4", "K-SIDE/K5", "3b: the Client falls; the two Fine.s; the bag in the foreground"),
    ("5", "H-D", "Mom: DONNIE!; the robot's RESTORED"),
    ("6", "H-PCU>H-DOOR>H-PCU", "the coalition: the bag through the glass, the nod, RECORDING; the laptop"),
    ("7", "ST-BTS", "slip 3 in the paper studio; Ruby's push; Pam waiting in the cafe"),
    ("8", "ST-C", "the loop to frame 0"),
]

W, H = 1080, 1920


# ---------------------------------------------------------------------------------------------------------------------
def _stand_ins_hall(name):
    """season-1 rigs as stand-ins on the locked marks (S2 looks are Gemini stills)"""
    if name in ("H-D", "H-B", "H-BD"):
        return [lambda k: SP.robot(k, 236, bs.MID, 0.48, look=(-0.4, -1)),
                lambda k: bs.mom(k, 158, 500, 0.58)]
    if name == "H-R":
        return [lambda k: SP.robot(k, 236, bs.MID, 0.48, look=(-0.4, -1))]
    if name in ("H-E", "H-DK"):
        return [lambda k: bs.mom(k, 694, bs.BACK, 0.55)]
    return []


def frame_units_crop(img, cx, cy, z):
    """a (cx, cy, z) crop of a 1080x1920 picture drawn in 540x960 frame units, back to 1080x1920"""
    s = img.shape[1] / 540.0
    w, h = 540 / z * s, 960 / z * s
    x0, y0 = cx * s - w / 2, cy * s - h / 2
    x0 = min(max(x0, 0), img.shape[1] - w); y0 = min(max(y0, 0), img.shape[0] - h)
    m = np.float32([[W / w, 0, -x0 * W / w], [0, H / h, -y0 * H / h]])
    return cv2.warpAffine(img, m, (W, H), flags=cv2.INTER_CUBIC), (x0 / s, y0 / s, w / s, h / s)


_BASE = {}


def base(place):
    if place not in _BASE:
        if place == "OFFICE":
            _BASE[place] = OF.render("V1")
        elif place == "STUDIO":
            import studio_sun_panel_v1 as SUN                   # the approved studio + the gold sun panel (E02)
            s = SUN.render("C", scale=2)
            a = np.ndarray((H, W, 4), np.uint8, s.get_data())[..., :3].copy()
            _BASE[place] = a
    return _BASE[place]


def still(name):
    place, cam, job, src = SETUPS[name]
    if place == "HALL":
        d = SP.LAYOUTS["D"]
        return SP.render(cam, d["tv"], _stand_ins_hall(name)), None
    img, box = frame_units_crop(base(place), *cam)
    return img, box


def plan_2d(place, names):
    """the 'top-down' of a flat set: the full frame with each setup's frame drawn on it"""
    img = base(place).copy()
    cols = [(0, 0, 255), (0, 160, 0), (255, 90, 0), (160, 0, 160)]
    for i, n in enumerate(names):
        _, box = still(n)
        if box is None:
            continue
        x, y, w, h = [v * 2 for v in box]
        cv2.rectangle(img, (int(x) + 4 * i, int(y) + 4 * i), (int(x + w) - 4 * i, int(y + h) - 4 * i), cols[i % 4], 8)
        cv2.putText(img, n, (int(x) + 20 + 4 * i, int(y) + 70 + 60 * i), cv2.FONT_HERSHEY_SIMPLEX, 2.2, cols[i % 4], 6)
    return img


def plan_hall(names):
    """the canon room from above: x along the wall, depth by the floor planes (BACK, MID, FRONT), each camera a wedge"""
    Wd, Hd = 1920, 760
    img = np.full((Hd, Wd, 3), 245, np.uint8)
    sx = Wd / 960.0
    wall_y, floor_y0 = 80, 120
    cv2.rectangle(img, (0, 0), (Wd, wall_y), (200, 215, 230), -1)
    cv2.putText(img, "back wall", (900, 60), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (60, 60, 60), 2)

    def dy(feet):                                                    # feet 400 (wall) .. 540 (near) -> plan y
        return int(floor_y0 + (feet - 400) * 3.0)
    for nm, f in (("BACK 418", bs.BACK), ("MID 458", bs.MID), ("FRONT 500", 500)):
        cv2.line(img, (0, dy(f)), (Wd, dy(f)), (190, 190, 190), 2)
        cv2.putText(img, nm, (Wd - 200, dy(f) - 8), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (120, 120, 120), 2)
    for lab, x0, x1 in (("glass door", 20, 120), ("TV (hall D)", 57.7, 272.3), ("Pam's desk", 640, 860), ("office glass", 650, 856)):
        y = 30 if lab in ("TV (hall D)", "office glass") else 100
        cv2.line(img, (int(x0 * sx), y), (int(x1 * sx), y), (0, 0, 0) if "TV" in lab else (90, 90, 90), 8)
        cv2.putText(img, lab, (int(x0 * sx), y + 34 if y == 30 else y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (30, 30, 30), 2)
    for who, x, f in (("robot", 236, bs.MID), ("Mom (stand-in on mark 1)", 158, 500), ("Pam's place", 694, bs.BACK)):
        cv2.circle(img, (int(x * sx), dy(f)), 14, (0, 0, 200), -1)
        cv2.putText(img, who, (int(x * sx) + 18, dy(f) + 6), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 160), 2)
    cols = [(0, 0, 255), (0, 150, 0), (255, 90, 0), (160, 0, 160), (0, 140, 200), (120, 60, 0), (90, 90, 90)]
    for i, n in enumerate(names):
        place, (cx, cy, z), job, src = SETUPS[n]
        half = 270 / z                                               # half the frame's width in world units at the wall
        apex = (int(cx * sx), Hd - 260)
        pts = np.array([apex, (int((cx - half) * sx), wall_y), (int((cx + half) * sx), wall_y)], np.int32)
        ov = img.copy(); cv2.fillPoly(ov, [pts], cols[i % 7]); img = cv2.addWeighted(ov, 0.12, img, 0.88, 0)
        cv2.polylines(img, [pts], True, cols[i % 7], 3)
        cv2.putText(img, "%s  (%g, %g, z %.2f)" % (n, cx, cy, z), (20 + 380 * (i % 5), Hd - 200 + 36 * (i // 5)),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.85, cols[i % 7], 2)
    return img


def label(img, text, sub=""):
    t = cv2.copyMakeBorder(img, 90, 10, 10, 10, cv2.BORDER_CONSTANT, value=(255, 255, 255))
    cv2.putText(t, text, (14, 42), cv2.FONT_HERSHEY_SIMPLEX, 1.25, (0, 0, 0), 3)
    if sub:
        cv2.putText(t, sub[:70], (14, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.72, (60, 60, 60), 2)
    return t


def sheet():
    os.makedirs(OUT, exist_ok=True)
    tile_w = 360
    rows = []
    for place in ("STUDIO", "OFFICE", "HALL"):
        names = [n for n, v in SETUPS.items() if v[0] == place]
        tiles = []
        for n in names:
            img, _ = still(n)
            cv2.imwrite(os.path.join(OUT, "cam_%s.png" % n), img)
            t = cv2.resize(img, (tile_w * 3, tile_w * 3 * 16 // 9))
            t = label(t, "%s   (%g, %g, %.2f)" % (n, *SETUPS[n][1]), SETUPS[n][2])
            tiles.append(cv2.resize(t, (tile_w, int(t.shape[0] * tile_w / t.shape[1]))))
        if place == "HALL":
            p = plan_hall(names)
        else:
            p = plan_2d(place, [n for n in names if n not in ("K1", "ST-W")])
        p = label(p, "%s: the plan" % place, "flat set: each setup's frame on the full frame" if place != "HALL"
                  else "from above: x along the wall, depth by the floor planes; wedges = what each camera sees at the wall")
        ph = tiles[0].shape[0]
        p = cv2.resize(p, (int(p.shape[1] * ph / p.shape[0]), ph))
        row = np.hstack(tiles + [np.full((ph, 20, 3), 255, np.uint8), p])
        rows.append(row)
    wmax = max(r.shape[1] for r in rows)
    rows = [cv2.copyMakeBorder(r, 10, 10, 0, wmax - r.shape[1], cv2.BORDER_CONSTANT, value=(255, 255, 255)) for r in rows]
    out = np.vstack(rows)
    cv2.imwrite(os.path.join(OUT, "s2_cams_sheet_v1.png"), out)
    # E02's shot table on its own small sheet
    lines = ["E02 Risen (script v2): each shot -> its setup"] + ["%s  %-5s %s" % s for s in E02]
    t = np.full((60 + 46 * len(lines), 1500, 3), 255, np.uint8)
    for i, ln in enumerate(lines):
        cv2.putText(t, ln, (20, 50 + 46 * i), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 0), 2)
    cv2.imwrite(os.path.join(OUT, "s2_cams_e02_v1.png"), t)
    return out


if __name__ == "__main__":
    sheet()
    print("wrote", OUT)
