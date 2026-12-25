"""The politician of the 5th floor and his family (Word of Mouth, Tomas 23 Dec 14:40): the work sheet. Ours first, Gemini paints over it (order 40).
   He is invented: red from one side, blue from the other, a hair wave with a life of its own; no party, no country, nobody's likeness.
     python3 politician_family_s2.py -> /tmp/fam/{sheet,work_him,work_home,secret}.png"""
import os, math, cairo
INK = (.13, .09, .09); OUT = os.environ.get("FAM_OUT", "/tmp/fam"); os.makedirs(OUT, exist_ok=True)
RED, REDD, BLUE, BLUED, PUR, PURD = (.80, .16, .18), (.62, .10, .13), (.16, .33, .66), (.10, .22, .48), (.46, .22, .56), (.34, .15, .43)
SK, SKD = (.95, .77, .65), (.85, .62, .50); LSK, LSKD = (.80, .56, .40), (.68, .44, .30); HAIR, HAIRD = (.86, .87, .89), (.64, .66, .71); WHITE = (.99, .98, .95)


class P:
    def __init__(s, W, H, bg=(.86, .86, .90)):
        s.s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); s.c = cairo.Context(s.s); s.c.set_source_rgb(*bg); s.c.paint(); s.c.set_line_join(1); s.c.set_line_cap(1)
    def f(s, col, lw=7):
        s.c.set_source_rgb(*col); s.c.fill_preserve(); s.c.set_source_rgb(*INK); s.c.set_line_width(lw); s.c.stroke()
    def poly(s, pts, col, lw=7):
        s.c.move_to(*pts[0]); [s.c.line_to(*q) if len(q) == 2 else s.c.curve_to(*q) for q in pts[1:]]; s.c.close_path(); s.f(col, lw)
    def el(s, x, y, a, b, col, lw=7):
        s.c.save(); s.c.translate(x, y); s.c.scale(a, b); s.c.arc(0, 0, 1, 0, 7); s.c.restore(); s.f(col, lw) if lw else (s.c.set_source_rgb(*col), s.c.fill())
    def ln(s, pts, lw=7, col=INK):
        s.c.move_to(*pts[0]); [s.c.line_to(*q) if len(q) == 2 else s.c.curve_to(*q) for q in pts[1:]]; s.c.set_source_rgb(*col); s.c.set_line_width(lw); s.c.stroke()
    def limb(s, pts, w, col):
        s.ln(pts, w + 13, INK); s.ln(pts, w, col)
    def text(s, x, y, t, size=34, col=INK, w=0, face="Inter"):
        s.c.select_font_face(face, 0, w); s.c.set_font_size(size); s.c.set_source_rgb(*col); s.c.move_to(x - s.c.text_extents(t).x_advance / 2, y); s.c.show_text(t)
    def hand(s, x, y, col, flip=1, k=1.):
        """a plain hand hanging down, thumb to the body: to be repainted."""
        s.c.save(); s.c.translate(x, y); s.c.scale(flip * k, k); s.poly([(-20, -14), (-28, 10, -26, 34, -18, 52), (-10, 62, 14, 62, 20, 50), (26, 30, 24, 8, 18, -14)], col, 6); s.poly([(16, -4), (34, 6, 38, 24, 30, 36), (22, 36, 18, 26, 14, 18)], col, 6); [s.ln([(q, 38), (q, 56)], 4) for q in (-8, 4)]; s.c.restore()
    def eye(s, x, y, r, dx=0, dy=0, lid=0., skin=SK, lash=0):
        s.el(x, y, r, r, (1, 1, 1), 6); s.el(x + dx, y + dy, r * .36, r * .36, INK, 0); s.el(x + dx + r * .12, y + dy - r * .14, r * .10, r * .10, (1, 1, 1), 0)
        if lid:
            s.c.save(); s.c.rectangle(x - r - 6, y - r - 6, 2 * r + 12, 2 * r * lid + 6); s.c.clip(); s.el(x, y, r, r, skin, 6); s.c.restore(); h = y - r + 2 * r * lid; q = math.sqrt(max(0, r * r - (h - y) ** 2)); s.ln([(x - q, h), (x + q, h)], 6)
        for i in range(lash):
            a = -2.7 + i * .32 if x < 0 else -.45 - i * .32; s.ln([(x + r * math.cos(a), y + r * math.sin(a)), (x + (r + 15) * math.cos(a), y + (r + 15) * math.sin(a))], 5)


