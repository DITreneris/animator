"""Vale, Flora and Otto from Gemini order 31, seated in the painted rooms (vale_plates_v1), with the painted props.
    who(sheet, cell)               -> body above the table line, hands over the table, both on the 1024 cell
    scene(room, seats, tv, stage)  seats: [(name, x, scale)]   -> 1080x1920
    python3 vale_people_v1.py      -> work_people/ stills and the checks (exit 1 on a fault)
"""
import os, sys, functools, cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import vale_plates_v1 as R, vale_set_v2 as V
from vale_set_v2 import s2_tv, surf, over
G = os.path.join(H, "gemini", "people"); OUT = os.path.join(H, "work_people"); C = 1024
EL = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))
CAST = {"vale": ("31a_vale_talk.jpg", 0), "vale_mid": ("31a_vale_talk.jpg", 1), "vale_open": ("31a_vale_talk.jpg", 2), "vale_blink": ("31a_vale_talk.jpg", 3),
        "vale_press": ("31b_vale_moves_A.jpg", 0), "vale_dust": ("31b_vale_moves_B.jpg", 1), "vale_phone": ("31b_vale_moves_A.jpg", 2), "vale_welcome": ("31b_vale_moves_A.jpg", 3),
        "flora": ("31c_flora_table.jpg", 0), "flora_talk": ("31c_flora_table.jpg", 1), "flora_whisper": ("31c_flora_table.jpg", 2), "flora_gasp": ("31c_flora_table.jpg", 3),
        "otto": ("31d_otto_table.jpg", 0), "otto_talk": ("31d_otto_table.jpg", 1), "otto_tooth": ("31d_otto_table.jpg", 2), "otto_price": ("31d_otto_table.jpg", 3)}
PROPS = {"mic": ("31e_props_A.jpg", 0), "mug": ("31e_props_A.jpg", 1), "vase": ("31e_props_A.jpg", 2), "vase_gold": ("31e_props_A.jpg", 3), "bagels": ("31e_props_A.jpg", 4), "lion": ("31e_props_A.jpg", 5),
         "env1": ("31e_props_B.jpg", 6), "env2": ("31e_props_B.jpg", 7), "env3": ("31e_props_B.jpg", 8), "jar_gold": ("31e_extra_2.jpg", 0)}


def ground(im, seeds, tol):
    ff = np.zeros((im.shape[0] + 2, im.shape[1] + 2), np.uint8)
    for s in seeds:
        cv2.floodFill(im.copy(), ff, s, 0, (tol,) * 3, (tol,) * 3, cv2.FLOODFILL_MASK_ONLY | cv2.FLOODFILL_FIXED_RANGE | (255 << 8))
    return ff[1:-1, 1:-1] > 0


def smooth(m, k=11):
    """the ragged cut edge of the work frame, combed: the outline's own bumps averaged, one pixel in."""
    b = cv2.GaussianBlur(m.astype(np.float32), (k, k), 0); return np.clip((b - 0.56) * 5, 0, 1)


def rim(c, a, y0=0, w=9, y1=C):
    """no light fringe: whatever is paler than ink inside the outermost pixels of the cut becomes ink."""
    e = (cv2.erode((a > 0.5).astype(np.uint8), EL(w)) == 0) & (a > 0) & (c.min(2) > 60); e[:y0] = False; e[y1:] = False; o = c.copy(); o[e] = (26, 22, 30); return o


