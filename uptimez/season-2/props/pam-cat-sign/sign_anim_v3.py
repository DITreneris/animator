"""A2 v3 after the 7.5/10 review: chains drawn in code from the canopy (they shorten as the hoop rises, fall after it),
a tilt through two squashed poses into the flat fallen piece, the old sign stays on the pavement in shot 2 (crest gone),
a dark burgundy backing disc behind the neon (the door handles no longer show through), one eye lights late (a wink).
Only the sign; characters are Tomas's clips. 30 fps."""
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageOps
import cv2

FPS = 30
PLATE = Image.open("ref_door_closed.png").convert("RGB"); W, H = PLATE.size
CANOPY = Image.new("L", (W, H), 0)
ImageDraw.Draw(CANOPY).polygon([(26, 148), (1054, 148), (1054, 362), (947, 468), (133, 468), (26, 362)], fill=255)
S = 1.25; CX = W // 2; CANOPY_Y = 468; FLOOR = 1575
CHAIN_X = ((48, 82), (354, 388))                                   # chain columns in the pieces (unscaled)

def load(n):
    return np.array(Image.open(f"gem/hoop_{n}.png")).copy()

def strip_chains(a, attach):
    for x0, x1 in CHAIN_X:
        a[:attach, x0:x1, 3] = 0
    return a

raw = load("whole")
TILE = Image.fromarray(raw[60:120, 48:82])                         # two links of the painted chain
def chain_strip(length):
    length = max(1, int(length)); t = TILE.resize((int(TILE.width * S), int(TILE.height * S)), Image.LANCZOS)
    out = Image.new("RGBA", (t.width, length), (0, 0, 0, 0))
    for y in range(length - t.height, -t.height, -t.height):       # tiled up from the attach point
        out.paste(t, (0, y), t)
    return out

P = {"whole": strip_chains(load("whole"), 262), "cat_off": strip_chains(load("cat_off"), 268), "cat_on": strip_chains(load("cat_on"), 268)}
ATTACH = {"whole": 266, "cat_off": 276, "cat_on": 276}
# backing disc behind the neon (unscaled piece coords; hoop inner disk measured: centre 218,445, R 212 -> inner ~166)
for k in ("cat_off", "cat_on"):
    a = P[k]; disc = np.zeros(a.shape[:2], np.uint8); cv2.circle(disc, (218, 445), 170, 255, -1)
    bg = np.zeros_like(a); bg[..., 0], bg[..., 1], bg[..., 2], bg[..., 3] = 62, 14, 24, disc
    al = a[..., 3:4] / 255.0
    a[..., :3] = (a[..., :3] * al + bg[..., :3] * (1 - al)).astype(np.uint8); a[..., 3] = np.maximum(a[..., 3], disc)
    P[k] = a
m = np.zeros(P["cat_on"].shape[:2], np.float32); cv2.ellipse(m, (259, 449), (30, 19), 0, 0, 360, 1, -1)
m = cv2.GaussianBlur(m, (0, 0), 3)[..., None]                       # screen-right eye still off, feathered, no box
off = P["cat_off"].astype(np.float32); off[..., 1] = np.minimum(off[..., 1], np.maximum(off[..., 0], off[..., 2]))
WINK = (P["cat_on"] * (1 - m) + off * m).astype(np.uint8)
P["wink"] = WINK
c = load("crest_off"); n, L, st, _ = cv2.connectedComponentsWithStats((c[..., 3] > 60).astype(np.uint8))
loose = [i for i in range(1, n) if st[i, 0] > 400][0]
c[cv2.dilate((L == loose).astype(np.uint8), np.ones((15, 15), np.uint8)) > 0, 3] = 0   # the knocked-off crest and its soft halo
P["fallen_bare"] = c
P["fallen"] = load("fallen")
cr = Image.open("gem/hoop_crest.png"); k_ = 145 / cr.width
P["crest_small"] = np.array(cr.resize((145, int(cr.height * k_)), Image.LANCZOS))
IMG = {k: Image.fromarray(v).resize((int(v.shape[1] * S), int(v.shape[0] * S)), Image.LANCZOS) for k, v in P.items()}
TOP = 490 - int(135 * S)

HANG, DROP = 15, 15                       # hang 0.5 s, then the chains let go
G = 19.5
def fall_dy(t): return 0.5 * G * t * t
HOOP_BOTTOM = TOP + IMG["whole"].height   # the CLUB bar's bottom while hanging
T_HIT = math.sqrt(2 * (FLOOR - HOOP_BOTTOM) / G)   # frames from release to the bar touching the pavement
LAND = DROP + int(math.ceil(T_HIT))
CUT, RISE_END, FLICK0 = LAND + 14, LAND + 14 + 30, LAND + 14 + 40
FLICK = {0: 1, 1: 1, 2: 0, 3: 0, 4: 1, 5: 0, 6: 1, 7: 1, 8: 1}
END = FLICK0 + 30

LAYER = False                              # True: the sign alone on clear ground (for Tomas's compositing)
SHAKE = {}

PART = None                                 # None: all; "back": what lies behind Pam; "front": the rest
_SPLIT = {}

