"""T10 (stage 9, 20 Dec): the two slot inserts, 45 frames each. One slot face (SC.slot_face), one spin (P.reel_blur).

Shot 2 (60-104), the laptop screen:
  F0-9    the claw pushes the $100 down into the slot; F9-15 it lets go and pulls out right
  F7      the reels start; they stop one by one on 7 at F16, F20, F24 (each with a 2-frame drop past and back)
  F24-33  the counter runs $100 -> $1,000,000 (faster and faster); F30 the gold win frame
Shot 10 (480-524), the casino machine; the match cut from shot 9:
  F0      the coin exactly where shot 9 left it (screen (995, 1233), r 46, still moving right 6 px a frame)
  F0-9    it arcs to the coin mouth, growing to r 62; F9-13 it sinks in
  F12     the reels start; stops on 7 at F20, F24, F28; F29-32 silence on $0; F33 $1,000,000 at once, the gold frame,
          JACKPOT lit; F36-44 the bulbs light one by one (T10 audit, Tomas "what correlates")
python3 stage9/slot_t10.py   key strips (PNG)
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); V5 = os.path.dirname(HERE)
sys.path.insert(0, V5); sys.path.insert(0, HERE)
import cairo
import g3, g4, props as P, scene as SC
from frame0 import INK, hx, ell, fs, rr

W, H = 1080, 1920


def ease(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
def lerp(a, b, t): return a + (b - a) * t


def reels_at(f, start, stops, rest):
    """(reel symbols, spinning indexes, phase) at frame f: rest before start, spinning until each stop, then 7."""
    sym, spin = [], []
    for i, st in enumerate(stops):
        if f < start: sym.append(rest[i])
        elif f < st: sym.append(rest[i]); spin.append(i)
        else: sym.append('7')
    return tuple(sym), tuple(spin), f * .55


def stop_drop(f, stops):
    """A reel that has just stopped drops a little past and comes back: y offset (px) per reel."""
    return [(14 if f == st else -6 if f == st + 1 else 0) for st in stops]


def counter_at(f, t0, t1, v0, v1):
    if f < t0: v = v0
    elif f >= t1: v = v1
    else:
        e = ((f - t0) / (t1 - t0)) ** 2.2
        v = int(round(math.exp(lerp(math.log(max(v0, 1)), math.log(v1), e)) / (100 if v1 > 10000 else 1))) * (100 if v1 > 10000 else 1)
    return '$' + format(v, ',') if v else '0'


# ------------------------------------------------------------------ shot 2
S2_STOPS, S2_START, S2_IN, S2_OUT = (16, 20, 24), 7, 9, 15


def draw2(c, f):
    c.set_source_rgb(*hx('3a3f4e')); c.paint()
    rr(c, 70, 330, 940, 1240, 40); fs(c, hx('2a2f3d'), 8)
    reels, spin, ph = reels_at(f, S2_START, S2_STOPS, SC.REST)
    win = f >= 30; cx, cy, w = 540, 560, 800
    if win:
        rw, gap = w * .29, w * .035; x0 = cx - (3 * rw + 2 * gap) / 2; rh = rw * 1.35
        rr(c, x0 - gap * 2.6, cy - gap * 2.6, 3 * rw + 2 * gap + gap * 5.2, rh + gap * 5.2, w * .06); fs(c, SC.GOLD, max(3, w * .012))
    dy = stop_drop(f, S2_STOPS)
    SC.slot_face(c, cx, cy, w, reels=reels, counter=counter_at(f, 24, 33, 100, 1000000))
    _drop_fix(c, cx, cy, w, reels, dy)
    for i in spin: P.reel_blur(c, cx, cy, w, i, ph)
    sx, sy, sw = 540, 1380, 300
    rr(c, sx - sw / 2 - 22, sy - 30, sw + 44, 60, 18); fs(c, hx('c9d2de'), 6)
    rr(c, sx - sw / 2, sy - 8, sw, 16, 8); c.set_source_rgb(*hx('0c1020')); c.fill()
    SC.text(c, 'INSERT BILL', sx, sy + 66, 40, hx('53ed92'))
    kb = 1.35; by = sy - 40 + 150 * ease(f / S2_IN)                                       # the bill pushed down and in
    if f <= S2_IN + 1:
        c.save(); c.rectangle(0, 0, W, sy); c.clip(); P.bill(c, sx, by, kb, 0); c.restore()
    grip = (sx + 110 * kb - 10, min(by, sy - 6) - 50 * kb + 12)
    out = ease((f - S2_IN) / (S2_OUT - S2_IN))                                            # it lets go, pulls out to the upper right
    if out < 1:
        sc = 3.0
        hand0 = (grip[0] + 66 * sc * math.cos(-2.3) * -1, grip[1] - 66 * sc * math.sin(2.3))
        ang = math.atan2(grip[1] - hand0[1], grip[0] - hand0[0])
        hand = (grip[0] - 66 * sc * math.cos(ang) + 520 * out, grip[1] - 66 * sc * math.sin(ang) - 420 * out)
        for st, col in ((2 * 24 * sc + 32, INK), (2 * 24 * sc, hx('ffffff'))):
            c.move_to(W + 40 + 300 * out, hand[1] - 260); c.line_to(*hand); c.set_source_rgb(*col); c.set_line_width(st * .5); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        P.claw(c, hand[0], hand[1], sc, ang, 'grip' if out == 0 else 'open', None)


def _drop_fix(c, cx, cy, w, reels, dy):
    """The 2-frame stop drop: redraw a just-stopped reel's symbol shifted by dy (inside its window)."""
    rw, gap = w * .29, w * .035; x0 = cx - (3 * rw + 2 * gap) / 2; rh = rw * 1.35
    for i, d in enumerate(dy):
        if not d: continue
        x = x0 + i * (rw + gap); c.save(); rr(c, x, cy, rw, rh, w * .03); c.clip()
        c.set_source_rgb(*SC.CREAM); c.paint(); SC.symbol(c, reels[i], x + rw / 2, cy + rh / 2 + d, rw); c.restore()


