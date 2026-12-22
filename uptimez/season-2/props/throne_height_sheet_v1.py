"""Season 2 prop sheet v1: the throne's height (D40, N3; Tomas 21 Dec: the S2 throne is Don's brown executive chair D).
Props only, no cast (hands and figures come later, from the Gemini libraries). Drawn in the LOCKED CEO office V1
(split/office_s2_v2.py, untouched: imported, not edited):
  chair D  the Client's throne (da_s8.chair "D"), at its locked mark (278, 400, 0.96): normal / raised RISE units
  chair L  the plain low black office chair (da_s8.chair "L", canon 27 Nov "one throne only"), at Sofia's mark x 434:
           normal / dropped DROP units, its back's top just above the desk's far edge (only her eyes would show)
Each prop alone + its black silhouette; then the two states in the shot at 540 and at 270 wide.
Measured on the sheet: the gap between the TV's bottom and chair D's top (the locked set keeps >= 40, review v1).
  python3 throne_height_sheet_v1.py <ruby still png 1080x1920> <out dir>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SPLIT = os.path.join(HERE, "..", "split")
STILL, OUT = sys.argv[1], sys.argv[2]
sys.path.insert(0, SPLIT); sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
sys.argv = [sys.argv[0], STILL, OUT]
import office_s2_v2 as OF                                   # the locked office: its render pieces, unchanged
import da_s8 as S8
import kit
from kit import Ctx
import cairo, cv2, numpy as np

W, H = OF.W, OF.H
CHAIR_D = OF.CHAIR                                          # (278, 400, 0.96), locked
RISE = 40                                                   # frame units up (draft, for Tomas)
L_X, L_S = 434, 0.93                                        # Sofia's mark x; scale beside the Client's 0.96 chair
L_TOP = 443                                                 # normal: the back's top at 443 + 126*0.93 = 560
DROP = 80                                                   # dropped: the back's top at 640, 12 above the desk (652)
TV_BOTTOM = OF.TV_OUT[1] + 7 + (OF.TV_OUT[2] - 14) * 9 / 16 + 7   # picture top + 16:9 height + the bezel


def office(rise=0, drop=0):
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
    tx, ty, tw = OF.TV_OUT
    OF.SP.tv(k, tx + 7, ty + 7, tw - 14, OF.SP.ruby_16x9(), hang=True)
    cx, ctop, cs = CHAIR_D
    if rise:                                                # v1b: the gas column a raised chair shows above the desk
        bot = ctop - rise + 260 * cs                        # chair D's drawn bottom (its 260-unit back, scaled)
        kit.rect(k, cx - 9, bot - 6, 18, S8.DESK_TOP_Y - bot + 10, (0.30, 0.31, 0.34), 5790, shadow=False, lw=2)
        kit.rect(k, cx - 15, S8.DESK_TOP_Y - 14, 30, 14, (0.20, 0.20, 0.22), 5791, shadow=False, lw=1.8)
    S8.chair(k, cx, ctop - rise, cs, "D")
    S8.seated(k, lambda: S8.chair(k, L_X, L_TOP + drop, L_S, "L"))   # clipped at the desk's far edge, like a sitter
    S8.desk(k)
    img = np.ndarray((H * 2, W * 2, 4), np.uint8, s.get_data())[..., :3].copy()
    gap = (ctop - rise) - TV_BOTTOM
    return img, gap


def prop(variant, scale, top=70):
    """one chair alone on paper, and its black silhouette beside it."""
    tiles = []
    for sil in (False, True):
        s = cairo.ImageSurface(cairo.FORMAT_RGB24, 300, 620)
        c = cairo.Context(s); k = Ctx(c, 0)
        c.set_source_rgb(0.95, 0.94, 0.90); c.paint()
        if sil:
            c.push_group()
        S8.chair(k, 150, top, scale * 1.15, variant)
        if sil:
            pat = c.pop_group(); c.set_source_rgb(0, 0, 0); c.mask(pat)
        tiles.append(np.ndarray((620, 300, 4), np.uint8, s.get_data())[..., :3].copy())
    return np.hstack(tiles)


def label(img, text, y=40, scale=1.0, col=(20, 20, 20)):
    cv2.putText(img, text, (16, y), cv2.FONT_HERSHEY_SIMPLEX, scale, col, 2, cv2.LINE_AA)
    return img


def gap_mark(img, gap, ctop):
    """a red (fail) or green (pass) bracket between the TV's bottom and the chair's top, at 2x."""
    ok = gap >= 40
    col = (40, 160, 40) if ok else (30, 30, 220)
    x = 2 * 470
    y0, y1 = int(2 * TV_BOTTOM), int(2 * ctop)
    cv2.line(img, (x, y0), (x, y1), col, 6); cv2.line(img, (x - 20, y0), (x + 20, y0), col, 6); cv2.line(img, (x - 20, y1), (x + 20, y1), col, 6)
    cv2.putText(img, f"gap {gap:.0f}", (x - 210, (y0 + y1) // 2 + 14), cv2.FONT_HERSHEY_SIMPLEX, 1.4, col, 4, cv2.LINE_AA)
    return img


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    a, gap_a = office(0, 0)
    b, gap_b = office(RISE, DROP)
    cv2.imwrite(os.path.join(OUT, "throne_height_A_normal_v1.png"), a)
    cv2.imwrite(os.path.join(OUT, "throne_height_B_rise_drop_v1.png"), b)
    a_m = gap_mark(a.copy(), gap_a, CHAIR_D[1]); b_m = gap_mark(b.copy(), gap_b, CHAIR_D[1] - RISE)
    # row 1: the two chairs alone and as silhouettes
    row1 = np.hstack([label(prop("D", 0.96), "chair D (throne)"), np.full((620, 20, 3), 255, np.uint8),
                      label(prop("L", 0.93, top=-80), "chair L (ordinary)")])
    # row 2: the shot, both states, at 540 wide, and at 270
    A5 = cv2.resize(a_m, (540, 960)); B5 = cv2.resize(b_m, (540, 960))
    A2 = cv2.resize(a, (270, 480)); B2 = cv2.resize(b, (270, 480))
    small = np.vstack([A2, np.full((0, 270, 3), 255, np.uint8)])
    col270 = np.full((960, 290, 3), 255, np.uint8); col270[0:480, 10:280] = A2; col270[480:960, 10:280] = B2
    label(A5, "A normal", 930, 0.9, (255, 255, 255)); label(B5, f"B throne +{RISE}, chair L -{DROP}", 930, 0.8, (255, 255, 255))
    row2 = np.hstack([A5, np.full((960, 20, 3), 255, np.uint8), B5, np.full((960, 20, 3), 255, np.uint8), col270])
    wmax = max(row1.shape[1], row2.shape[1])
    pad = lambda r: np.hstack([r, np.full((r.shape[0], wmax - r.shape[1], 3), 255, np.uint8)])
    sheet = np.vstack([pad(row1), np.full((20, wmax, 3), 255, np.uint8), pad(row2)])
    cv2.imwrite(os.path.join(OUT, "throne_height_sheet_v1.png"), sheet)
    print(f"TV bottom {TV_BOTTOM:.0f} | A gap {gap_a:.0f} | B gap {gap_b:.0f} (rise {RISE}) | L back top normal "
          f"{L_TOP + 126 * L_S:.0f}, dropped {L_TOP + DROP + 126 * L_S:.0f}, desk far edge {S8.DESK_TOP_Y}")