def him(p, x, feet, turn=0, home=False, up=0, k=1.):
    """turn -1: his blue side to us, +1: the red one, 0: both."""
    c = p.c; c.save(); c.translate(x, feet); c.scale(k, k); sp = turn * -78                              # where the two halves meet
    if home:
        for sx in (-1, 1):
            p.poly([(sx * 14, -250), (sx * 62, -250), (sx * 56, -40), (sx * 18, -40)], (.93, .93, .95)); p.el(sx * 44, -22, 48, 22, PURD)
        p.poly([(-120, -610), (-150, -200), (150, -200), (120, -610)], PUR); p.poly([(-46, -625), (0, -420), (46, -625)], WHITE, 6)
        for sx in (-1, 1):
            p.limb([(sx * 128, -580), (sx * 176, -480, sx * 176, -400, sx * 160, -330)], 62, PUR); p.hand(sx * 160, -300, SK, -sx, 1.05); p.poly([(sx * 44, -632), (sx * 84, -600), (sx * 6, -370), (0, -412)], PURD, 6)
        p.poly([(-138, -392), (138, -392), (142, -356), (-142, -356)], PURD, 6); p.ln([(20, -360), (34, -270)], 12, PURD); p.ln([(-6, -360), (-16, -290)], 12, PURD)
    else:
        for sx, col in ((-1, BLUED), (1, REDD)):
            col = (BLUED if turn < 0 else REDD if turn > 0 else col); p.poly([(sx * 6, -330), (sx * 92, -330), (sx * 76, -36), (sx * 16, -36)], col); p.poly([(sx * 8, -36), (sx * 78, -36), (sx * 104, -8), (sx * 104, 2), (sx * 8, 2)], (.12, .10, .12))
        for sx in (-1, 1):
            col = BLUE if (turn < 0 or (turn == 0 and sx < 0)) else RED; p.limb([(sx * 122, -566), (sx * 180, -490, sx * 180, -400, sx * 164, -330)], 60, col); p.hand(sx * 164, -300, SK, -sx, 1.05)
        B = [(-60, -640), (-150, -606), (-128, -300), (128, -300), (150, -606), (60, -640)]
        for col, x0, x1 in ((BLUE, -400, sp), (RED, sp, 400)):
            c.save(); c.rectangle(x0, -700, x1 - x0, 460); c.clip(); p.poly(B, col); c.restore()
        p.ln([(sp, -600), (sp, -300)], 6); p.poly([(-50, -640), (0, -430), (50, -640)], WHITE, 6)
        for sx, col in ((-1, BLUED), (1, REDD)):
            col = BLUED if turn < 0 else REDD if turn > 0 else col; p.poly([(sx * 48, -646), (sx * 92, -604), (sx * 70, -560), (sx * 84, -548), (sx * 2, -410), (0, -432)], col, 6)
        p.el(0, -372, 7, 7, WHITE, 4)
    p.poly([(-17, -636), (17, -636), (24, -480), (0, -446), (-24, -480)], PUR, 6); p.poly([(-19, -640), (19, -640), (12, -606), (-12, -606)], PURD, 6)
    c.translate(turn * 10, -636); p.poly([(-34, -40), (34, -40), (34, 14), (-34, 14)], SKD, 6)
    for sx in (-1, 1):
        p.el(sx * 104, -150, 20, 32, SK)
    p.poly([(-100, -250), (-108, -130), (-96, -40, -50, 2, 0, 4), (50, 2, 96, -40, 108, -130), (100, -250)], SK)
    d = turn * 12; p.ln([(-22 + d, 2 - 14), (0 + d, -6), (22 + d, -12)], 5, SKD)
    for ex in (-42, 42):
        p.eye(ex + d, -160, 33, turn * 9, -20 if up else 0, .22 if not up else 0)
        s_ = 1 if ex > 0 else -1; p.poly([(ex + d - 36, -214 - (10 if up else 0) + (6 if s_ > 0 else 0)), (ex + d + 36, -214 - (10 if up else 0) + (6 if s_ < 0 else 0)), (ex + d + 34, -202 - (10 if up else 0)), (ex + d - 34, -202 - (10 if up else 0))], (.36, .36, .40), 4)
    p.ln([(d, -150), (d + 14 * (turn or 1), -108), (d - 2, -104)], 6, SKD); p.poly([(-56 + d, -78), (-30 + d, -70, 30 + d, -70, 56 + d, -78), (44 + d, -36, -44 + d, -36, -56 + d, -78)], WHITE, 6); [p.ln([(q + d, -73), (q + d, -50)], 3) for q in (-28, -9, 10, 29)]
    # the hair: one sculpted wave that leaves the head and comes back
    m = -1 if turn < 0 else 1; c.save(); c.scale(m, 1); p.poly([(-112, -132), (-140, -260, -110, -360, 0, -372), (120, -392, 214, -346, 196, -268), (188, -236, 150, -232, 136, -254), (120, -212, 60, -226, 10, -236), (-50, -246, -86, -210, -90, -136)], HAIR)
    for q in ([(-86, -230), (-60, -318, 40, -340, 130, -316)], [(-40, -254), (0, -292, 80, -296, 150, -280)], [(-104, -190), (-104, -240, -92, -270, -76, -290)]):
        p.ln(q, 6, HAIRD)
    c.restore(); c.restore()


