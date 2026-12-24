"""Season 2 reaction framing v2 (Tomas 21 Dec on v1: A tight two-shot; A keep Don's empty chair, drawn as a chair).
v1's header follows. Reaction framing (D51-D53, plan v2 WP3.2): the reverse device's second shot. The camera stands in the
hall of the canon room (The Blueprint, bp_set / pt_room) and looks at the CEO office's glass (bp_set.OFFICE_GLASS,
650,166,206,148), blinds RAISED; Father + the Client (D52) will stand behind it facing us. Props only: their two marks
are dashed head outlines. Nothing locked is edited: bp_set's own hooks (BLINDS, INSIDE) are set and restored.
Measured on the sheet: the glass in the frame, each mark against the Shorts rail (x > 470 for y 380-860) and the
bottom quarter (y > 720), the faces' size at 270 px.
  python3 reaction_glass_v1.py <out dir>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
OUT = sys.argv[1]
import cairo, cv2, numpy as np
import canon_enforce as CE
CE.setup()
import kit
from kit import Ctx
import bp_set as bs
import pt_room as R

W, H = 1080, 1920
GX, GY, GW, GH = bs.OFFICE_GLASS
CAMS = {"A": (754, 259, 3.20),                          # v2: the two-shot, heads above the rail zone (y < 380)
        "B": (754, 266, 3.00)}                          # a little wider, for comparison
MARKS = {"Father": (700, 212), "the Client": (806, 212)}  # v2: either side of the empty throne at 754
THRONE = (754, 226, 0.36)                               # chair D (the S2 throne, D47) behind the glass, its foot under the sill
HEAD_R = 14                                              # world units: a head at the hall's back-plane scale (~0.6)
RAIL_X, RAIL_Y, BOTTOM = 470, (380, 860), 720


def inside(k):
    """bp_set.office_inside's wall and shelf (copied, canon unchanged), its dark chair slab replaced by chair D."""
    import da_s8 as S8
    x, y, w, h = bs.OFFICE_GLASS
    c = k.c
    c.set_source_rgb(*[v * 0.70 for v in bs.WALL]); c.rectangle(x, y, w, h); c.fill()
    # v2: no shelf (it crossed Father's shoulder); canon office_inside keeps its own
    S8.chair(k, *THRONE, "D")
    c.save(); c.set_dash([4, 3]); c.set_line_width(2.2)
    for name, (x, y) in MARKS.items():
        c.set_source_rgba(0.85, 0.10, 0.10, 0.9) if name == "Father" else c.set_source_rgba(0.10, 0.35, 0.85, 0.9)
        c.arc(x, y, HEAD_R, 0, 6.2832); c.stroke()
        c.move_to(x - HEAD_R * 1.6, y + HEAD_R * 3.2); c.line_to(x - HEAD_R * 1.3, y + HEAD_R * 1.2)   # shoulders
        c.line_to(x + HEAD_R * 1.3, y + HEAD_R * 1.2); c.line_to(x + HEAD_R * 1.6, y + HEAD_R * 3.2); c.stroke()
    c.restore()


def render(cam):
    keep = (bs.BLINDS[0], bs.INSIDE[0])
    bs.BLINDS[0], bs.INSIDE[0] = "raised", inside
    try:
        s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
        c = cairo.Context(s); k = Ctx(c, 0)
        c.set_source_rgb(1, 1, 1); c.paint()
        c.save(); c.scale(2, 2); R.view(c, *cam)
        R.room(k)
        c.restore()
    finally:
        bs.BLINDS[0], bs.INSIDE[0] = keep
    return np.ndarray((H, W, 4), np.uint8, s.get_data())[..., :3].copy()


def to_frame(cam, x, y):
    cx, cy, z = cam
    return 270 + (x - cx) * z, 480 + (y - cy) * z


def report(name, cam):
    out = []
    gx0, gy0 = to_frame(cam, GX, GY); gx1, gy1 = to_frame(cam, GX + GW, GY + GH)
    out.append(f"{name}: glass x {gx0:.0f}-{gx1:.0f}, y {gy0:.0f}-{gy1:.0f} (frame 540x960)")
    for who, (x, y) in MARKS.items():
        fx, fy = to_frame(cam, x, y)
        r = HEAD_R * cam[2]
        rail = (fx + r > RAIL_X) and (fy + r > RAIL_Y[0]) and (fy - r < RAIL_Y[1])   # v2: the head's box, not its centre
        edge = fx - r < 10 or fx + r > 530
        out.append(f"  {who}: frame edge {'FAIL' if edge else 'ok'}, head at ({fx:.0f}, {fy:.0f}), {2 * r:.0f} px wide at 540 / {r:.0f} at 270; "
                   f"rail {'FAIL' if rail else 'ok'}, bottom quarter {'FAIL' if fy + r > BOTTOM else 'ok'}")
    return out


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    tiles, small, lines = [], [], []
    for name, cam in CAMS.items():
        img = render(cam)
        cv2.imwrite(os.path.join(OUT, f"reaction_glass_{name}_v2.png"), img)
        t = cv2.resize(img, (540, 960))
        cv2.line(t, (RAIL_X, RAIL_Y[0]), (RAIL_X, RAIL_Y[1]), (40, 160, 40), 2)
        cv2.line(t, (0, BOTTOM), (540, BOTTOM), (40, 160, 40), 1)
        cv2.putText(t, f"{name}: zoom {cam[2]}", (14, 945), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2, cv2.LINE_AA)
        tiles.append(t); small.append(cv2.resize(img, (270, 480))); lines += report(name, cam)
    col = np.full((960, 290, 3), 255, np.uint8); col[:480, 10:280] = small[0]; col[480:, 10:280] = small[1]
    sep = np.full((960, 20, 3), 255, np.uint8)
    cv2.imwrite(os.path.join(OUT, "reaction_glass_sheet_v2.png"), np.hstack([tiles[0], sep, tiles[1], sep, col]))
    print("\n".join(lines))
