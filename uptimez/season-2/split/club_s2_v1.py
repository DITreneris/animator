"""Season 2: Father's club with a TV, split sketch v1 (grill 20 Dec: 1 A both ends + LIVE CALL; 2 A one set, two states;
3 A the TV over Father's booth, Don's press conference a separate shot in the same set; 4 A TV light + table lamp).
Built on the season-2 location pack's set B (sets/B_Fathers_club.md: burgundy room, the paired red neon, the buttoned
burgundy booth, 03_Club.png) and client_ps' booth colours (VELVET, VELVET_D, the tufting of booth_room). The TV is the
split's (split_s2_v1.tv, D's rules: 74 % wide, top 13 %), hung from the ceiling over the booth.
  warm   before E12: Father's club, warm room, the two red neon strips under the TV
  noir   from E12 (D24, D26): PAM-CAT neon on the bench top, cold TV light from above, a yellow lamp from below, haze
Cast: Father (dh_cast.father, seated, the table hides his legs) and his two silent bodyguards (dh_cast.guard).
  V1  the guards at the booth's ends, in front of the bench, flanking him
  V2  the guards a step behind him, closer in, smaller (depth): one block of three
The other end of the call: Ruby's studio (ruby_tv_hero_lib.ruby_wide) with Father on her set screen and the same band.
  python3 club_s2_v1.py <ruby still png> <out dir>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
STILL, OUT = sys.argv[1], sys.argv[2]
sys.argv = [sys.argv[0], STILL, OUT]
import rv_poses                                            # first: its rv_hands.setup() runs da_arms.setup() (Approved's order)
import split_s2_v1 as SP                                   # the TV, CE.setup()
import client_ps as cps
import dh_cast as dc
import dh_props as dp
import kit
from kit import Ctx
import math, cairo, cv2, numpy as np

W, H = 540, 960
TV_OUT = (70, 125, 400)                                    # as the cabinet: x 70-470, top 125 (frame units)
BENCH_TOP, SEAT_Y, TABLE_Y = 392, 640, 690              # the table hides him below the waist: seated
FATHER = (262, 792, 0.86)
GUARDS = {"V1": ((92, 800, 0.70), (404, 800, 0.70)), "V2": ((150, 770, 0.62), (376, 770, 0.62))}   # V2: a step behind him
GEMINI_FATHER = [False]                                   # opt-in: s2_hands' Gemini cut-out of his body and hands
LIVE_RED, LIVE_GREEN = (0.86, 0.12, 0.14), (0.20, 0.85, 0.35)
CONE_A, CONE_END = 0.18, 500                               # review 20 Dec: 0.30 -> 0.18 (-40 %), ends at the brows
NEON_DIM = 0.75                                            # review 20 Dec: PAM-CAT -25 %, under the TV
RUBY_Y0 = 486                                              # review 20 Dec: chin clear of the (thinner) LIVE CALL, his inset head whole
LAMP = (186, TABLE_Y)                                      # the brass lamp, between the left guard and him


def room(k, state):
    c = k.c
    g = cairo.LinearGradient(0, 0, 0, H)
    if state == "warm":
        g.add_color_stop_rgb(0, 0.24, 0.07, 0.08); g.add_color_stop_rgb(1, 0.12, 0.04, 0.04)
    else:
        g.add_color_stop_rgb(0, 0.07, 0.03, 0.07); g.add_color_stop_rgb(1, 0.03, 0.01, 0.04)
    c.set_source(g); c.rectangle(0, 0, W, H); c.fill()
    c.set_source_rgba(0, 0, 0, 0.35); c.rectangle(0, 0, W, 52); c.fill()                       # the ceiling's dark band
    for x in (90, 270, 450):                                                                    # three downlights (03_Club)
        c.set_source_rgba(1.0, 0.86, 0.55, 0.9 if state == "warm" else 0.35)
        c.save(); c.translate(x, 30); c.scale(1, 0.34); c.arc(0, 0, 22, 0, 2 * math.pi); c.restore(); c.fill()


def neon_line(k, y, x0=20, x1=W - 20, a=0.9):
    c = k.c
    for wd, al in ((26, 0.10), (14, 0.22), (5, a)):
        c.set_source_rgba(*dp.NEON, al); c.set_line_width(wd); c.set_line_cap(1)
        c.move_to(x0, y); c.line_to(x1, y); c.stroke()


def neon_text(k, txt, x, y, size, col=dp.NEON):
    c = k.c
    c.select_font_face("Lilita One", 0, 0); c.set_font_size(size); e = c.text_extents(txt)
    tx = x - e.width / 2 - e.x_bearing
    for wd, al in ((14, 0.12), (7, 0.25)):
        c.move_to(tx, y); c.text_path(txt); c.set_source_rgba(*col, al * NEON_DIM); c.set_line_width(wd); c.set_line_join(1); c.stroke()
    c.move_to(tx, y); c.text_path(txt); c.set_source_rgb(*[min(1, v * 0.55 + 0.45) * NEON_DIM for v in col]); c.fill()


def cat_ears(k, x, y, s, col=dp.NEON):
    """the Pam-Cat mark: two ears and a pair of eyes in neon tube, no text needed."""
    c = k.c
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-26, 8); c.line_to(-20, -18); c.line_to(-8, -6); c.curve_to(-3, -8, 3, -8, 8, -6)
    c.line_to(20, -18); c.line_to(26, 8); c.curve_to(14, 20, -14, 20, -26, 8)
    for wd, al in ((10, 0.15), (5, 0.35), (2.2, 1.0)):
        c.set_source_rgba(*col, al * NEON_DIM); c.set_line_width(wd); c.set_line_join(1); c.stroke_preserve()
    c.new_path()
    for ex in (-9, 9):
        c.set_source_rgba(1.0, 0.85, 0.30, NEON_DIM); c.save(); c.translate(ex, 2); c.scale(1, 0.5); c.arc(0, 0, 4.2, 0, 6.3)
        c.restore(); c.fill()
    c.restore()


def bench(k):
    """the buttoned burgundy bench back, front on (client_ps.booth_room's tufting), its seat line at SEAT_Y."""
    c = k.c
    x0, w, top = 14, W - 28, BENCH_TOP
    c.set_source_rgb(*cps.VELVET); c.rectangle(x0, top, w, SEAT_Y - top + 30); c.fill()
    g = cairo.LinearGradient(0, top, 0, top + 40); g.add_color_stop_rgba(0, 1, 1, 1, 0.10); g.add_color_stop_rgba(1, 1, 1, 1, 0)
    c.set_source(g); c.rectangle(x0, top, w, 40); c.fill()
    c.set_source_rgb(*cps.VELVET_D); c.set_line_width(3)
    for i in range(1, int(w / 80) + 1):
        xx = x0 + i * 80
        c.move_to(xx, top + 10); c.line_to(xx, SEAT_Y + 20); c.stroke()
        for yy in range(int(top + 36), int(SEAT_Y), 66):
            c.arc(xx, yy, 4, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(*cps.INK); c.set_line_width(3); c.rectangle(x0, top, w, SEAT_Y - top + 30); c.stroke()


def table(k, state):
    c = k.c
    kit.rect(k, -10, TABLE_Y, W + 20, 24, cps.TABLE, 4501, shadow=False, lw=2.4)
    c.set_source_rgb(*cps.TABLE_D); c.rectangle(-10, TABLE_Y + 24, W + 20, H - TABLE_Y); c.fill()
    c.set_source_rgb(0.72, 0.55, 0.20); c.rectangle(-10, TABLE_Y + 24, W + 20, 3); c.fill()                # the brass trim
    for px in range(0, W, 135):                                     # review 20 Dec: quiet panels (03_Club's bar front)
        kit.rect(k, px + 14, TABLE_Y + 46, 107, 150, (0.14, 0.085, 0.06), 4502, shadow=False, lw=1.4)
        c.set_source_rgba(1, 1, 1, 0.04); c.rectangle(px + 16, TABLE_Y + 48, 103, 6); c.fill()
    for gx in ((262, 344) if not GEMINI_FATHER[0] else (330, 360)):   # v1b: his folded hands own the table's middle                                                                                    # two glasses
        c.set_source_rgba(0.85, 0.90, 0.95, 0.55); c.move_to(gx - 9, TABLE_Y - 30); c.line_to(gx + 9, TABLE_Y - 30)
        c.line_to(gx + 7, TABLE_Y + 2); c.line_to(gx - 7, TABLE_Y + 2); c.close_path(); c.fill_preserve()
        c.set_source_rgb(*cps.INK); c.set_line_width(1.6); c.stroke()
        c.set_source_rgba(0.80, 0.50, 0.15, 0.85); c.rectangle(gx - 7, TABLE_Y - 12, 14, 13); c.fill()
    lx, ly = LAMP                                                                                            # the brass lamp
    c.set_source_rgb(0.62, 0.46, 0.18); c.rectangle(lx - 3, ly - 44, 6, 44); c.fill()
    c.save(); c.translate(lx, ly); c.scale(1, 0.3); c.arc(0, 0, 18, 0, 6.3); c.restore(); c.fill()
    c.move_to(lx - 24, ly - 40); c.line_to(lx + 24, ly - 40); c.line_to(lx + 14, ly - 68); c.line_to(lx - 14, ly - 68)
    c.close_path(); c.set_source_rgb(0.98, 0.80, 0.32) if state == "noir" else c.set_source_rgb(0.90, 0.66, 0.30)
    c.fill_preserve(); c.set_source_rgb(*cps.INK); c.set_line_width(2); c.stroke()


def tv_light(k):
    """noir: the screen's cold blue falling on the booth (a soft cone under the TV)."""
    c = k.c
    x, y, w = TV_OUT; h = (w - 14) * 9 / 16 + 14
    end = CONE_END                                                  # review 20 Dec: it fades out above the faces
    for i in range(6):                                              # six nested cones: soft edges, no hard trapezoid
        sp = i * 10
        g = cairo.LinearGradient(0, y + h, 0, end)
        g.add_color_stop_rgba(0, 0.35, 0.55, 1.0, CONE_A / 6); g.add_color_stop_rgba(1, 0.35, 0.55, 1.0, 0.0)
        c.move_to(x + 20 + sp, y + h); c.line_to(x + w - 20 - sp, y + h)
        c.line_to(W - 40 + sp - 30, end); c.line_to(40 - sp + 30, end); c.close_path()
        c.set_source(g); c.fill()


def lamp_light(k):
    """noir: the lamp's warm yellow from below, on the faces nearest it."""
    c = k.c
    lx, ly = LAMP
    g = cairo.RadialGradient(lx, ly - 54, 6, lx, ly - 54, 260)
    g.add_color_stop_rgba(0, 1.0, 0.82, 0.35, 0.30); g.add_color_stop_rgba(1, 1.0, 0.82, 0.35, 0.0)
    c.set_source(g); c.rectangle(0, 300, W, H - 300); c.fill()


def haze(k):
    c = k.c
    for (hx, hy, r, a) in ((120, 430, 150, 0.07), (420, 470, 170, 0.06), (280, 380, 200, 0.05)):
        g = cairo.RadialGradient(hx, hy, 0, hx, hy, r)
        g.add_color_stop_rgba(0, 0.80, 0.82, 0.95, a); g.add_color_stop_rgba(1, 0.80, 0.82, 0.95, 0)
        c.set_source(g); c.arc(hx, hy, r, 0, 6.3); c.fill()


def live_band(img, x, y, w, h, right=False, band=0.19):
    """the call band laid on a screen's picture (pixels): red strip, a green dot, LIVE CALL."""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(s)
    bh = h * band
    c.set_source_rgb(*LIVE_RED); c.rectangle(0, h - bh, w, bh); c.fill()
    c.select_font_face("Lilita One", 0, 0); c.set_font_size(bh * 0.66); e = c.text_extents("LIVE CALL")
    x0 = w - e.x_advance - bh * 1.45 if right else 0                       # right: clear of the anchor in front of it
    c.set_source_rgb(*LIVE_GREEN); c.arc(x0 + bh * 0.62, h - bh / 2, bh * 0.22, 0, 6.3); c.fill()
    c.set_source_rgb(1, 1, 1); c.move_to(x0 + bh * 1.05, h - bh / 2 + e.height / 2); c.show_text("LIVE CALL")
    lay = np.ndarray((h, w, 4), np.uint8, s.get_data()).copy()
    a = lay[..., 3:4].astype(np.float32) / 255
    img[y:y + h, x:x + w] = (img[y:y + h, x:x + w] * (1 - a) + lay[..., :3] * a).astype(np.uint8)


def ruby_call_pic():
    """the club TV's picture: the studio's 16:9 (hair to waist, the split's crop) with the call band."""
    im = cv2.imread(SP.STILL)
    pic = im[RUBY_Y0:RUBY_Y0 + 608].copy()                         # 16:9 of the studio end
    ph, pw = pic.shape[:2]
    live_band(pic, 0, 0, pw, ph, band=0.15)                         # thinner on the club TV: her chin shows
    return pic


def render(variant, state, cast=True, call=True):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W * 2, H * 2)
    c = cairo.Context(s); k = Ctx(c, 0); c.scale(2, 2)
    room(k, state)
    neon_line(k, 98, a=0.9 if state == "warm" else 0.55)                                   # the paired strip over the TV
    tx, ty, tw = TV_OUT
    SP.tv(k, tx + 7, ty + 7, tw - 14, ruby_call_pic() if call else SP.ruby_16x9(), hang=True)
    bench(k)
    if state == "warm":
        neon_line(k, BENCH_TOP - 14, 40, W - 40, a=0.85)
    else:
        neon_text(k, "PAM-CAT", 236, BENCH_TOP - 4, 30)
        cat_ears(k, 330, BENCH_TOP - 18, 0.62)
    if cast:
        g1, g2 = GUARDS[variant]
        if variant == "V2":                                                             # behind him: drawn first
            dc.guard(k, g1[0], g1[1], g1[2]); dc.guard(k, g2[0], g2[1], g2[2], flip=True)
        dc.father(k, FATHER[0], FATHER[1], FATHER[2], face="hard", look=(0, -0.6))
        if GEMINI_FATHER[0]:                                    # opt-in (v1b, 20 Dec): Gemini F1 body and hands
            import s2_hands as SH
            SH.paste_father(k, FATHER[0], FATHER[1], FATHER[2])
        if variant == "V1":
            dc.guard(k, g1[0], g1[1], g1[2]); dc.guard(k, g2[0], g2[1], g2[2], flip=True)
    if state == "noir":
        tv_light(k); lamp_light(k); haze(k)
    table(k, state)
    if cast and GEMINI_FATHER[0]:                                # his fingers over the table's edge
        import s2_hands as SH
        SH.paste_father(k, FATHER[0], FATHER[1], FATHER[2], below_table=True)
    if state == "warm":
        c.set_source_rgba(1.0, 0.70, 0.35, 0.10); c.rectangle(0, 0, W, H); c.fill()          # the warm room
    return np.ndarray((H * 2, W * 2, 4), np.uint8, s.get_data())[..., :3].copy()


def booth_crop(img):
    """Father's end, for Ruby's set screen: his head and shoulders against the velvet (a 384x330 box at 1080)."""
    fx, fy = FATHER[0] * 2, (FATHER[1] - 250) * 2
    w, h = 384 * 1.25, 330 * 1.25
    x0, y0 = int(fx - w / 2), int(fy - h / 2)
    return img[y0:y0 + int(h), x0:x0 + int(w)].copy()


def studio_end(club_img):
    """Ruby's studio (the hero film's wide, R01) with Father on her set screen and the same LIVE CALL band."""
    sys.path.insert(0, os.path.join(HERE, "..", "ruby-tv"))
    import ruby_tv_hero_lib as L
    L.SCR = (556, 430, 384, 330)                                                         # the hero cut's screen (v2.3)
    x, y, w, h = L.SCR
    lay = L.screen_layer("still", booth_crop(club_img))
    sc = cv2.resize(booth_crop(club_img), (w, h), interpolation=cv2.INTER_AREA)
    live_band(sc, 0, 0, w, h, right=True)
    lay[y:y + h, x:x + w, :3] = sc
    return L.ruby_wide("R01", screen=lay, live=True)


def checks(img):
    return SP.checks(img)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    tiles = []
    # both ends at once: the studio end is made from a first club pass, then the club TV shows that studio end
    # (Ruby, and on her set screen Father, both under LIVE CALL)
    end = studio_end(render("V1", "noir"))
    end_png = os.path.join(OUT, "club_s2_v1_call_studio_end.png")
    cv2.imwrite(end_png, end)
    SP.STILL = end_png
    for v, st in (("V1", "warm"), ("V1", "noir"), ("V2", "noir")):
        img = render(v, st)
        cv2.imwrite(os.path.join(OUT, f"club_s2_v1_{v}_{st}.png"), img)
        tiles.append(cv2.resize(checks(img), (540, 960)))
    tiles.append(cv2.resize(end, (540, 960)))
    clean = [cv2.resize(cv2.imread(os.path.join(OUT, f"club_s2_v1_{v}_{st}.png")), (540, 960))
             for v, st in (("V1", "warm"), ("V1", "noir"), ("V2", "noir"))]
    cv2.imwrite(os.path.join(OUT, "club_s2_v1_clean.png"), np.hstack(clean + [cv2.resize(end, (540, 960))]))
    cv2.imwrite(os.path.join(OUT, "club_s2_v1_checks.png"), np.hstack(tiles))
    print("wrote", OUT)
