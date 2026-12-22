"""Season 2 eye test sheets v1 (eyes plan v1 §7 step 1; Tomas 21 Dec: "akių testo lapą Client ir Dad").
The reaction framing's camera A (reaction_glass_v2, locked), one watcher on his mark behind the raised blinds.
Columns: 0 = the rig as it draws today; a = pupils travel further (gain); b = a + the lid raised; c = b + the head
shifted and tipped 3 deg toward the action. Rows: the eye states ON (at her), TO (the consequence, down left),
BACK (at her, level). The face (brows, mouth) is the same in every tile: only the eyes move.
Nothing shared is edited: dh_cast's own opt-ins (LOOK_GAIN, FATHER_LID) are set and restored; the Client's pupil
travel is linear in `look` (client_ob._face: 3.6 * look), so a larger look is the gain; his lid is a copied face.
Tiles are cut at 270 px wide (the feed) and at 540 (for Tomas).
  python3 eyes_test_v1.py <out dir>"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
OUT = sys.argv[1]
import cairo, cv2, numpy as np
import canon_enforce as CE
CE.setup()
from kit import Ctx
import bp_set as bs
import pt_room as R
import dh_cast as dc
import client_ob as co

W, H = 1080, 1920
CAM = (754, 259, 3.20)                       # reaction framing A
THRONE = (754, 226, 0.36)
WHO = {"father": dict(x=700, head=212, s=0.28, base_head=-302.0),
       "client": dict(x=806, head=212, s=0.28, base_head=-372.0)}
STATES = {"ON": (-1.0, 0.35), "TO": (-0.75, 1.0), "BACK": (-1.0, 0.0)}
VARIANTS = ("0", "a", "b", "c")
GAIN = 6.5                                    # pupil travel in rig units (Father today 4; the Client 3.6)
NAMES = {"0": "0 today", "a": "a pupils further", "b": "b + lid up", "c": "c + head toward"}
co.FACES["eyetest"] = dict(co.FACES["suspicious"])            # his watching face: low lids, a pressed brow
co.FACES["eyetest_b"] = dict(co.FACES["suspicious"], lid=0.14)


def _head_turn(k, draw, neck_y, x, s, on):
    """draw() twice: the body below the neck as is; the head above it shifted 4 units and tipped 3 deg toward
    screen left (the action), turning on the neck."""
    if not on:
        return draw()
    c = k.c
    c.save(); c.rectangle(-5000, neck_y, 10000, 5000); c.clip(); o = draw(); c.restore()
    c.save(); c.rectangle(-5000, -5000, 10000, 5000 + neck_y); c.clip()
    c.translate(x, neck_y); c.rotate(math.radians(-3)); c.translate(-x - 4 * s, -neck_y)
    o = draw(); c.restore()
    return o


def watcher(k, who, state, var):
    w = WHO[who]
    s, x = w["s"], w["x"]
    feet = w["head"] - w["base_head"] * s
    lx, ly = STATES[state]
    neck = w["head"] + 46 * s
    if who == "father":
        keep = dc.LOOK_GAIN[0], dc.FATHER_LID[0]
        try:
            if var != "0":
                dc.LOOK_GAIN[0] = GAIN
            if var in "bc":
                dc.FATHER_LID[0] = 6.5
            look = (lx, ly * (1.0 if var == "0" else 1.8))
            return _head_turn(k, lambda: dc.father(k, x, feet, s, "stand", "hard", look), neck, x, s, var == "c")
        finally:
            dc.LOOK_GAIN[0], dc.FATHER_LID[0] = keep
    g = 1.0 if var == "0" else GAIN / 3.6
    face = "eyetest_b" if var in "bc" else "eyetest"
    return _head_turn(k, lambda: co.client(k, x, feet, s, "stand", face, (lx * g, ly * g)), neck, x, s, var == "c")


def render(who, state, var):
    def inside(k):
        gx, gy, gw, gh = bs.OFFICE_GLASS
        k.c.set_source_rgb(*[v * 0.70 for v in bs.WALL]); k.c.rectangle(gx, gy, gw, gh); k.c.fill()
        import da_s8 as S8
        S8.chair(k, *THRONE, "D")
        watcher(k, who, state, var)
    keep = (bs.BLINDS[0], bs.INSIDE[0])
    bs.BLINDS[0], bs.INSIDE[0] = "raised", inside
    try:
        surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
        c = cairo.Context(surf); k = Ctx(c, 0)
        c.set_source_rgb(1, 1, 1); c.paint()
        c.save(); c.scale(2, 2); R.view(c, *CAM); R.room(k, chairs=(False, False)); c.restore()
    finally:
        bs.BLINDS[0], bs.INSIDE[0] = keep
    return np.ndarray((H, W, 4), np.uint8, surf.get_data())[..., :3].copy()


def travel_px(who, var, state):
    """the pupil's offset from the eye's centre on the 270 px tile (geometry, not a guess at the drawing)."""
    lx, ly = STATES[state]
    if who == "father":
        ux = lx * (4 if var == "0" else GAIN); uy = ly * 3 * (1.0 if var == "0" else 1.8)
    else:
        g = 1.0 if var == "0" else GAIN / 3.6
        ux, uy = lx * 3.6 * g, ly * 3.4 * g
    z = WHO[who]["s"] * CAM[2] * 2 * 270 / W
    return math.hypot(ux, uy) * z


def sheet(who, tile_w, crop_face):
    rows = []
    for state in STATES:
        tiles = []
        for var in VARIANTS:
            im = render(who, state, var)
            if crop_face:                                   # the head and shoulders, for Tomas at 540
                w = WHO[who]
                fx = int((w["x"] - CAM[0]) * CAM[2] * 2 + W / 2); fy = int((w["head"] - CAM[1]) * CAM[2] * 2 + H / 2)
                im = im[max(0, fy - 170):fy + 230, max(0, fx - 200):fx + 200]
                im = cv2.resize(im, (tile_w, int(im.shape[0] * tile_w / im.shape[1])), interpolation=cv2.INTER_AREA)
            else:
                im = cv2.resize(im, (tile_w, int(H * tile_w / W)), interpolation=cv2.INTER_AREA)
            im = cv2.copyMakeBorder(im, 34, 6, 6, 6, cv2.BORDER_CONSTANT, value=(255, 255, 255))
            cv2.putText(im, "%s  %s  %.1f px" % (state, NAMES[var], travel_px(who, var, state)), (6, 24),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.45 if tile_w < 400 else 0.6, (0, 0, 0), 1, cv2.LINE_AA)
            tiles.append(im)
        rows.append(np.hstack(tiles))
    return np.vstack(rows)


def main():
    os.makedirs(OUT, exist_ok=True)
    for who in WHO:
        cv2.imwrite(os.path.join(OUT, "eyes_%s_feed270.png" % who), sheet(who, 270, False))
        cv2.imwrite(os.path.join(OUT, "eyes_%s_faces.png" % who), sheet(who, 400, True))
        for var in VARIANTS:
            print(who, var, " ".join("%s %.1f" % (st, travel_px(who, var, st)) for st in STATES), "px at 270")


if __name__ == "__main__":
    main()
