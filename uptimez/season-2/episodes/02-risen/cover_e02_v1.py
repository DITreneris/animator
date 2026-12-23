"""S2 E02 Risen: covers v1, three concepts (docs/rules-covers.md 0-2), drawn from the studio keys through a cover camera (no show dressing, no captions), never a frame of the cut.
The season's gold title is imported from the HERO SAVES TWO cover, as E01's.
  A  MIRACLE?      Ruby blown back in horror, Don grinning into her face, the squeal between them (her question; the picture answers it).
  B  RISEN.        Don as a saint: eyes up to his own halo, a modest smile (her word; the halo is held with tape).
  C  RIGHT BACK.   the set has fallen: Ruby smiles on, Don stares, the stagehand scratches his head (her line).
  python3 cover_e02_v1.py [out dir]"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "covers"); sys.argv = [sys.argv[0], "/tmp/e2/sk"]; sys.path.insert(0, HERE)
import cv2, numpy as np
import e02_rough_v4 as F                       # the film: its keys (F.E), Don's face, the squeal
import e02_don_face_v1 as DF
E = F.E; sys.path.insert(0, os.path.join(HERE, "../../ruby-tv")); sys.argv = [sys.argv[0], "/tmp", "/tmp", "/tmp"]
import cover_hero_v1 as HC
W, H = 1080, 1920


def cam(im, s, cx, cy, y):
    """scale s; the key's point (cx, cy) lands at x 540, y"""
    r = cv2.warpAffine(im[..., :3], np.float32([[s, 0, 540 - s * cx], [0, s, y - s * cy]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    return cv2.addWeighted(r, 1.45, cv2.GaussianBlur(r, (0, 0), 1.6 * s), -.45, 0)      # the enlarged ink crisp again


def haze(im, y0, y1, col):
    """a plain lit ground behind the title, melting into the picture"""
    a = np.clip((np.arange(H) - y0) / (y1 - y0), 0, 1); a = (a * a * (3 - 2 * a))[:, None, None]; return (np.float32(col) * (1 - a) + im * a).astype(np.uint8)


SKY = (150, 205, 255)


def cover_a():
    im = E.halo(E.K[4], E.squeal)
    F.BLAST = 2.38; W0 = F.W, F.H, F.Z; F.W, F.H, F.Z = W, H, 1.5; im = F.squeal(undress(im), 2.6); F.W, F.H, F.Z = W0
    im = haze(cam(im, 1.27, 462, 830, 1080), 640, 790, SKY); return two(im, "MIRACLE?")


def undress(im):
    """the squeal is drawn for the dressed frame (Z 1.08, CX 562, DY 62): the same camera, without the show's graphics"""
    return cv2.warpAffine(im[..., :3], np.float32([[1.08, 0, 562 * -.08], [0, 1.08, 62]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


def two(im, a, b=None, size=200):
    if b is None: return HC.title(im, a, size=size, y=470)
    return HC.title(HC.title(im, a, size=size, y=400), b, size=size, y=590)


def cover_b():
    im = DF.draw(E.calm, *DF.at(1.2)); return two(haze(cam(im, 2.05, 880, 700, 1080), 520, 700, SKY), "RISEN.", size=230)


def cover_c():
    return two(haze(cam(E.pole, 1.12, 555, 760, 1120), 600, 720, (150, 160, 168)), "RIGHT", "BACK.")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); HC.OUT = OUT; S = []
    for n, fn in (("A", cover_a), ("B", cover_b), ("C", cover_c)):
        im = fn(); cv2.imwrite(os.path.join(OUT, "cover_e02_%s_v1.png" % n), im); S.append(HC.checks("e02_" + n, im))
    cv2.imwrite(os.path.join(OUT, "cover_e02_ABC_feed.png"), np.hstack([np.pad(cv2.resize(s, (240, 426), interpolation=cv2.INTER_NEAREST), ((10, 10), (10, 10), (0, 0)), constant_values=255) for s in S]))
