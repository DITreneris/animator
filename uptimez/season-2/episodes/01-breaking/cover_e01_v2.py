"""S2 E01 Breaking: cover v2, A GOOD PHOTO. improved after the 21 Dec review (Tomas: "improve"; the show's line out).
  - the camera closer on the TV and Don (x1.3, was x1.0): the DECEASED card and the living Don grow together;
    no prop is resized on its own (rules-covers 3)
  - the title lower (its top inside the 3:4 grid, y >= 240) and a little smaller (180): v1's "GOOD" was cut by the grid
  - no GOOD MORNING, RUBY! line (Tomas, 21 Dec)
  - the review's own test on the sheet: 120x213 with the headline covered
The portrait on the card is the film's card, unchanged (adding Don's curl is a film-wide choice, not a cover's).
  python3 cover_e01_v2.py [out dir]"""
import os
import sys
import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "covers")
sys.argv = sys.argv[:1]
import cover_e01_v1 as V1                     # its film renderers, camera and the season's title (no brand line here)

M, B, HC, cam = V1.M, V1.B, V1.HC, V1.cam
S, TX, TOP = 1.3, -110, 620                   # TV top at y 620; Don's chin at ~1640, inside the grid


def cover_a2():
    img = B.on_tv(M.don_key(M.office("wave", True), "waveL"), B.OFFICE_TV, B.obit_card())
    wall = img[20, 540].tolist()
    out = cam(img, S, TX, TOP - S * 245, top=wall)
    out[:TOP - 45] = wall                       # plain wall behind the title: no wires, no window frame (rules-covers 1.6)
    out = HC.title(out, "GOOD", size=180, y=400)
    return HC.title(out, "PHOTO.", size=180, y=560)


def blind(img):
    """the review's test: the feed size with the headline covered."""
    a = img.copy(); a[:TOP - 25] = img[20, 540]
    return cv2.resize(a, (120, 213), interpolation=cv2.INTER_AREA)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    V1.HC.OUT = OUT
    a = cover_a2()
    cv2.imwrite(os.path.join(OUT, "cover_e01_A_v2.png"), a)
    small = V1.HC.checks("e01_A_v2", a)
    old = cv2.imread(os.path.join(OUT, "cover_e01_A_v1.png"))
    row = [cv2.resize(cv2.resize(old, (120, 213), interpolation=cv2.INTER_AREA), (240, 426), interpolation=cv2.INTER_NEAREST),
           cv2.resize(small, (240, 426), interpolation=cv2.INTER_NEAREST),
           cv2.resize(blind(a), (240, 426), interpolation=cv2.INTER_NEAREST)]
    sheet = np.full((480, 3 * 260 + 20, 3), 255, np.uint8)
    for i, (t, lab) in enumerate(zip(row, ["v1 at 120", "v2 at 120", "v2, headline covered"])):
        sheet[10:436, 10 + i * 260:250 + i * 260] = t
        cv2.putText(sheet, lab, (10 + i * 260, 465), 0, 0.55, (0, 0, 0), 2)
    cv2.imwrite(os.path.join(OUT, "cover_e01_A_v1_v2_feed.png"), sheet)
    print("cover in", OUT)