def shot2(lf):
    return (lambda c: draw2(c, lf)), (1.0, 540, 960)


# ------------------------------------------------------------------ shot 10
S10_STOPS, S10_START, WIN10 = (20, 24, 28), 12, 33
COIN9 = ((995, 1233), 46, 6)                                     # shot 9's last coin on screen: centre, radius, x speed (measured 20 Dec)
SLOT = SC.COIN_SLOT


def coin10(f):
    """(x, y, r, sink) of the coin, or None once it is in."""
    (x0, y0), r0, vx = COIN9
    if f <= 9:
        e = ease(f / 9); x = lerp(x0 + vx, SLOT[0], e); y = lerp(y0, SLOT[1] - 70, e) - 160 * math.sin(math.pi * e)
        return x, y, lerp(r0, 62, e), 0
    if f <= 13: return SLOT[0], SLOT[1] - 70 + 120 * ease((f - 9) / 4), 62, 1
    return None


def draw10(c, f):
    reels, spin, ph = reels_at(f, S10_START, S10_STOPS, SC.REST)
    SC.CASINO_REELS[0] = reels; SC.CASINO_COUNTER[0] = '$1,000,000' if f >= WIN10 else '$0'; SC.CASINO_SPIN[0] = (spin, ph) if spin else None
    SC.CASINO_WIN[0] = (1, int(min(13, max(0, (f - 35) * 1.5)))) if f >= WIN10 else (0, 0)
    try:
        S = SC.draw('casino', bar=False)[0]
    finally:
        SC.CASINO_REELS[0] = SC.CASINO_COUNTER[0] = SC.CASINO_SPIN[0] = SC.CASINO_WIN[0] = None
    c.set_source_surface(S, 0, 0); c.paint()
    co = coin10(f)
    if co:
        x, y, r, sink = co; c.save()
        if sink: c.rectangle(0, 0, W, SLOT[1] - 30); c.clip()
        SC.coin_icon(c, x, y, r); c.restore()


def shot10(lf):
    return (lambda c: draw10(c, lf)), (1.0, 540, 960)


def still():
    from PIL import Image, ImageDraw
    out = os.path.join(HERE, 't10'); os.makedirs(out, exist_ok=True)
    rows = [(2, shot2, 'OUR MONEY', (0, 5, 9, 12, 16, 20, 24, 28, 30, 33, 44)), (10, shot10, 'ITS MONEY', (0, 6, 11, 20, 24, 28, 31, 33, 36, 40, 44))]
    sheet = Image.new('RGB', (11 * 220, 2 * 420), 'white'); d = ImageDraw.Draw(sheet)
    for r, (n, fn, lab, fs_) in enumerate(rows):
        for i, f in enumerate(fs_):
            M, z = fn(f); s, _ = g4.render((n, 'x', M, z, lab, {}, [], False)); p = '/tmp/t10_%d_%02d.png' % (n, f); s.write_to_png(p)
            sheet.paste(Image.open(p).convert('RGB').resize((216, 384)), (i * 220, r * 420 + 24)); d.text((i * 220 + 4, r * 420 + 6), 'shot %d F%d' % (n, f), fill='black')
    sheet.save(os.path.join(out, 't10_keys.png'))
    # the match cut: shot 9's last frame next to shot 10's first
    import street_b as SB
    M, z = SB.shot9(44); s, _ = g4.render((9, 'x', M, z, 'ITS MONEY', {}, [], False)); s.write_to_png('/tmp/t10_9_44.png')
    mc = Image.new('RGB', (2 * 540, 960 + 24), 'white'); d = ImageDraw.Draw(mc)
    for i, p in enumerate(('/tmp/t10_9_44.png', '/tmp/t10_10_00.png')):
        mc.paste(Image.open(p).convert('RGB').resize((540, 960)), (i * 540, 24))
    d.text((6, 4), 'shot 9 last frame (479)', fill='black'); d.text((546, 4), 'shot 10 first frame (480): the coin in the same place and size', fill='black')
    mc.save(os.path.join(out, 't10_matchcut.png'))


if __name__ == '__main__':
    still()