def wife(p, x, feet, k=1.):
    """45, elegant, the only one who looks at the ceiling: her suitcase has been packed since the bang."""
    c = p.c; c.save(); c.translate(x, feet); c.scale(k, k); G, GD, H, HD = (.05, .47, .40), (.03, .34, .29), (.20, .11, .09), (.36, .20, .15); GOLD = (.93, .72, .24)
    p.poly([(-96, -720), (-150, -640, -160, -520, -120, -430), (-60, -410, 60, -410, 120, -430), (164, -520, 150, -650, 96, -720)], H)
    for sx in (-1, 1):
        p.poly([(sx * 14, -190), (sx * 42, -190), (sx * 34, -34), (sx * 18, -34)], LSK, 6); p.poly([(sx * 10, -40), (sx * 44, -40), (sx * 62, -4), (sx * 48, 2), (sx * 14, -14)], GD, 6)
    p.poly([(-78, -500), (-52, -400, -58, -380, -84, -310), (-92, -250, -80, -200, -66, -160), (66, -160), (80, -200, 92, -250, 84, -310), (58, -380, 52, -400, 78, -500), (40, -520), (-40, -520)], G)
    p.poly([(-36, -524), (0, -470), (36, -524)], LSK, 6); p.ln([(-54, -386), (54, -386)], 12, GOLD)
    p.limb([(-84, -484), (-112, -410), (-100, -330)], 34, G); p.hand(-100, -308, LSK, 1, .8); p.limb([(84, -484), (124, -410), (120, -340)], 34, G); p.hand(120, -318, LSK, -1, .8)
    p.poly([(92, -250), (208, -250), (214, -64), (86, -64)], (.55, .33, .20)); p.ln([(128, -252), (128, -286), (170, -286), (170, -252)], 10); [p.ln([(q, -248), (q, -66)], 9, (.36, .20, .12)) for q in (116, 184)]; [p.el(q, -56, 9, 9, INK, 0) for q in (104, 196)]
    c.translate(0, -536); p.poly([(-24, -30), (24, -30), (24, 20), (-24, 20)], LSKD, 6); p.poly([(-86, -200), (-92, -110), (-84, -40, -40, 0, 0, 4), (40, 0, 84, -40, 92, -110), (86, -200)], LSK)
    for ex in (-36, 36):
        p.eye(ex, -124, 29, 6, -13, 0, LSK, 0); s_ = 1 if ex > 0 else -1; [p.ln([(ex + s_ * q[0], -124 + q[1]), (ex + s_ * q[2], -124 + q[3])], 5) for q in ((22, -20, 36, -32), (28, -10, 44, -16))]; p.ln([(ex - 28, -166 + (0 if s_ < 0 else -4)), (ex - 10, -182, ex + 10, -182, ex + 28, -166 - (4 if s_ < 0 else 0))], 8, H)
    p.ln([(0, -112), (8, -82), (-2, -78)], 5, LSKD); p.poly([(-30, -48), (-14, -58, -6, -54, 0, -50), (6, -54, 14, -58, 30, -48), (14, -26, -14, -26, -30, -48)], (.74, .14, .22), 5); p.ln([(-28, -47), (0, -42), (28, -47)], 4)
    p.poly([(-98, -90), (-120, -210, -70, -276, 10, -270), (90, -272, 124, -200, 98, -90), (94, -160, 78, -206, 44, -206), (0, -186, -76, -176, -98, -90)], H); p.poly([(20, -206), (60, -222), (92, -196), (84, -176), (50, -204)], H, 0.1); p.ln([(-70, -210), (-40, -244, 0, -250, 30, -236)], 6, HD)
    for sx in (-1, 1):
        p.el(sx * 92, -70, 15, 15, H, 0); p.c.new_path(); p.c.arc(sx * 94, -58, 17, 0, 7); p.c.set_source_rgb(*INK); p.c.set_line_width(12); p.c.stroke(); p.c.arc(sx * 94, -58, 17, 0, 7); p.c.set_source_rgb(*GOLD); p.c.set_line_width(6); p.c.stroke()
    c.restore()


