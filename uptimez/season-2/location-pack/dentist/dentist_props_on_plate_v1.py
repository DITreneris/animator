"""Dr. Otto's surgery with its story props per episode (comedy grill C1-C4, 22 Dec). Stills only.
The Gemini plate (1512x2688) is the work frame of bld_dentist.py repainted, so world points map through the same
camera (scale 2.8 from the 540-wide work frame).  python3 dentist_props_on_plate_v1.py -> work/props_on_plate_v1_*.png"""
import os, sys, json
import cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, "..", "..", "..", "src"))
import bld_rooms as R
sys.path.insert(0, os.path.join(H, "..", "..", "split"))
import s2_tv

CAM = R.Cam(-7.6, 3.85, (0, 1)); K = 1512 / 540
P = lambda f: cv2.imread(os.path.join(H, "props", f), cv2.IMREAD_UNCHANGED)


def scr(p):
    x, y = CAM.scr(p); return [x * K, y * K]


def put(base, rgba, quad):
    """warp an RGBA prop onto four plate points (tl, tr, br, bl) and blend it."""
    h, w = rgba.shape[:2]
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), np.float32(quad))
    W = cv2.warpPerspective(rgba, M, (base.shape[1], base.shape[0]), flags=cv2.INTER_AREA)
    a = W[..., 3:4] / 255.0
    base[:] = (W[..., :3] * a + base * (1 - a)).astype(np.uint8)


def wall(x0, x1, z0, z1, y=7.98):            # the back wall (north), left to right on screen
    return [scr((x0, y, z1)), scr((x1, y, z1)), scr((x1, y, z0)), scr((x0, y, z0))]


def upright(cx, cy, z0, h, img):              # a free-standing prop on a counter, facing the camera
    w = h * img.shape[1] / img.shape[0]
    return [scr((cx - w / 2, cy, z0 + h)), scr((cx + w / 2, cy, z0 + h)), scr((cx + w / 2, cy, z0)),
            scr((cx - w / 2, cy, z0))]


def ceiling(cx, cy, s, z=3.19):               # a square decal on the ceiling, seen from below
    return [scr((cx - s, cy + s, z)), scr((cx + s, cy + s, z)), scr((cx + s, cy - s, z)), scr((cx - s, cy - s, z))]


def find_card(w=520, h=360):
    """placeholder for the E04 FIND sticker module (D9: the mark + FIND) inside the frame's white card."""
    import cairo
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(s)
    c.set_source_rgba(0, 0, 0, 0); c.paint()
    c.arc(w / 2, h / 2, 140, 0, 6.2832); c.set_source_rgb(0.98, 0.80, 0.25); c.fill_preserve()
    c.set_source_rgb(0.15, 0.12, 0.12); c.set_line_width(8); c.stroke()
    c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(96); e = c.text_extents("FIND")
    c.move_to(w / 2 - e.width / 2 - e.x_bearing, h / 2 + e.height / 2); c.set_source_rgb(0.15, 0.12, 0.12)
    c.show_text("FIND")
    a = np.ndarray((h, w, 4), np.uint8, s.get_data()).copy()
    return a  # BGRA premultiplied; fine for an opaque disc


def clear_old_tv(base):
    """paint out Gemini's tilted ceiling TV and its pole where the season TV won't cover them (before any prop)."""
    (ox, oy, ow, oh), _ = s2_tv.frame_box(base.shape[1], base.shape[0])
    g = base.astype(int)
    wall = np.median(g[1060:1120, 1150:1250].reshape(-1, 3), 0)          # the back wall's mint, right of the old TV
    box = np.zeros(base.shape[:2], np.uint8); box[int(oy + oh) - 6:1130, 640:1200] = 255
    diff = (np.abs(g - wall).max(2) > 10).astype(np.uint8) * 255
    m = cv2.dilate(cv2.morphologyEx(box & diff, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8)), np.ones((7, 7), np.uint8)) & box
    fill = base.copy(); fill[m > 0] = wall.astype(np.uint8)              # the wall is flat: fill it, soften the seam
    a = cv2.GaussianBlur(m, (0, 0), 2)[..., None] / 255.0
    base[:] = (fill * a + base * (1 - a)).astype(np.uint8)


def tv(base, img):
    """the season TV (s2_tv, front-on, hung on two rods) in place of the tilted one (22 Dec, Tomas: "tiesus,
    įžiūrimas, reusable")."""
    base[:] = s2_tv.on_plate(base, img, hang=True)


def ruby_still(ep="E05"):
    """E05: Ruby alone, crawl FIRST MENTION (Don is not on the show yet); later: Ruby interviews Don (order 29)."""
    return cv2.imread(os.path.join(H, "tv", "tv_ruby_mention.png" if ep == "E05" else "tv_ruby_don.png"))


STATES = [("E05", 1, None, "tooth_model.png"), ("E13", 2, "frame_find_straight.png", "tooth_model.png"),
          ("E16", 3, "frame_find_tilted.png", "tooth_model_fallen.png")]


def build(state):
    name, crack, frame, model = state
    base = cv2.imread(os.path.join(H, "gemini", "27d2_surgery_empty.jpg"))
    clear_old_tv(base)
    clean = base.copy()
    put(base, P(f"crack_{crack}.png"), ceiling(-7.6, 5.58, 0.3))
    put(base, P("diploma.png"), wall(-8.25, -7.45, 1.6, 2.22))
    if frame:
        f = P("frame_find_straight.png").copy()
        card = cv2.resize(find_card(), (int(f.shape[1] * 0.62), int(f.shape[0] * 0.5)))
        y0 = int(f.shape[0] * 0.33); x0 = int(f.shape[1] * 0.19); a = card[..., 3:4] / 255.0
        f[y0:y0 + card.shape[0], x0:x0 + card.shape[1], :3] = (card[..., :3] * a +
            f[y0:y0 + card.shape[0], x0:x0 + card.shape[1], :3] * (1 - a)).astype(np.uint8)
        if "tilted" in frame:   # the same frame turned 12 degrees on its nail (the Gemini tilt has no sticker)
            h_, w_ = f.shape[:2]; pad = int(0.15 * w_)
            f = cv2.copyMakeBorder(f, pad, pad, pad, pad, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0))
            M = cv2.getRotationMatrix2D((f.shape[1] / 2, pad + 10), -12, 1.0)
            f = cv2.warpAffine(f, M, (f.shape[1], f.shape[0]))
            put(base, f, wall(-7.43, -6.48, 1.45, 2.3))
        else:
            put(base, f, wall(-7.3, -6.6, 1.62, 2.16))
    m = P(model)
    if "fallen" in model:
        put(base, m, upright(-5.8, 7.7, 0.92, 0.28, m))
    else:
        put(base, m, upright(-5.8, 7.7, 0.92, 0.48, m))
    fz = P("forceps_flat.png"); put(base, fz, upright(-6.72, 6.9, 1.03, 0.07, fz))
    tv(base, ruby_still(name))
    return base


if __name__ == "__main__":
    tiles = []
    for st in STATES:
        b = build(st); cv2.imwrite(os.path.join(H, "work", f"props_on_plate_v1_{st[0]}.jpg"), b,
                                   [cv2.IMWRITE_JPEG_QUALITY, 90])
        t = cv2.resize(b, (504, 896), interpolation=cv2.INTER_AREA)
        cv2.putText(t, st[0], (12, 40), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (20, 20, 20), 3); tiles.append(t)
    cv2.imwrite(os.path.join(H, "work", "props_on_plate_v1_sheet.jpg"), np.hstack(tiles), [cv2.IMWRITE_JPEG_QUALITY, 88])
