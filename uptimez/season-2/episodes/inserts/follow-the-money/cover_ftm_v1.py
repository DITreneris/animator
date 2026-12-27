"""Follow the Money: covers v1, three concepts (27 Dec, Tomas: "final 1080 /cover").
Built from the film's own paintings and Tomas's clips (this insert has no rig), each with its own camera, a plain wall
behind the title, and the season's title (gold Lilita One with a dark outline, ruby-tv/cover_hero_v1.title).
Every headline is a line spoken in this film.
  A  VERY POLITE.  the hidden handover at the poster: the Client's hand, Cain's hand from behind, his legs on tiptoe
     under his own grinning poster (emotion: greedy sneak; conflict: the public smile vs the hidden grab; object: the bag)
  B  BE POLITE.    Father's handshake with the Client over the bag on the desk (calm order vs a nervous man)
  C  NEVER MINE.   Suzan's tear (the record handshaker never shakes hers)
  python3 cover_ftm_v1.py [out dir]"""
import os
import sys
import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "covers")
sys.argv = sys.argv[:1]
sys.path.insert(0, os.path.join(HERE, "street"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "ruby-tv"))
import cairo
from ruby_tv_hero_lib import font, bgra, over     # cover_hero_v1 reads its own argv on import: its title and checks
import ftm_bag_clip_v1 as BC                       # are restated here unchanged (gold Lilita One, ink outline 22)

W, H = 1080, 1920
L = lambda f: cv2.resize(cv2.imread(os.path.join(HERE, f)), (W, H), interpolation=cv2.INTER_AREA)


GOLD = (0.99, 0.80, 0.25); INK = (0.13, 0.07, 0.07)


class HC:
    OUT = OUT

    @staticmethod
    def title(img, text, size=190, y=410):
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
        font(c, size, "Lilita One", 0); e = c.text_extents(text)
        x = (W - e.x_advance) / 2
        c.move_to(x, y); c.text_path(text)
        c.set_source_rgb(*INK); c.set_line_width(22); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
        c.set_source_rgb(*GOLD); c.fill()
        return over(img, bgra(s))

    @staticmethod
    def checks(name, img):
        small = cv2.resize(img, (120, 213), interpolation=cv2.INTER_AREA)
        feed = cv2.resize(small, (240, 426), interpolation=cv2.INTER_NEAREST)
        grid = img[240:1680].copy()
        ov = img.copy(); cv2.rectangle(ov, (0, 0), (W, 240), (255, 0, 255), -1); cv2.rectangle(ov, (0, 1670), (W, H), (0, 0, 255), -1)
        cv2.rectangle(ov, (940, 760), (W, 1720), (0, 140, 255), -1); ov = cv2.addWeighted(ov, 0.3, img, 0.7, 0)
        sheet = np.full((960, 540 * 2 + 240 + 405 + 40, 3), 245, np.uint8)
        sheet[:, :540] = cv2.resize(img, (540, 960)); sheet[:, 560:1100] = cv2.resize(ov, (540, 960))
        sheet[20:446, 1120:1360] = feed
        sheet[480:480 + 456, 1120:1120 + 342] = cv2.resize(grid, (342, 456))
        cv2.putText(sheet, "full", (10, 950), 0, 0.8, (0, 0, 0), 2); cv2.putText(sheet, "dead zones", (570, 950), 0, 0.8, (0, 0, 0), 2)
        cv2.putText(sheet, "120x213 (x2)", (1120, 470), 0, 0.6, (0, 0, 0), 2); cv2.putText(sheet, "grid 1080x1440", (1120, 955), 0, 0.6, (0, 0, 0), 2)
        cv2.imwrite(os.path.join(HC.OUT, f"cover_{name}_checks.png"), sheet)
        return small


def cam(img, z, cx, cy, tx, ty):
    M = np.float32([[z, 0, tx - z * cx], [0, z, ty - z * cy]])
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


def cover_a():
    fr = BC.frames()
    img = fr[int(BC.GRAB_T * 30) + 3].copy()        # both hands on the bag, Cain up on his toes
    img = cam(img, 1.0, 540, 960, 540, 960)
    out = HC.title(img, "VERY", size=150, y=470)
    return HC.title(out, "POLITE.", size=150, y=620)


def cover_b():
    img = L("office/ftm16/16c_E2_take1.jpg")
    out = cam(img, 2.05, 380, 1110, 540, 1180)        # Father, the Client and the bag fill the frame
    wall = out[300, 540].tolist()
    out[:560] = wall                                  # plain wall behind the title (the TV's frame is cut away)
    g = np.linspace(1, 0, 60)[:, None, None]
    out[560:620] = (np.array(wall) * g + out[560:620] * (1 - g)).astype(np.uint8)
    return HC.title(out, "BE POLITE.", size=165, y=470)


def cover_c():
    img = L("suzan/sz_C_tear.jpg")
    out = cam(img, 1.0, 540, 960, 540, 1160)          # her down 200 px, so the title sits on the wall above her hair
    bg = out[650, 100].tolist()                       # the studio's warm wall beside her
    out[:425] = bg                                    # the show's red bar and its line go (nothing behind the title)
    box = out[425:590, 0:300]                         # and the LIVE badge: its grey/white/red pixels only, her hair stays
    hsv = cv2.cvtColor(box, cv2.COLOR_BGR2HSV)
    badge = (hsv[..., 1] < 70) | ((hsv[..., 0] > 170) | (hsv[..., 0] < 5)) & (hsv[..., 1] > 150)
    badge = cv2.dilate(badge.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
    box[badge] = bg
    out[450:560, 22:266] = bg                         # the badge's dark frame (measured; her hair starts at x ~290)
    g = np.linspace(1, 0, 40)[:, None, None]
    out[425:465] = (np.array(bg) * g + out[425:465] * (1 - g)).astype(np.uint8)
    return HC.title(out, "NEVER MINE.", size=160, y=400)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    HC.OUT = OUT
    smalls = []
    for n, fn in (("A", cover_a), ("B", cover_b), ("C", cover_c)):
        img = fn()
        cv2.imwrite(os.path.join(OUT, f"cover_ftm_{n}_v1.png"), img)
        smalls.append(HC.checks(f"ftm_{n}", img))
    row = np.hstack([np.pad(cv2.resize(s, (240, 426), interpolation=cv2.INTER_NEAREST), ((10, 30), (10, 10), (0, 0)),
                            constant_values=255) for s in smalls])
    for i, t in enumerate("ABC"):
        cv2.putText(row, t, (20 + i * 260, 460), 0, 0.8, (0, 0, 0), 2)
    cv2.imwrite(os.path.join(OUT, "cover_ftm_ABC_feed.png"), row)
    print("covers in", OUT)