def boy(p, x, feet, k=1.):
    """9: sees life as a video game (an invented one)."""
    c = p.c; c.save(); c.translate(x, feet); c.scale(k, k); S, SD, H = (.88, .67, .52), (.74, .52, .38), (.20, .12, .10); Y = (.98, .76, .18)
    for sx in (-1, 1):
        p.poly([(sx * 6, -160), (sx * 58, -160), (sx * 52, -34), (sx * 14, -34)], (.25, .30, .42)); p.poly([(sx * 6, -36), (sx * 56, -36), (sx * 80, -8), (sx * 80, 2), (sx * 6, 2)], WHITE, 6); p.ln([(sx * 10, -10), (sx * 76, -10)], 5, RED if sx > 0 else BLUE)
    p.poly([(-76, -330), (-88, -140), (88, -140), (76, -330), (34, -350), (-34, -350)], Y); p.poly([(-52, -346), (-30, -306, 30, -306, 52, -346), (30, -362), (-30, -362)], (.80, .58, .10), 6); [p.ln([(q, -318), (q, -276)], 5, WHITE) for q in (-14, 14)]
    p.limb([(-78, -308), (-108, -240), (-46, -214)], 36, Y); p.limb([(78, -308), (108, -240), (46, -214)], 36, Y); p.poly([(-58, -240), (-30, -252), (30, -252), (58, -240), (70, -190, 40, -176, 26, -206), (-26, -206), (-40, -176, -70, -190, -58, -240)], (.18, .17, .22), 6); p.el(-34, -228, 9, 9, (.7, .7, .75), 3); p.el(34, -228, 9, 9, RED, 3)
    p.el(-58, -216, 17, 20, S, 6); p.el(58, -216, 17, 20, S, 6); c.translate(0, -352)
    for sx in (-1, 1):
        p.el(sx * 100, -96, 17, 25, S)
    p.poly([(-94, -190), (-104, -90), (-92, -20, -46, 4, 0, 6), (46, 4, 92, -20, 104, -90), (94, -190)], S)
    for ex in (-38, 38):
        p.eye(ex, -98, 32, 0, 4); p.ln([(ex - 26, -148), (ex + 26, -146)], 9, H)
    p.ln([(0, -86), (8, -66), (-2, -62)], 5, SD); p.poly([(-34, -38), (34, -38), (24, -10, -24, -10, -34, -38)], (.45, .13, .15), 6); p.poly([(-12, -36), (12, -36), (11, -24), (-11, -24)], WHITE, 4)
    p.poly([(-104, -110), (-122, -210, -70, -252, -10, -248), (30, -290, 70, -262, 62, -240), (112, -224, 116, -160, 104, -110), (92, -160, 70, -180, 40, -176), (10, -200, -60, -196, -80, -164), (-90, -150, -98, -130, -104, -110)], H)
    p.ln([(-112, -112), (-122, -250, 122, -250, 112, -112)], 24, INK); p.ln([(-112, -112), (-122, -250, 122, -250, 112, -112)], 12, (.30, .72, .80)); [p.el(sx * 112, -92, 20, 34, (.30, .72, .80)) for sx in (-1, 1)]
    c.restore()


