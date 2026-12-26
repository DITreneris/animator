"""S2 E05 Mentioned: covers v1, three concepts (docs/rules-covers.md 0-2), drawn with the film's own figures through a cover camera, never a frame of the cut.
The season's gold title is imported from the HERO SAVES TWO cover, as E01's and E02's.
  A  BE LIKE ME.        Don reeling with MENTIONED on his forehead, Dr. Otto beside him starstruck under the rubble (Don's line; the picture answers it).
  B  NOBODY FINDS YOU.  Dr. Otto horrified by a big red 0 on the phone (Don's line).
  C  MENTIONED.         the blow itself: the stamp flat on Don's forehead, Pam unmoved (the title).
  python3 cover_e05_v1.py [out dir]"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "covers"); sys.argv = ["x"]; sys.path.insert(0, HERE)
import cv2, numpy as np
import e05_rough_v1 as R
S, SP, F, GA = R.S, R.SP, R.F, R.GA; W, H = 1080, 1920
sys.path.insert(0, os.path.join(HERE, "../../ruby-tv")); sys.argv = ["x", "/tmp", "/tmp", "/tmp"]
import cover_hero_v1 as HC


def ground(top=(170, 215, 250), low=(150, 190, 214)):
    """a plain lit wall: warm light from above"""
    q = np.linspace(0, 1, H)[:, None, None]; g = (np.float32(top) * (1 - q) + np.float32(low) * q) * np.ones((1, W, 1)); y, x = np.mgrid[0:H, 0:W]; l = np.exp(-(((x - 540) / 620) ** 2 + ((y - 900) / 760) ** 2))[..., None]; return np.clip(g + 26 * l, 0, 255).astype(np.uint8)


def figure(im, C, layers):
    """rig figures alone, on nothing, through the camera C"""
    sf = S.cairo.ImageSurface(S.cairo.FORMAT_ARGB32, W, H); c = S.cairo.Context(sf); c.scale(2, 2); c.translate(270, 480); c.scale(C[2], C[2]); c.translate(-C[0], -C[1]); k = S.kit.Ctx(c, 0)
    for l in layers: l(k)
    sf.flush(); return F.over(im, sf)


def two(im, a, b, size=190): return HC.title(HC.title(im, a, size=size, y=385), b, size=size, y=575)


def cover_a():
    im = ground(); o = S.act(S.dusty(*S.otto(49, cell=0, sticker=True)), 1, 1, .02); F.paste(im, o[0], o[1], 795, H + 6 - o[0].shape[0] * 1.72, 1.72)
    im = figure(im, (176, 308, 5.0), [S.whack(57, 1, (-76, -268), lean=-.03, x=158)]); return two(im, "BE LIKE", "ME.")


def cover_b():
    im = ground(); o = S.dusty(*S.otto(41, cell=0)); F.paste(im, o[0], o[1], 735, H + 6 - o[0].shape[0] * 1.78, 1.78)
    keep = S.find_tooth
    def zero(c, h, z=True):
        c.set_source_rgb(.965, .972, .985); c.paint(); c.select_font_face("Inter", 0, 1); c.set_font_size(h * .62); e = c.text_extents("0"); w = c.clip_extents(); c.move_to((w[0] + w[2]) / 2 - e.width / 2 - e.x_bearing, (w[1] + w[3]) / 2 + e.height / 2); c.set_source_rgb(.86, .12, .14); c.show_text("0")
    S.find_tooth = zero; kp = F.paste; F.paste = lambda *a, **k: None
    try: f = S.phone(0, True, 41); b = SP.render((190, 330, 3.0), (R.TV[0], R.TV[1] - 90, R.TV[2]), [])
    finally: S.find_tooth, F.paste = keep, kp
    m = (np.abs(f.astype(int) - b).max(2) > 9).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8)); n, lb, st, _ = cv2.connectedComponentsWithStats(m); m = (lb == 1 + np.argmax(st[1:, 4])).astype(np.uint8); a = cv2.GaussianBlur(m * 255, (0, 0), .8)[..., None] / 255.; M = np.float32([[.95, 0, -75], [0, .95, 430]]); im = (cv2.warpAffine(f, M, (W, H)) * cv2.warpAffine(a, M, (W, H))[..., None] + im * (1 - cv2.warpAffine(a, M, (W, H))[..., None])).astype(np.uint8)
    return two(im, "NOBODY", "FINDS YOU.", 170)


def cover_c():
    im = ground(); b, a = R.pam("mug/rest", 206); im = figure(im, (171, 280, 4.2), [b, a]); im = figure(im, (180, 313, 5.0), [S.whack(31, 0, (-2, -327), front=True, lean=.03, burst=True, x=158)]); return HC.title(im, "MENTIONED.", size=172, y=480)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); HC.OUT = OUT; Q = []
    for n, fn in (("A", cover_a), ("B", cover_b), ("C", cover_c)):
        im = fn(); cv2.imwrite(os.path.join(OUT, "cover_e05_%s_v1.png" % n), im); Q.append(HC.checks("e05_" + n, im)); cv2.imwrite("/tmp/rw/cv%s.png" % n, cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA))
    cv2.imwrite(os.path.join(OUT, "cover_e05_ABC_feed.png"), np.hstack([np.pad(cv2.resize(s, (240, 426), interpolation=cv2.INTER_NEAREST), ((10, 10), (10, 10), (0, 0)), constant_values=255) for s in Q]))
