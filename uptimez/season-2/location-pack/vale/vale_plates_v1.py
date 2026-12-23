"""Mr. Vale's rooms on the Gemini paints (order 30, 22 Dec). Same marks and props as vale_set_v2; the painted room is the
back layer, everything from the table's back edge down is laid again over the people.
    scene("podcast", people, tv)          one guest -> 30a, two -> 30b
    scene("living", people, tv, stage)    all six stages (2 = one guest, 3 = two)
    python3 vale_plates_v1.py  -> work_plates/ and the measurements (exit 1 if a table line moved more than 6 px)
"""
import os, sys
import cairo, cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import vale_set_v2 as V
from vale_set_v2 import W, HH, s2_tv, over, surf, fs
G = os.path.join(H, "gemini"); OUT = os.path.join(H, "work_plates")
FILES = {("podcast", 1): "30a_podcast_one.jpg", ("podcast", 2): "30b_podcast_two.jpg", ("living", 1): "30c_living_1.jpg", ("living", 2): "30d_living_2.png", ("living", 3): "30d_living_3.png", ("living", 4): "30e_living_4.jpg", ("living", 5): "30f_living_5.jpg", ("living", 6): "30g_living_6.png"}
EDGE = {"podcast": 1438, "living": 1461}              # the table's back edge as painted, at 1080x1920
LIP = {"podcast": 1438, "living": 1517}               # the front edge of the top (the living room's top is seen from above)


def load(key):
    return cv2.resize(cv2.imread(os.path.join(G, FILES[key])), (W, HH), interpolation=cv2.INTER_AREA)


def closed_table(img, stage):
    """4 and 5 came back with an open table: the seated people would have no legs under it. A panel closes the front."""
    b, s, c = surf(); x0, x1, y0, y1 = 42, 1038, 1561, 1801
    wood = img[1650, 60][::-1] / 255.0; dark = tuple(wood * 0.72); wood = tuple(wood)
    c.rectangle(x0, y0, x1 - x0, y1 - y0); fs(c, wood, 6)
    c.rectangle(x0 + 4, y0 + 3, x1 - x0 - 8, 26); c.set_source_rgba(*dark, 0.8); c.fill()
    for x in range(x0 + 124, x1 - 40, 124):
        c.move_to(x, y0 + 4); c.line_to(x, y1 - 4); c.set_source_rgb(*dark); c.set_line_width(5); c.stroke()
    c.rectangle(x0 + 22, y1 - 40, x1 - x0 - 44, 9 if stage < 5 else 13); c.set_source_rgb(*V.BRASS); c.fill()
    if stage >= 5:
        for x in (x0, x1 - 60):
            c.rectangle(x, y0, 60, 34); fs(c, V.BRASS, 5); c.rectangle(x, y1 - 34, 60, 34); fs(c, V.BRASS, 5)
    s.flush(); return over(img, b)


def shift(layer, dy):
    return cv2.warpAffine(layer, np.float32([[1, 0, 0], [0, 1, dy]]), (W, HH))


def scene(room, people=(), tv=None, stage=4):
    marks = [m for m, _ in people]; base = load((room, 2 if "g1" in marks else 1) if room == "podcast" else (room, stage))
    if room == "living" and stage in (4, 5):
        base = closed_table(base, stage)
    img = base.copy()
    if room == "podcast":
        b, s, c = surf(); V.glow(c, 540, 270, 470, (1.0, 0.36, 0.58), 0.26); V.neon(c, "WORD OF MOUTH", 152, 322, 101)
        V.rr(c, 440, 712, 200, 66, 12); fs(c, (0.86, 0.11, 0.14), 6); c.select_font_face("Lilita One"); c.set_font_size(48); e = c.text_extents("ON AIR")
        c.move_to(540 - e.width / 2 - e.x_bearing, 762); c.set_source_rgb(1, 0.95, 0.90); c.show_text("ON AIR"); s.flush(); img = over(img, b)
    if tv is not None:
        img = s2_tv.on_plate(img, tv, hang=room == "living", std=V.POD_TV if room == "podcast" else s2_tv.STD)
    E = EDGE[room]
    for m, f in people:
        im, x0, y0, line = V.place(f, room, m); keep = E + 8 - y0; V.blit(img, im[:min(keep, im.shape[0])], x0, y0)
    img[E:] = base[E:]
    if room == "podcast":
        for m, f in people:
            if f["hands"] is not None:
                im, x0, y0, line = V.place(dict(f, im=f["hands"]), room, m); up = int(52 * im.shape[0] / f["im"].shape[0]); V.blit(img, im[line - up:], x0, y0 + line - up)
        return over(img, V.podcast_top(marks, all(m == "vale" or f["hands"] is None for m, f in people)))
    return over(img, shift(V.living_top(stage, marks), -38))


def table_line(img, near, x0=420, x1=640):
    """the strongest dark horizontal line within 40 px of where the table should start."""
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32)[near - 40:near + 40, x0:x1].mean(1); return near - 40 + int(np.argmin(cv2.GaussianBlur(g[:, None], (1, 5), 0)))


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); bad = 0
    for k in FILES:
        y = table_line(load(k), EDGE[k[0]]); ok = abs(y - EDGE[k[0]]) <= 6; bad += not ok; print(k, "table back edge", y, "expected", EDGE[k[0]], "OK" if ok else "MOVED")
    a, b = load(("podcast", 1)).astype(int), load(("podcast", 2)).astype(int); d = np.abs(a - b).max(2)
    print("30a vs 30b: pixels changed outside the guest chairs %.2f %%" % (100 * (np.delete(d, np.s_[530:1080], 1) > 24).mean()), "| above them %.2f %%" % (100 * (d[:1100] > 24).mean()))
    a, b = load(("living", 4)).astype(int), load(("living", 5)).astype(int); d = np.abs(a - b).max(2)[1150:1440, 180:900]; print("30e vs 30f: sofa changed %.2f %%" % (100 * (d > 24).mean()))
    P = V.cast(); C = V.V1.card(); show = cv2.imread(os.path.join(V.S2, "location-pack", "dentist", "tv", "tv_ruby_mention.png"))
    F = {"P1": scene("podcast", [("vale", P["vale"]), ("solo", P["otto"])], C), "P2": scene("podcast", [("vale", P["vale"]), ("g1", P["flora"]), ("g2", P["benny"])], C),
         "L1": scene("living", [("vale", P["vale_rest"]), ("solo", P["ruby"])], show, 1), "L2": scene("living", [("vale", P["vale_rest"]), ("solo", P["flora"])], show, 2),
         "L3": scene("living", [("vale", P["vale_rest"]), ("g1", P["ruby"]), ("g2", P["flora"])], show, 3), "L4": scene("living", [("vale", P["vale_rest"]), ("solo", P["benny_rest"])], show, 4),
         "L5": scene("living", [("vale", P["vale_rest"]), ("g1", P["ruby"]), ("g2", P["flora"])], show, 5),
         "L6": scene("living", [("vale", P["vale_rest"]), ("g1", P["ruby"]), ("g2", P["flora"])], show, 6)}
    for n, im in F.items():
        cv2.imwrite(os.path.join(OUT, n + ".png"), im)
    cv2.imwrite(os.path.join(OUT, "sheet.png"), np.hstack([np.hstack([cv2.resize(i, (450, 800), interpolation=cv2.INTER_AREA), np.full((800, 10, 3), 255, np.uint8)]) for i in F.values()])[:, :-10])
    sys.exit(1 if bad else 0)
