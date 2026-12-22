"""Look sheet v3: Sofía season 2 with HER hands (order 13: Gemini paints on her S2 work frames, cut against the same
pose without hands, the canon method; Tomas 22 Dec). Code faces (the faces' route is still open). A medium shot in a
540 x 960 frame, then the feed's 270 px. 24 poses: four rows of six.
  python3 look_sheet_sofia_s2_v3.py <out.png>"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
OUT = sys.argv[1]
import cairo, cv2, numpy as np
import canon_enforce as CE
CE.setup()
import canon_hands as CH
CH.setup()
from kit import Ctx
import sofia_s2 as S2

WALL = (0.93, 0.89, 0.82)
META = json.load(open(os.path.join(S2.HANDS_CUT, "hands.json")))
S, FEET = 2.4, 1080                       # her whole upper body and the hands in a 540 x 960 frame


def frame(n):
    m = META[n]
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, 540, 960)
    c = cairo.Context(surf); k = Ctx(c, 0)
    c.set_source_rgb(*WALL); c.paint()
    x = 270 + (m["x"] - 540) * S / m["s"]
    S2.sofia(k, x, FEET, S, None, m["face"], (0, 0), (0, 0), 7, False, painted=n)
    return np.ndarray((960, 540, 4), np.uint8, surf.get_data())[..., :3].copy()


def main():
    tiles = []
    for n in META:
        f = frame(n)[150:900]
        t = cv2.copyMakeBorder(cv2.resize(f, (360, 500), interpolation=cv2.INTER_AREA), 30, 4, 4, 4,
                               cv2.BORDER_CONSTANT, value=(255, 255, 255))
        cv2.putText(t, n, (6, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 2, cv2.LINE_AA)
        tiles.append(t)
    big = np.vstack([np.hstack(tiles[i:i + 6]) for i in range(0, 24, 6)])
    feed = [cv2.resize(frame(n), (135, 240), interpolation=cv2.INTER_AREA) for n in list(META)[:12]]
    small = np.hstack(feed)
    small = cv2.copyMakeBorder(small, 30, 4, 0, big.shape[1] - small.shape[1], cv2.BORDER_CONSTANT, value=(255, 255, 255))
    cv2.putText(small, "feed: the 540 frame at 270 x 480, halved again here (12 poses)", (6, 22), cv2.FONT_HERSHEY_SIMPLEX,
                0.6, (0, 0, 0), 2, cv2.LINE_AA)
    cv2.imwrite(OUT, np.vstack([big, small]))


if __name__ == "__main__":
    main()