@functools.lru_cache(None)
def who(name):
    f, i = CAST[name]; s = cv2.resize(cv2.imread(os.path.join(G, f)), (2 * C, 2 * C), interpolation=cv2.INTER_AREA); y, x = divmod(i, 2); c = s[y * C:(y + 1) * C, x * C:(x + 1) * C].copy()
    g = cv2.cvtColor(c, cv2.COLOR_BGR2GRAY).astype(int)[:, 20:90].mean(1); T = 835 + int(np.argmin(g[835:865])); top = T - 5                                       # the table line as painted
    a = c[:top, 9:C - 9]; w = a.shape[1]; bg = ground(a, [(3, 60), (w - 4, 60), (3, top - 30), (w - 4, top - 30), (w // 2, 14)], 17)
    med = np.median(a[bg], 0); near = (np.abs(a.astype(int) - med).max(2) < 24).astype(np.uint8); near[: int(C * (.36 if name in ('vale_phone', 'vale_dust') else .52))] = 0
    n, lab, st, _ = cv2.connectedComponentsWithStats(near)
    for q in range(1, n):
        if st[q, 4] > 90:
            bg |= lab == q
    m = np.zeros((C, C), np.uint8); m[:top, 9:C - 9] = ~bg; m[:9] = 0; n, lab, st, _ = cv2.connectedComponentsWithStats(m); m = (lab == 1 + np.argmax(st[1:, 4])).astype(np.uint8)
    m[top:top + 12] = m[top - 1]; body = smooth(m)
    full = body.copy(); full[top - 1:] = body[top - 12]; c = rim(c, full, y1=top - 1)                                          # the waist cut is no outline
    p = c.astype(int); skin = ((p[..., 2] > 185) & (p[..., 2] - p[..., 0] > 40) & (p[..., 1] > 118)).astype(np.uint8); skin[: T - 70] = 0; skin = cv2.morphologyEx(skin, cv2.MORPH_OPEN, EL(5))
    solid = cv2.morphologyEx(skin, cv2.MORPH_CLOSE, EL(17)); hand = cv2.dilate(solid, EL(17)); hand[: T - 70] = 0
    n, lab, st, _ = cv2.connectedComponentsWithStats(hand)
    for q in range(1, n):
        if st[q, 1] + st[q, 3] < T + 12:                                                                                                                      # a hand in the air stays with the body
            hand[lab == q] = 0
    up = hand[:top].copy(); hand[:top] = up & (m[:top] > 0); hm = smooth(hand, 7); ink = (p.max(2) < 95) | (cv2.dilate(solid, EL(3)) > 0)                      # skin or ink, never the table's wood
    c = rim(c, hm, top + 12)
    wood = (~ink) & (hand > 0) & (np.arange(C)[:, None] >= top); c[wood] = (22, 24, 36)
    return np.dstack([c, (body * 255).astype(np.uint8)]), np.dstack([c, (hm * 255).astype(np.uint8)]), T


@functools.lru_cache(None)
def prop(name):
    f, i = PROPS[name]; s = cv2.resize(cv2.imread(os.path.join(G, f)), (1932, 1932), interpolation=cv2.INTER_AREA); y, x = divmod(i, 3); c = s[y * 632 + 52:y * 632 + 624, x * 630 + 54:x * 630 + 622]
    bg = ground(c, [(3, 3), (c.shape[1] - 4, 3), (3, c.shape[0] - 4), (c.shape[1] - 4, c.shape[0] - 4)], 9); near = np.abs(c.astype(int) - np.median(c[bg], 0)).max(2) < 12
    n, lab, st, _ = cv2.connectedComponentsWithStats(near.astype(np.uint8))
    if name in ("mic", "mug", "vase", "vase_gold"):
        for q in range(1, n):
            if st[q, 4] > 40:
                bg |= lab == q
    m = (~bg).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(m); m = np.isin(lab, [q for q in range(1, n) if st[q, 4] > 1500]).astype(np.uint8); x0, y0, w, h = cv2.boundingRect(m)
    return np.dstack([c, (smooth(m, 5) * 255).astype(np.uint8)])[y0:y0 + h, x0:x0 + w]


def lay(img, rgba, x, y, k, flip=False):
    """x: centre, y: bottom."""
    r = cv2.resize(rgba, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); r = r[:, ::-1] if flip else r; V.blit(img, r, int(x - r.shape[1] / 2), int(y - r.shape[0]))


def scene(room, seats, tv=None, stage=4, props=(), extra=None, on_air=True):
    guests = len(seats) - 1; base = R.load((room, 2 if guests > 1 else 1) if room == "podcast" else (room, stage)); E = R.EDGE[room] + 1
    base = R.closed_table(base, stage) if room == "living" and stage in (4, 5) else base; img = base.copy()
    if room == "podcast":
        b, s, c = surf(); V.glow(c, 540, 270, 470, (1.0, 0.36, 0.58), 0.26); V.neon(c, "WORD OF MOUTH", 152, 322, 101); V.rr(c, 440, 712, 200, 66, 12); V.fs(c, (0.86, 0.11, 0.14) if on_air else (0.24, 0.10, 0.12), 6)
        c.select_font_face("Lilita One"); c.set_font_size(48); e = c.text_extents("ON AIR"); c.move_to(540 - e.width / 2 - e.x_bearing, 762); c.set_source_rgb(*((1, 0.95, 0.90) if on_air else (0.46, 0.30, 0.31))); c.show_text("ON AIR"); s.flush(); img = over(img, b)
    if tv is not None:
        img = s2_tv.on_plate(img, tv, hang=room == "living", std=V.POD_TV if room == "podcast" else s2_tv.STD)
    cut = [(who(n), x, k) for n, x, k in seats]; order = sorted(range(len(cut)), key=lambda i: -cut[i][1]) if guests > 1 else range(len(cut))
    for i in order:
        (b, h, T), x, k = cut[i]; r = cv2.resize(b, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); V.blit(img, r[: int(T * k) + 6], int(x - C / 2 * k), E - int(round(T * k)))
    img[E:] = base[E:]
    if extra:
        extra(img)
    for i in order:
        (b, h, T), x, k = cut[i]; r = cv2.resize(h, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); V.blit(img, r, int(x - C / 2 * k), E - int(round(T * k)))
    for n, x, y, k in props:
        lay(img, prop(n), x, y, k)
    return img


def button(x, y):
    def f(img):
        b, s, c = surf(); c.save(); c.translate(x, y + 12); c.scale(1, .36); c.arc(0, 0, 40, 0, 7); c.restore(); V.fs(c, V.BRASS, 5); c.save(); c.translate(x, y); c.scale(1, .5); c.arc(0, 0, 27, 0, 7); c.restore(); V.fs(c, (0.88, .12, .15), 5); s.flush(); img[:] = over(img, b)
    return f


GIFTS = {2: ["jar"], 3: ["jar", "vase"]}
if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); bad = 0
    for n in CAST:
        b, h, T = who(n); hs = (h[..., 3] > 128).sum(); ok = 838 <= T <= 862 and hs > 2500 and b[:20, :, 3].max() == 0; bad += not ok; print(n, "line", T, "hand px", hs, "crown clear", "OK" if ok else "FAULT")
    card = V.V1.card(); show = cv2.imread(os.path.join(V.S2, "location-pack", "dentist", "tv", "tv_ruby_mention.png")); mic2 = [("mic", 588, 1486, .60), ("mic", 1000, 1486, .60)]
    F = {"P1_otto": scene("podcast", [("vale_open", 285, .84), ("otto", 790, .84)], card, props=mic2),
         "P2_flora_talks": scene("podcast", [("vale", 285, .84), ("flora_talk", 780, .90)], card, props=mic2),
         "S1_mic_on": scene("podcast", [("vale_press", 285, .84)], card, props=[("mug", 720, 1494, .34)] + mic2[:1], extra=button(261, 1474)),
         "S1_start": scene("podcast", [("vale", 285, .84)], card, props=[("mug", 720, 1494, .34)] + mic2[:1], extra=button(261, 1474), on_air=False),
         "S2_dust": scene("podcast", [("vale_dust", 285, .84)], card, props=mic2[:1]),
         "S3_phone": scene("living", [("vale_phone", 300, .78)], show, 1),
         "S4_welcome": scene("living", [("vale_welcome", 292, .78)], show, 4, props=[("vase", 640, 1500, .40), ("bagels", 880, 1512, .36)]),
         "L6_gossip": scene("living", [("vale_press", 262, .76), ("flora_gasp", 560, .80), ("otto_price", 850, .74)], show, 6, props=[("lion", 985, 1506, .36), ("jar_gold", 440, 1506, .34), ("vase_gold", 700, 1506, .40)])}
    for n, im in F.items():
        cv2.imwrite(os.path.join(OUT, n + ".png"), im)
    cv2.imwrite(os.path.join(OUT, "sheet.png"), np.hstack([x for i in F.values() for x in (cv2.resize(i, (405, 720), interpolation=cv2.INTER_AREA), np.full((720, 8, 3), 255, np.uint8))][:-1])); sys.exit(bool(bad))