def ring_split(src):
    """the fallen ring's middle row: the centre of its hole (the enclosed clear area)"""
    key = (src.size, src.tobytes()[::4096])
    if key not in _SPLIT:
        a = (np.array(src)[..., 3] < 60).astype(np.uint8)
        n, L, st, cen = cv2.connectedComponentsWithStats(a)
        h, w = a.shape
        inner = [i for i in range(1, n) if st[i, 0] > 0 and st[i, 1] > 0 and st[i, 0] + st[i, 2] < w and st[i, 1] + st[i, 3] < h]
        _SPLIT[key] = int(cen[max(inner, key=lambda i: st[i, 4])][1]) if inner else h // 2
    return _SPLIT[key]

def put(img, src, pos, role=None):
    if PART is not None:
        if role == "ring":
            a = np.array(src).copy(); sp = ring_split(src)
            if PART == "back": a[sp:, :, 3] = 0
            else: a[:sp, :, 3] = 0
            src = Image.fromarray(a)
        elif (role == "back") != (PART == "back"):
            return
    x, y = int(pos[0]), int(pos[1])
    if img.mode == "RGBA":
        tmp = Image.new("RGBA", img.size, (0, 0, 0, 0)); tmp.paste(src, (x, y)); img.alpha_composite(tmp)
    else:
        img.paste(src, (x, y), src)

def cover(img):
    if img.mode == "RGBA":                 # chains go up behind the canopy: clear them there
        a = np.array(img); a[..., 3][np.array(CANOPY) > 0] = 0; img.paste(Image.fromarray(a))
    else:
        img.paste(PLATE, (0, 0), CANOPY)

def paste_hanging(img, key, dy, ang, chain_top=None, chain_len=None):
    src = IMG[key]; pw, ph = src.size
    cv = Image.new("RGBA", (pw * 3, ph * 3), (0, 0, 0, 0)); cv.paste(src, (pw, ph))
    rot = cv.rotate(ang, resample=Image.BICUBIC, center=(pw * 1.5, ph))
    ox, oy = int(CX - pw * 1.5), int(TOP + dy - ph)
    ay = ATTACH["whole" if key == "whole" else "cat_off"] * S
    for x0, x1 in CHAIN_X:
        lx = (x0 + x1) / 2 * S - pw / 2                              # chain x relative to the pivot
        r = math.radians(-ang); px = lx * math.cos(r) - (ay) * math.sin(r); py = lx * math.sin(r) + ay * math.cos(r)
        bx, by = CX + px, TOP + dy + py
        top = CANOPY_Y - 40 if chain_top is None else chain_top + dy
        if chain_len is not None: top = by - chain_len
        if by - top > 2:
            st_ = chain_strip(by - top); put(img, st_, (int(bx - st_.width / 2), int(top)))
    put(img, rot, (ox, oy))

