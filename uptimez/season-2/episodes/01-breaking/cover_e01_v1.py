"""S2 E01 Breaking: covers v1, three concepts (docs/rules-covers.md 0-2, lessons 45-48, 284). Drawn with the film's own
renderers through a cover camera (e01_motion: the office plate with the obituary on its TV and Don's Gemini wave key,
Ruby's laugh key, the call), never a frame of the cut. The season's dressing is imported from the HERO SAVES TWO
covers (ruby-tv/cover_hero_v1: the gold Lilita title with its ink edge, the small GOOD MORNING, RUBY! line).
  A  GOOD PHOTO.      Don waves, beaming, under his own DECEASED card; Dad and the Client deadpan (Father's line).
  B  UNDER CONTROL?   Ruby laughing, foam on her head and her mug (her own question, the picture answers it).
  C  TIGHTER, PLEASE. the call: the Client and Dad calm, Don half out of the frame at its edge (Ruby's line).
  python3 cover_e01_v1.py <out dir>"""
import os
import sys
import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "../../../src"), os.path.join(HERE, "../../ruby-tv")]
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "covers")
import e01_motion as M                                        # first: the film's arms/hands setup runs before the show's
import e01_board as B
_argv = sys.argv
sys.argv = [_argv[0], "/tmp", "/tmp", "/tmp"]                # cover_hero_v1 reads three dirs at import; only its title
import cover_hero_v1 as HC                                    # and brand are used here
sys.argv = _argv

W, H = 1080, 1920


def cam(img, s, tx, ty, top=None):
    """the cover camera: scale s, then move; above the picture, its own top row (or a plain colour `top`)."""
    out = cv2.warpAffine(img, np.float32([[s, 0, tx], [0, s, ty]]), (W, H), flags=cv2.INTER_CUBIC,
                         borderMode=cv2.BORDER_REPLICATE)
    if top is not None and ty > 0:
        out[:int(ty)] = top
    return out


def head(img, a, b, size=200):
    """the title in two rows (one row at 1080 shrank it to 140-170 px): the season's gold, the show's line under it."""
    img = HC.title(img, a, size=size, y=330)
    img = HC.title(img, b, size=size, y=530)
    return HC.brand(img, y=600)


def cover_a():
    img = B.on_tv(M.don_key(M.office("wave", True), "waveL"), B.OFFICE_TV, B.obit_card())
    wall = img[20, 540].tolist()
    out = cam(img, 1.0, -20, 700 - 255, top=wall)          # Dad clear of the right-hand rail (x > 940)
    return head(out, "GOOD", "PHOTO.")


def cover_b():
    img = M.remote(False)(30.6)                     # Ruby's laugh key, as the film draws it
    out = cam(img, 1.0, 0, 520)
    return head(out, "UNDER", "CONTROL?")


def cover_c():
    img = M.crop(False)(35.13)                      # the shove just begun: Don's face at the call's edge
    call = img[800:]
    wall = call[40, 700].tolist()
    out = cam(call, 1.12, 0, 680, top=wall)
    return head(out, "TIGHTER,", "PLEASE.")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    HC.OUT = OUT
    smalls = []
    for n, fn in (("A", cover_a), ("B", cover_b), ("C", cover_c)):
        img = fn()
        cv2.imwrite(os.path.join(OUT, f"cover_e01_{n}_v1.png"), img)
        smalls.append(HC.checks(f"e01_{n}", img))
    row = np.hstack([np.pad(cv2.resize(s, (240, 426), interpolation=cv2.INTER_NEAREST), ((10, 10), (10, 10), (0, 0)),
                            constant_values=255) for s in smalls])
    cv2.imwrite(os.path.join(OUT, "cover_e01_ABC_feed.png"), row)
    print("covers in", OUT)
