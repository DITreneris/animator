"""Work frames for Sofía's S2 hands, the canon method (uptimez docs/sofia-pose-library-v1.md, Coming to the Meeting):
her S2 rig drawn in each pose WITH its code hands (Tomas 22 Dec: "negalima Gemini duoti generacijos be rankų, duokime
geriau su blogomis rankomis"): Gemini repaints those hands as hers (order 13). The same pose drawn WITHOUT hands
(_nohands.png) is the cut's reference: what the paint has that it has not = her hands.
  python3 work_frames_s2_hands.py <out_dir>   ->  W1..W6 _work.png + _nohands.png (1080 x 1920) + a contact sheet"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
import cairo, cv2, numpy as np
import canon_enforce as CE
CE.setup()
import canon_hands as CH
CH.setup()
from kit import Ctx
import sofia_s2 as S2

W, H, S, FEET = 1080, 1920, 4.0, 2050
BG = (0.47, 0.50, 0.59)                       # the CTM work frames' flat blue-grey: Gemini keeps it, the cut is clean
# id: (x, pose (a1L, a2L, a1R, a2R) or name, face, the job of each hand: screen-left, screen-right)
CH_ = (25, -115)     # right forearm across her chest (the hand at her chest)
FRAMES = {
 # sheet A: the basics
 "W1_rest":  (540, "stand", "smile", ("relaxed, hanging at her side", "relaxed, hanging at her side")),
 "W2_mug":   (540, (5, 0, 20, 140), "better", ("relaxed, hanging", "holds a white coffee mug by its handle at chest height")),
 "W3_spoon": (540, (-20, -140, -5, 0), "smile", ("holds a silver teaspoon up between thumb and index, bowl up", "relaxed, hanging")),
 "W4_sheet": (680, (-35, -35, -5, 0), "deadpan", ("holds a blank white A4 sheet out, thumb on its front, fingers behind", "relaxed, hanging")),
 "W5_point": (440, (5, 0, 30, 40), "sideeye", ("relaxed, hanging", "points with the index finger, the other fingers curled")),
 "W6_palm":  (700, (-30, -50, -5, 0), "charm", ("palm up, open, offering", "relaxed, hanging")),
 # sheet B: the season's props (E03 terrace, E11, E18)
 "W7_napkin":  (680, (-35, -35, -5, 0), "charm", ("holds a folded white napkin out by one corner, between thumb and index", "relaxed, hanging")),
 "W8_tap":     (540, (-20, -110) + CH_, "better", ("raised, taps the rim of the wine glass with a silver teaspoon held between thumb and index", "holds a stemmed wine glass of red wine by its stem at her chest")),
 "W9_soaked":  (540, (-5, 0, 5, 0), "freeze", ("relaxed, hanging", "a closed fist squeezing a soaked napkin, a corner of the napkin showing, drips")),
 "W10_glass":  (540, (-5, 0, 20, 140), "smile", ("relaxed, hanging", "holds a stemmed glass of red wine up by its stem, toasting")),
 "W11_cv":     (540, (-5, 0) + CH_, "deadpan", ("relaxed, hanging", "holds a one-page CV flat against her chest, the palm on its back, the thumb on its front edge")),
 "W12_pen":    (540, (-5, 0) + CH_, "sideeye", ("relaxed, hanging", "holds a black pen with a gold clip at her chest, nib down, ready to sign")),
 # sheet C: her gestures
 "W13_hip":    (540, (-5, 0, 40, -60), "sideeye", ("relaxed, hanging", "on her hip: the knuckles forward, the back of the hand toward us")),
 "W14_hips":   (540, (-40, 60, 40, -60), "better", ("on her hip, knuckles forward", "on her hip, knuckles forward")),
 "W15_one":    (540, (-5, 0, 25, 140), "fake", ("relaxed, hanging", "index finger up beside her shoulder: 'one moment', the other fingers curled")),
 "W16_thumb":  (540, (-5, 0, 25, 140), "resigned", ("relaxed, hanging", "a thumb up beside her shoulder, the four fingers curled")),
 "W17_chest":  (540, (-5, 0) + CH_, "contempt", ("relaxed, hanging", "her palm flat on her chest: 'me?'")),
 "W18_lapel":  (540, (-5, 0) + CH_, "better", ("relaxed, hanging", "pinches the edge of her jacket's lapel between thumb and index, straightening it")),
 # sheet D: more for the boards
 "W19_button": (440, (-5, 0, 40, 40), "sideeye", ("relaxed, hanging", "presses a round button on a small grey wall panel with the index fingertip")),
 "W20_phone":  (540, (-5, 0) + CH_, "deadpan", ("relaxed, hanging", "holds a phone upright at her chest, the screen toward her: palm behind, thumb at its lower edge")),
 "W21_wave":   (540, (-5, 0, 25, 140), "charm", ("relaxed, hanging", "a small wave: palm toward us, fingers together")),
 "W22_stop":   (540, (-25, -140, -5, 0), "contempt", ("palm out toward us, fingers together: stop", "relaxed, hanging")),
 "W23_bag":    (540, (-5, 0, 5, 0), "smile", ("holds a small burgundy handbag down by its handle", "relaxed, hanging")),
 "W24_shush":  (540, (-5, 0, 15, 160), "better", ("relaxed, hanging", "an index finger to her lips: shush")),
}
SHEETS = {"A": [f"W{i}" for i in range(1, 7)], "B": [f"W{i}" for i in range(7, 13)],
          "C": [f"W{i}" for i in range(13, 19)], "D": [f"W{i}" for i in range(19, 25)]}


def draw(x, pose, face, hands=("quiet", "quiet")):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(surf); k = Ctx(c, 0)
    c.set_source_rgb(*BG); c.paint()
    keep = S2.bracelet
    S2.bracelet = lambda *a, **kw: None          # no gold bar on the work frame: Gemini paints her bead bracelet
    try:                                         # (order 13 kept both, 22 Dec: two bracelets on some cuts)
        S2.sofia(k, x, FEET, S, pose, face, (0, 0), (0, 0), 7, False, hands=hands)
    finally:
        S2.bracelet = keep
    return np.ndarray((H, W, 4), np.uint8, surf.get_data())[..., :3].copy()


CROP_Y, CELL_W = 400, 600                   # a sheet cell: the frame from y 400 down, 600 px wide


def main(dst):
    os.makedirs(dst, exist_ok=True)
    for n, (x, pose, face, jobs) in FRAMES.items():
        cv2.imwrite(os.path.join(dst, n + "_work.png"), draw(x, pose, face))
        cv2.imwrite(os.path.join(dst, n + "_nohands.png"), draw(x, pose, face, ("none", "none")))
    for sh, keys in SHEETS.items():
        names = [k for k in FRAMES if k.split("_")[0] in keys]
        tiles = []
        for i, n in enumerate(names):
            im = cv2.imread(os.path.join(dst, n + "_work.png"))[CROP_Y:]
            im = cv2.resize(im, (CELL_W, int(CELL_W * im.shape[0] / im.shape[1])), interpolation=cv2.INTER_AREA)
            cv2.rectangle(im, (0, 0), (im.shape[1] - 1, im.shape[0] - 1), (40, 30, 30), 4)
            cv2.putText(im, str(i + 1), (18, 58), cv2.FONT_HERSHEY_SIMPLEX, 1.8, (255, 255, 255), 4, cv2.LINE_AA)
            tiles.append(im)
        cv2.imwrite(os.path.join(dst, "13%s_sheet_work.png" % sh), np.vstack([np.hstack(tiles[0:3]), np.hstack(tiles[3:6])]))


if __name__ == "__main__":
    main(sys.argv[1])
