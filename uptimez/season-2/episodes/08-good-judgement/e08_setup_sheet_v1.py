"""E08 Good Judgement: the throne-height setup, still sheet v1 (e08-setup-v1.md; Tomas 21 Dec: front view, chair D
kept as canon). Props only, no cast. The S8 office as in V1 (wall, glass tidy8, the hall behind, the desk) with the
TV left out; the throne (da_s8.chair "D", 0.96) at x 170, the ordinary chair (da_s8.chair "L", 0.90) at x 380.
  REST  throne +16 above its V1 height, chair L 30 lower than the V1 sheet's normal
  GAG   throne +40, chair L 80 lower (one beat)
Clearances are measured from the drawn pixels (each chair rendered alone), not typed: armrest extents, the gap
between the chairs, the rail (x 470), the gas column's visible length, chair L's back above the desk.
  python3 e08_setup_sheet_v1.py <out dir>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
S2 = os.path.join(HERE, "..", "..")
OUT = sys.argv[1]
sys.path.insert(0, os.path.join(S2, "split")); sys.path.insert(0, os.path.join(S2, "..", "src"))
sys.argv = [sys.argv[0], os.path.join(S2, "split", "studio_downtime_C_v3.png"), OUT]   # office_s2_v2 reads argv on import
import office_s2_v2 as OF                                   # the locked office's pieces, imported, not edited
import da_s8 as S8
import kit
from kit import Ctx
import cairo, cv2, numpy as np

W, H = OF.W, OF.H
D_X, D_S, D_TOP_V1 = 170, 0.96, 400                         # the throne: V1's top 400 and scale, moved to x 170
L_X, L_S, L_TOP_V1 = 380, 0.90, 443                         # chair L: the v1 sheet's normal top
RAIL = 470
STATES = {"REST": (16, 30), "GAG": (40, 80)}                # (throne rise, chair L drop)
COLUMN = (0.30, 0.31, 0.34)


def throne(k, rise):
    top = D_TOP_V1 - rise
    bot = top + 260 * D_S
    if bot < S8.DESK_TOP_Y:                                 # the gas column shows only once the chair clears the desk
        kit.rect(k, D_X - 9, bot - 6, 18, S8.DESK_TOP_Y - bot + 10, COLUMN, 5790, shadow=False, lw=2)
    S8.chair(k, D_X, top, D_S, "D")
    return S8.DESK_TOP_Y - bot


def chair_l(k, drop):
    S8.seated(k, lambda: S8.chair(k, L_X, L_TOP_V1 + drop, L_S, "L"))
    return S8.DESK_TOP_Y - (L_TOP_V1 + drop + 126 * L_S)


def scene(rise, drop):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W * 2, H * 2)
    c = cairo.Context(s); k = Ctx(c, 0); c.scale(2, 2)
    S8.office_wall(k)
    x, y, w, h = S8.G
    c.save(); c.rectangle(x, y, w, h); c.clip(); OF.far_plane(k); c.restore()
    keep = OF.soft_cords()
    try:
        S8.glass(k, "tidy8")
    finally:
        OF.pss._cord = keep
    col = throne(k, rise)
    above = chair_l(k, drop)
    S8.desk(k)
    return np.ndarray((H * 2, W * 2, 4), np.uint8, s.get_data())[..., :3].copy(), col, above


def extent(draw):
    """x-extent in frame units of what draw() paints, from its own alpha (the drawn pixels)."""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W * 2, H * 2)
    c = cairo.Context(s); k = Ctx(c, 0); c.scale(2, 2)
    draw(k)
    a = np.ndarray((H * 2, W * 2, 4), np.uint8, s.get_data())[..., 3]
    xs = np.where(a.max(axis=0) > 10)[0]
    return xs.min() / 2, xs.max() / 2


def mark(img, d_r, l_l, l_r, ok_gap, ok_rail):
    """the measured edges at 2x: the gap between the chairs, and the rail."""
    y = 2 * 600
    g = (40, 160, 40) if ok_gap else (30, 30, 220)
    cv2.line(img, (int(2 * d_r), y), (int(2 * l_l), y), g, 6)
    r = (40, 160, 40) if ok_rail else (30, 30, 220)
    cv2.line(img, (2 * RAIL, 2 * 380), (2 * RAIL, 2 * 860), r, 3)
    return img


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    tiles, small, report = [], [], []
    for name, (rise, drop) in STATES.items():
        img, col, above = scene(rise, drop)
        d0, d1 = extent(lambda k: S8.chair(k, D_X, D_TOP_V1 - rise, D_S, "D"))
        l0, l1 = extent(lambda k: S8.chair(k, L_X, L_TOP_V1 + drop, L_S, "L"))
        gap = l0 - d1
        ok_gap, ok_rail = gap >= 12, l1 <= RAIL
        cv2.imwrite(os.path.join(OUT, f"e08_setup_{name}_v1.png"), img)
        m = mark(img.copy(), d1, l0, l1, ok_gap, ok_rail)
        t = cv2.resize(m, (540, 960))
        cv2.putText(t, f"{name}: throne +{rise}, chair L -{drop}", (14, 942), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (255, 255, 255), 2, cv2.LINE_AA)
        tiles.append(t); small.append(cv2.resize(img, (270, 480)))
        report.append(f"{name}: throne x {d0:.0f}-{d1:.0f}, chair L x {l0:.0f}-{l1:.0f}, gap {gap:.0f} "
                      f"({'ok' if ok_gap else 'FAIL'} >= 12), rail {l1:.0f} ({'ok' if ok_rail else 'FAIL'} <= {RAIL}), "
                      f"column {max(col, 0):.0f}, chair L back above desk {above:.0f}")
    col270 = np.full((960, 290, 3), 255, np.uint8); col270[:480, 10:280] = small[0]; col270[480:, 10:280] = small[1]
    sep = np.full((960, 20, 3), 255, np.uint8)
    cv2.imwrite(os.path.join(OUT, "e08_setup_sheet_v1.png"), np.hstack([tiles[0], sep, tiles[1], sep, col270]))
    print("\n".join(report))
