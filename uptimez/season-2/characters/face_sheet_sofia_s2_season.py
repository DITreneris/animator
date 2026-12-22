"""All her season faces in route B (sofia_faces_s2.FACES), close-ups in season order (the arc in sofia_season_v2.py,
then the base and CEO faces), each beside its Gemini reference. python3 face_sheet_sofia_s2_season.py <out.png>"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
OUT = sys.argv[1]
import cairo, cv2, numpy as np
import canon_enforce as CE
CE.setup()
import canon_hands as CH
CH.setup()
from kit import Ctx
import sofia_s2 as S2
import sofia_faces_s2 as SF
SF.install()
import sofia_season_v2 as SV

GEM = os.path.join(S2.LIB3, "faces", "cut")
META = json.load(open(os.path.join(GEM, "faces.json")))


def head(n):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, 600, 1000)
    c = cairo.Context(surf); k = Ctx(c, 0)
    c.set_source_rgb(0.93, 0.89, 0.82); c.paint()
    o = S2.sofia(k, 300, 980, 2.4, "stand", SF.F(n), (0, 0), (0, 0), 7, False)
    im = np.ndarray((1000, 600, 4), np.uint8, surf.get_data())[..., :3].copy()
    hx, hy = map(int, c.user_to_device(*o["head"])) if False else map(int, o["head"])
    r = 150
    return cv2.resize(im[hy - r + 20:hy + r + 20, hx - r:hx + r], (300, 300), interpolation=cv2.INTER_AREA)


def ref(n):
    im = cv2.imread(os.path.join(GEM, "%d.png" % n)); x, y, w, h = META[str(n)]["box"]
    cx, cy, r = x + w // 2, y + h // 2, int(max(w, h) * 0.75)
    im = cv2.copyMakeBorder(im, r, r, r, r, cv2.BORDER_REPLICATE)
    return cv2.resize(im[cy:cy + 2 * r, cx:cx + 2 * r], (150, 150))


def main():
    order, seen = [], set()
    for row in SV.S:
        for f in row[5]:
            if f != "code" and f not in seen:
                order.append((f, "E%s" % row[1])); seen.add(f)
    for f in sorted(SF.FACES):
        if f not in seen:
            order.append((f, "base")); seen.add(f)
    tiles = []
    for f, ep in order:
        side = np.full((300, 150, 3), 255, np.uint8)
        side[150:300] = ref(f)                            # the Gemini reference beside, never over her face
        cv2.putText(side, "%d" % f, (6, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 0), 2, cv2.LINE_AA)
        cv2.putText(side, ep, (6, 62), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 160), 2, cv2.LINE_AA)
        cv2.putText(side, SF.FACES[f]["name"][:13], (6, 92), cv2.FONT_HERSHEY_SIMPLEX, 0.42, (0, 0, 0), 1, cv2.LINE_AA)
        t = cv2.copyMakeBorder(np.hstack([head(f), side]), 0, 6, 0, 6, cv2.BORDER_CONSTANT, value=(255, 255, 255))
        tiles.append(t)
    while len(tiles) % 6:
        tiles.append(np.full_like(tiles[0], 255))
    cv2.imwrite(OUT, np.vstack([np.hstack(tiles[i:i + 6]) for i in range(0, len(tiles), 6)]))
    print(len(order), "faces")


if __name__ == "__main__":
    main()