def secret(path):
    """for us only: their fourth. The family picture on his wall, and who was cut out of it."""
    import cv2, numpy as np
    q = P(1500, 1300, (.86, .86, .90)); c = q.c; X, Y, W_, H_ = 80, 150, 860, 900
    c.rectangle(X - 34, Y - 34, W_ + 68, H_ + 68); q.f((.80, .60, .22), 9); c.rectangle(X, Y, W_, H_); q.f((.72, .80, .82), 7); c.save(); c.rectangle(X + 4, Y + 4, W_ - 8, H_ - 8); c.clip()
    wife(q, X + 180, Y + 1130, 1.12); him(q, X + 430, Y + 1210, 0, k=1.1); boy(q, X + 330, Y + 1010, 1.0)
    tear = [(X + 640, Y - 10), (X + 662, Y + 90), (X + 634, Y + 200), (X + 668, Y + 330), (X + 640, Y + 460), (X + 666, Y + 600), (X + 636, Y + 740), (X + 664, Y + 910)]
    q.poly(tear + [(X + W_ + 20, Y + 910), (X + W_ + 20, Y - 10)], (.93, .90, .84), 6)
    q.poly([(X + 652, Y + 236), (X + 700, Y + 214, X + 726, Y + 250, X + 706, Y + 282), (X + 716, Y + 306, X + 690, Y + 330, X + 658, Y + 318)], (.18, .72, .70), 6); q.ln([(X + 664, Y + 256), (X + 694, Y + 262)], 4, (.10, .50, .52)); c.restore()
    c.rectangle(X, Y, W_, H_); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    q.text(510, 1150, "ON HIS WALL", 38, w=1); q.text(510, 1192, "someone is cut out; one teal lock is left", 27, (.35, .30, .34)); q.text(1220, 1150, "THE WAITRESS OF DOWNTIME", 34, w=1); q.text(1220, 1192, "his daughter. Nobody says it before the end", 25, (.35, .30, .34)); q.text(750, 70, "SECRET (S15): not in any picture order, not on the family sheet", 34, (.70, .10, .14), 1)
    q.s.write_to_png(path); im = cv2.imread(path); w = cv2.imread(os.path.join(os.path.dirname(os.path.abspath(__file__)), "npc_walkers", "waitress", "walk_L_01.png"), -1); k = 860 / w.shape[0]; w = cv2.resize(w, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC); a = w[..., 3:] / 255.; y, x = 220, 1220 - w.shape[1] // 2; im[y:y + w.shape[0], x:x + w.shape[1]] = (im[y:y + w.shape[0], x:x + w.shape[1]] * (1 - a) + w[..., :3] * a).astype(np.uint8); cv2.imwrite(path, im)


def tag(p, x, y, a, b):
    p.text(x, y, a, 40, w=1); p.text(x, y + 42, b, 27, (.35, .30, .34))


if __name__ == "__main__":
    F = 1140; p = P(2700, 1300)
    p.c.set_source_rgb(.77, .77, .82); p.c.rectangle(0, F - 30, 2700, 200); p.c.fill()
    for i, t in enumerate((-1, 0, 1)):
        him(p, 260 + i * 440, F, t, k=.98)
    him(p, 1590, F, 0, True, 1, .98); wife(p, 2010, F, 1.12); boy(p, 2440, F, 1.08)
    p.s.write_to_png(os.path.join(OUT, "base.png"))
    for x, a, b in ((260, "CAMERA 1", "he is blue"), (700, "FACING US", "both: ask him"), (1140, "CAMERA 2", "he is red"), (1590, "AT HOME, 5TH FLOOR", "red + blue = purple"), (2010, "HIS WIFE", "packed since the bang"), (2440, "THEIR SON, 9", "saw it all, thinks it is a game")):
        tag(p, x, 1200, a, b)
    p.s.write_to_png(os.path.join(OUT, "sheet.png"))
    q = P(2048, 1152)                                          # the two work frames of order 40, no words
    for i, t in enumerate((-1, 0, 1)):
        him(q, 270 + i * 500, 1100, t, k=.98)
    him(q, 1780, 1100, 0, True, 1, .98); q.s.write_to_png(os.path.join(OUT, "work_him.png"))
    q = P(1600, 1152); wife(q, 480, 1100, 1.2); boy(q, 1130, 1100, 1.2); q.s.write_to_png(os.path.join(OUT, "work_family.png"))
    secret(os.path.join(OUT, "secret.png"))