def frame(f):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0)) if LAYER else PLATE.copy(); shake = 0; neon = 0
    if f >= CUT:
        k = f - CUT
        if f >= FLICK0: neon = FLICK.get(f - FLICK0, 1)
        if neon and not LAYER:
            yy, xx = np.mgrid[:H, :W]; d = np.hypot(xx - CX, (yy - 820) * 0.8)
            gp = np.clip(1 - d / 700, 0, 1) ** 1.6 * 0.42; red = np.array([255, 40, 70], np.float32)
            a = np.array(img).astype(np.float32); a = a * (1 - gp[..., None]) + red * gp[..., None]; img = Image.fromarray(a.clip(0, 255).astype(np.uint8))  # plain alpha-over = the wash layer
        fb = IMG["fallen_bare"]; put(img, fb, (CX - fb.width // 2 - 40, FLOOR - fb.height + 12), "ring")   # the old hoop stays down
        t = min(1, k / 30.0); e = 1 - (1 - t) ** 3
        dy = (1 - e) * 900; ang = 2.6 * math.exp(-4 * t) * math.sin(4 * math.pi * t) if f < RISE_END + 10 else 0.5 * math.sin(2 * math.pi * (f - RISE_END) / 30)
        key = "cat_off"
        if neon: key = "wink" if f - FLICK0 < 15 and f - FLICK0 >= 6 else "cat_on"
        paste_hanging(img, key, dy, ang)
        cover(img)
        return img
    if f < DROP:
        paste_hanging(img, "whole", 0, 1.2 * math.sin(2 * math.pi * f / 30)); cover(img); return img
    t = f - DROP
    hang_len = (ATTACH["whole"] * S) + TOP - (CANOPY_Y - 40)
    if f < LAND - 2:                                                 # free fall, the chains fall with it, whole length
        paste_hanging(img, "whole", fall_dy(t), 0, chain_len=hang_len); cover(img); return img
    if f < LAND:                                                     # tilting back onto the pavement: two squashed poses
        sy = (0.72, 0.48)[f - (LAND - 2)]                            # only the ring foreshortens: crest and plate stay rigid
        src = P["whole"]; hh = src.shape[0]
        crest = src.copy(); yy_, xx_ = np.mgrid[:hh, :src.shape[1]]
        cm = np.clip((np.hypot(xx_ - 218, yy_ - 212) < 92) * np.clip((282 - yy_) / 10.0, 0, 1), 0, 1)   # the lion only, soft foot
        crest[..., 3] = (crest[..., 3] * cm).astype(np.uint8)
        plate = src.copy(); plate[:612] = 0
        ring = src.copy(); ring[612:] = 0; ring[:250] = 0
        for x0, x1 in CHAIN_X: ring[:300, x0 - 12:x1 + 12] = 0           # no chain stubs on a falling ring
        nn, LL, stt, _ = cv2.connectedComponentsWithStats((ring[..., 3] > 40).astype(np.uint8))
        for i_ in range(1, nn):
            if stt[i_, 4] < 2000: ring[LL == i_, 3] = 0               # loose link bits left by the cut
        def im(a): return Image.fromarray(a).resize((int(a.shape[1] * S), int(a.shape[0] * S)), Image.LANCZOS)
        R, C, Pl = im(ring), im(crest), im(plate)
        ox = CX - R.width // 2; bottom = FLOOR                      # the plate's bottom rests on the pavement
        put(img, Pl, (ox, int(bottom - Pl.height)))
        ring_band = R.crop((0, int(250 * S), R.width, int(612 * S)))  # ring incl. its top under the lion
        sq = ring_band.resize((R.width, max(1, int(ring_band.height * sy))), Image.LANCZOS)
        ring_top = bottom - (hh - 612) * S - sq.height
        put(img, sq, (ox, int(ring_top)), "ring")
        put(img, Pl, (ox, int(bottom - Pl.height)))
        put(img, C, (ox, int(ring_top - 250 * S)), "back")
        cover(img); return img
    k = f - LAND
    b = {0: 0, 1: -16, 2: -20, 3: -12, 4: 0, 5: -4}.get(k, 0)
    fb = IMG["fallen_bare"]; fx, fy = CX - fb.width // 2 - 40, int(FLOOR - fb.height + 12 + b)   # same place as in shot 2
    put(img, fb, (fx, fy), "ring")
    cs = IMG["crest_small"]; mx_, my_ = fx + 300 * S, fy + 62 * S          # the crest on its mount (piece coords 300, 62)
    TIP = LAND + 7
    if f < TIP:
        put(img, cs, (int(mx_ - cs.width / 2), int(my_ - cs.height / 2)), "back")
    else:                                                             # tips off to the left, flies out where Don stands
        t = f - TIP
        ang = min(40, 14 * (t + 1)) + max(0, t - 2) * 25
        x = mx_ - (0 if t < 2 else (t - 1) ** 1.6 * 70)
        y = my_ - (0 if t < 2 else 120 * math.sin(min(math.pi, (t - 1) / 5 * math.pi)) - (t - 1) * 10)
        r = cs.rotate(ang, expand=True, resample=Image.BICUBIC)
        put(img, r, (int(x - r.width / 2), int(y - r.height / 2)))
    for x0, x1 in CHAIN_X:                                           # loose chain pieces: fall, hit, lie down, stay
        side = -1 if x0 < 200 else 1
        bx = CX + ((x0 + x1) / 2 * S - IMG["whole"].width / 2) * 1.15
        piece = chain_strip(110)
        if True:
            ang = {0: 25, 1: 60, 2: 85}.get(k, 90) * side
            r = piece.rotate(ang, expand=True, resample=Image.BICUBIC)
            put(img, r, (int(bx - r.width / 2 + side * 40), int(FLOOR - 40 - r.height / 2 - (60 if k == 0 else 0))))
    shake = {0: 12, 1: -8, 2: 4}.get(k, 0)
    cover(img)
    SHAKE[f] = shake
    if shake and not LAYER: img = img.transform(img.size, Image.AFFINE, (1, 0, 0, 0, 1, -shake), resample=Image.BILINEAR)
    return img

if __name__ == "__main__":
    os.makedirs("frames3", exist_ok=True)
    from PIL import ImageDraw as D
    pick = list(range(0, DROP, 3)) + list(range(DROP, LAND + 8)) + [LAND + 12] + list(range(CUT, RISE_END + 10, 3)) + list(range(FLICK0, FLICK0 + 16)) + [END - 1]
    tiles = []
    for f in pick:
        im = frame(f); im.save(f"frames3/f{f:03d}.png"); tiles.append((f, im.resize((216, 384), Image.LANCZOS)))
    cols = 12; rows = (len(tiles) + cols - 1) // cols
    sh = Image.new("RGB", (cols * 220, rows * 410), (20, 14, 12)); d = D.Draw(sh)
    for i, (f, t) in enumerate(tiles):
        x, y = (i % cols) * 220, (i // cols) * 410
        sh.paste(t, (x + 2, y + 2)); d.text((x + 6, y + 390), "%s f%d %.2fs" % ("shot1" if f < CUT else "shot2", f, f / FPS), fill=(255, 230, 180))
    sh.save("sign_anim_strip_v3.png"); print("LAND", LAND, "CUT", CUT, "FLICK0", FLICK0, "END", END, "tiles", len(tiles))
