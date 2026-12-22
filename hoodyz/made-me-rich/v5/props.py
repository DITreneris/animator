"""My AI Made Me Rich v5: the prop sheet and the prop registry (grill 13 Dec, pick 5A).

One sheet: every prop in colour, big, and at feed size (270/1080 of the frame it lives in), plus the registry table:
shots, parent, anchor, z, contact, states. The registry is the code G2 draws from (Comfort Zone lesson 290: one prop,
one anchor, one parent; props never move per shot). Sets (desk, slot machine) are G1's, shown as crops, not redrawn.

Run:  python3 props.py   -> props/mmr5_props.png, props/mmr5_props_registry.png
"""
import os, sys, math, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
import cast as C
from cast import CV, AI, HS, ES, AS
import scene as SC
import bling as BL
from silh_test import piggy3
from frame0 import INK, hx, ell, fs, rr

OUT = os.path.join(HERE, 'props'); os.makedirs(OUT, exist_ok=True)
GOLD, GOLD_D = BL.GOLD, BL.GOLD_D
NOTE, NOTE_D, NOTE_L, BAND = hx('8fdc9a'), hx('2f7d4f'), hx('c7f6a7'), hx('e8b04a')
txt = SC.text


# ---------------------------------------------------------------- money
def bill(c, x, y, k=1.0, rot=0.0):
    """A $100 note (no real currency design): green, a pale frame, 100 in two corners, a round seal with a star. Centre (x, y)."""
    if BILL_V2[0]: return bill_bent(c, x, y, k, rot)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k)
    rr(c, -110, -50, 220, 100, 8); fs(c, NOTE, 6)
    rr(c, -96, -38, 192, 76, 6); c.set_source_rgb(*NOTE_D); c.set_line_width(3); c.stroke()
    ell(c, 0, 0, 30, 30); fs(c, NOTE_L, 4)
    c.move_to(0, -18)
    for i in range(1, 10): a = -math.pi / 2 + i * math.pi / 5; r = 18 if i % 2 == 0 else 8; c.line_to(r * math.cos(a), r * math.sin(a))
    c.close_path(); c.set_source_rgb(*NOTE_D); c.fill()
    txt(c, '100', -66, -20, 24, NOTE_D); txt(c, '100', 66, 22, 24, NOTE_D)
    c.restore()


BILL_V2 = [True]                                                        # 20 Dec (Tomas: "rekvizitas banknoto, svarbi detalė"; sheet "tinka"): the v2 note everywhere; False draws the star note
NOTE2, NOTE2_D, NOTE2_L = hx('82db92'), hx('287346'), hx('c7f6a7')


def bill_v2_flat(c):
    """The redesigned $100 (no real currency design), centred, unit scale, 2.35:1: square-ish corners, a dark green
    inner border, a bigger medallion with a bold $, heavier 100s, one crease and a lifted corner. Flat colours."""
    rr(c, -117.5, -50, 235, 100, 3); fs(c, NOTE2, 5)
    rr(c, -103, -38, 206, 76, 2); c.set_source_rgb(*NOTE2_D); c.set_line_width(3.4); c.stroke()
    ell(c, 0, 0, 34, 34); fs(c, NOTE2_L, 4)
    txt(c, '$', 0, 2, 50, NOTE2_D)                                                                       # audit 20 Dec: +14 %
    txt(c, '100', -70, -19, 30, NOTE2_D); txt(c, '100', 70, 21, 30, NOTE2_D)
    c.move_to(38, -50); c.line_to(30, 50); c.set_source_rgba(*NOTE2_D, .6); c.set_line_width(3); c.stroke()         # the crease (audit: stronger)
    c.move_to(117.5, -50); c.line_to(117.5, -20); c.line_to(92, -50); c.close_path()                                    # the lifted corner (audit: +25 %, lighter)
    c.set_source_rgb(*hx('c4f3cb')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()


_BILL_TEX = {}
def bill_bent(c, x, y, k=1.0, rot=0.0, bend='flat', amt=1.0):
    """The v2 note bent like paper (states A flat, B 'c' both ends toward the camera, C 's' opposite corners), up to
    ~8 % of its width; the whole artwork follows the bend (drawn flat once, then in 28 vertical strips)."""
    if bend == 'flat' or amt == 0:
        c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); bill_v2_flat(c); c.restore(); return
    R = 3.0; key = R
    key = (R, 'v2b')
    if key not in _BILL_TEX:
        S = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(260 * R), int(130 * R)); cc = cairo.Context(S)
        cc.scale(R, R); cc.translate(130, 65); bill_v2_flat(cc); _BILL_TEX[key] = S
    S = _BILL_TEX[key]; N = 140; A = 20 * amt                                          # 20 units = 8.5 % of 235
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k)
    for i in range(N):
        x0 = -130 + 260 * i / N; x1 = -130 + 260 * (i + 1) / N; u = ((x0 + x1) / 2) / 117.5        # -1 .. 1 along the note
        if bend == 'c': dy, sy = -A * u * u, 1 + .07 * amt * u * u
        else: dy, sy = A * math.sin(math.pi * u * .9), 1 + .05 * amt * math.sin(math.pi * u * .9)
        c.save(); c.rectangle(x0 - .6, -80, x1 - x0 + 1.2, 160); c.clip()
        c.translate(0, dy); c.scale(1, sy); c.scale(1 / R, 1 / R); c.set_source_surface(S, -130 * R, -65 * R); c.paint(); c.restore()
    c.restore()


MESS_ROT = {2: .07, 5: -.06, 8: .05, 10: -.07}          # D6c Y polish (Tomas 19 Dec): a few bundles turned a little, so the stack is not too regular


def cash_stack(c, x, y, k=1.0, layers=9, wx=1.0, mess=False):
    """Banded $100s, seen from the side and a little above: (x, y) = the bottom middle, where it sits on the car seat.
    G2 audit: the notes are not a clean block: each layer shifted a little, one note sticking out.
    wx: its width alone (D6c: 1.1 = 10 % wider, not taller); mess: MESS_ROT turns a few bundles. Defaults draw as before."""
    c.save(); c.translate(x, y); c.scale(k * wx, k)
    SH = [0, 7, -5, 9, -8, 4, -3, 8, -6, 5, -2]
    if mess == 2:                                                                                     # D6c audit (Tomas 20 Dec): two more notes out at other angles, drawn first so they come out from inside the stack
        for (nx, li, ang, w) in ((-40, 6, .22, 120), (40, 9, .14, 124)):
            c.save(); c.translate(nx, -li * 13 - 8); c.rotate(ang); rr(c, 0 if nx > 0 else -w, -7, w, 14, 3); fs(c, NOTE_L, 3); c.restore()
    for i in range(layers):
        yy = -i * 13; dx = SH[i % len(SH)]
        c.save(); c.translate(dx, yy - 8); c.rotate(.012 * SH[(i + 3) % len(SH)] + (MESS_ROT.get(i, 0) if mess else 0))
        rr(c, -112, -8, 224, 16, 4); fs(c, NOTE if i % 2 else NOTE_L, 4)
        c.move_to(-104, 0); c.line_to(104, 0); c.set_source_rgb(*NOTE_D); c.set_line_width(1.5); c.stroke(); c.restore()
    c.save(); c.translate(70, -3 * 13 - 8); c.rotate(-.18); rr(c, 0, -7, 90, 14, 3); fs(c, NOTE_L, 3); c.restore()      # one note sticking out
    top = -layers * 13
    c.move_to(-106, top - 2); c.line_to(-80, top - 44); c.line_to(136, top - 40); c.line_to(116, top + 2); c.close_path(); fs(c, NOTE, 5)
    if mess == 2: txt(c, '$', 14, top - 22, 34, NOTE_D)                                              # D6c audit: one big dark $ reads at 270 px; '100' and the oval did not
    else: ell(c, 14, top - 21, 14, 10); fs(c, NOTE_L, 3); txt(c, '100', -40, top - 22, 16, NOTE_D)
    bw = 24 if mess == 2 else 28                                                                      # D6c audit: the gold band 15 % narrower
    for bx in (-44, 50):
        rr(c, bx - bw / 2, top - 40, bw, layers * 13 + 40, 4); fs(c, BAND, 4)
    c.restore()


def coin(c, x, y, k=1.0):
    """The coin: gold, a rim, a $ (SC's coin icon at size)."""
    c.save(); c.translate(x, y); c.scale(k, k); SC.coin_icon(c, 0, 0, 26); c.restore()


# ---------------------------------------------------------------- the steps
SEAM_BILL_K = .45                                                                                     # the $100 at the seam: frame 0's note scale (g2.panel_A kb), on screen the same in the cup
CUP_BILL_DX = 6                                                                                       # its x in the cup (cup units)


CUP_P4 = [False]                                                                                      # stage 9 audit 4: 10 % wider, a dark inner rim, the coin 15 % bigger

CUP_ROT = [0.0]; CUP_PIVOT = [(0.0, 0.0)]                                                   # v6 P2 shot 9 (opt-in): the cup's turn (rad) about a point (parent px)


def cup(c, x, y, k=1.0, state='empty'):
    """A worn paper cup, no logo (G2 audit: Hoody's world poor and used): a dented rim, a crease, a coffee ring.
    (x, y) = the bottom middle. state: empty / coin (tilted in the mouth) / bill (folded, standing out of it)."""
    c.save()
    if CUP_ROT[0]: c.translate(*CUP_PIVOT[0]); c.rotate(CUP_ROT[0]); c.translate(-CUP_PIVOT[0][0], -CUP_PIVOT[0][1])   # v6 P2 shot 9 (opt-in): the cup turned over about the fist
    c.translate(x, y); c.scale(k * (1.1 if CUP_P4[0] else 1), k)
    body = lambda: (c.move_to(-56, -150), c.line_to(-30, -147), c.line_to(-18, -140), c.line_to(-4, -148), c.line_to(56, -150),
                    c.line_to(42, 0), c.line_to(-42, 0), c.close_path())
    ell(c, 0, -150, 58, 13 * (1.35 if CUP_P4[0] else 1)); fs(c, hx('3b3330'), 5)                         # the dark mouth (behind); audit 4: its ellipse more open
    if CUP_P4[0]: ell(c, 0, -150 + 2, 50, 10); c.set_source_rgb(*hx('1e1917')); c.fill()                  # audit 4: the darker inside
    if state == 'coin':
        c.save(); c.translate(10, -150); c.rotate(-.5); (c.scale(1.15, 1.15) if CUP_P4[0] else None); ell(c, 0, 0, 20, 8); fs(c, hx('e8a63a'), 3); ell(c, 0, 0, 13, 5); c.set_source_rgb(*GOLD); c.fill(); c.restore()
    if state == 'bill_folded':                                                                            # G2's folded note (kept for the record)
        c.save(); c.translate(10, -176); c.rotate(-.3); rr(c, -26, -56, 52, 100, 4); fs(c, NOTE, 4)
        c.move_to(0, -50); c.line_to(0, 40); c.set_source_rgb(*NOTE_D); c.set_line_width(2); c.stroke(); txt(c, '100', 0, -30, 14, NOTE_D); c.restore()
    if state == 'bill':                                                                                   # G5 (Tomas 13 Dec, A): frame 0's note, flat and upright, half out
        c.save(); c.rectangle(-400, -900, 800, 750 + 4); c.clip(); bill(c, CUP_BILL_DX, -150, SEAM_BILL_K / k, math.pi / 2); c.restore()
    body(); fs(c, hx('ece4d4'), 6)
    c.move_to(-52, -106); c.line_to(52, -106); c.line_to(48, -62); c.line_to(-48, -62); c.close_path(); fs(c, hx('a9794c'), 4)   # the sleeve
    c.move_to(-18, -140); c.line_to(-22, -112); c.set_source_rgb(*hx('b8ad98')); c.set_line_width(3); c.stroke()                 # the dent's crease
    c.move_to(20, -50); c.curve_to(30, -40, 24, -22, 14, -18); c.set_source_rgb(*hx('c7a77a')); c.set_line_width(4); c.stroke()   # a coffee drip stain
    c.move_to(-56, -150); c.line_to(-30, -147); c.line_to(-18, -140); c.line_to(-4, -148); c.line_to(56, -150)
    c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    c.restore()


SIGN_DY = [0.0]                                                                             # v6 opt-in (round 2, Tomas Q2 A): the sign raised (px) out of the apps' caption zone; v5: 0


def sign(c, x, y, k=1.0):
    """ANYTHING HELPS on a torn cardboard flap: hand lettered in marker, a fold line, a torn corner, a water stain.
    (x, y) = the bottom middle, leaning on his knee."""
    y = y - SIGN_DY[0]; c.save(); c.translate(x, y); c.scale(k, k); c.rotate(-.05)
    c.move_to(-150, 0); c.line_to(-156, -150); c.line_to(-120, -158); c.line_to(-80, -150); c.line_to(-20, -160); c.line_to(60, -152)
    c.line_to(118, -160); c.line_to(132, -140); c.line_to(156, -146); c.line_to(150, -60); c.line_to(158, -4); c.line_to(100, 6); c.line_to(40, -2); c.close_path()
    fs(c, hx('c3925a'), 6)
    ell(c, -96, -40, 34, 22); c.set_source_rgba(.45, .3, .15, .18); c.fill()                                  # a water stain
    c.move_to(-4, -156); c.line_to(6, -2); c.set_source_rgb(*hx('a2733f')); c.set_line_width(3); c.stroke()  # the fold
    c.move_to(118, -160); c.line_to(132, -140); c.set_source_rgb(*hx('e2c18f')); c.set_line_width(4); c.stroke()   # the torn corner's paler edge
    c.save(); c.rotate(-.02); txt(c, 'ANYTHING', -2, -108, 44, INK, font='Permanent Marker'); c.restore()
    c.save(); c.rotate(.03); txt(c, 'HELPS', 6, -56, 48, INK, font='Permanent Marker'); c.restore()
    c.restore()


def slot_state(c, cx, cy, w, state='rest'):
    """The one slot face (laptop screen in 2, the casino machine in 10) in its three states: rest / spin / 777."""
    if state == 'rest': SC.slot_face(c, cx, cy, w); return
    if state == '777':
        rw, gap = w * .29, w * .035; x0 = cx - (3 * rw + 2 * gap) / 2; rh = rw * 1.35
        rr(c, x0 - gap * 2.6, cy - gap * 2.6, 3 * rw + 2 * gap + gap * 5.2, rh + gap * 5.2, w * .06); fs(c, GOLD, max(3, w * .012))   # the win frame
        SC.slot_face(c, cx, cy, w, reels=('7', '7', '7'), counter='$1,000,000'); return
    SC.slot_face(c, cx, cy, w, reels=REST_SPIN)
    rw, gap = w * .29, w * .035; x0 = cx - (3 * rw + 2 * gap) / 2; rh = rw * 1.35
    for i in range(3):                                                                                   # each drum blurred: the symbols smeared, speed lines
        x = x0 + i * (rw + gap); c.save(); rr(c, x, cy, rw, rh, w * .03); c.clip()
        c.set_source_rgba(*SC.CREAM, .82); c.paint()
        for j in range(-2, 4):
            yy = cy + rh * (.18 + .3 * j) + i * rh * .11
            c.set_source_rgba(.85, .2, .2, .35) if (i + j) % 2 else c.set_source_rgba(.2, .55, .3, .3)
            c.rectangle(x + rw * .2, yy, rw * .6, rh * .16); c.fill()
        for j in range(5):
            c.move_to(x + rw * (.15 + .17 * j), cy + rh * .08); c.line_to(x + rw * (.15 + .17 * j), cy + rh * .92)
            c.set_source_rgba(.3, .25, .4, .25); c.set_line_width(max(1.5, w * .006)); c.stroke()
        c.restore()

REST_SPIN = ('7', 'cherry', 'bar')


def reel_blur(c, cx, cy, w, i, phase=0.0):
    """T10: reel i of a slot face (same geometry as SC.slot_face) shown spinning: the symbols smeared into bands that run
    down by phase (in reel heights), speed lines. Drawn over the face."""
    rw, gap = w * .29, w * .035; x0 = cx - (3 * rw + 2 * gap) / 2; rh = rw * 1.35
    x = x0 + i * (rw + gap); c.save(); rr(c, x, cy, rw, rh, w * .03); c.clip()
    c.set_source_rgba(*SC.CREAM, .92); c.paint()
    off = (phase % 1.0) * rh * .6
    for j in range(-3, 5):
        yy = cy + rh * .3 * j + off + i * rh * .11
        c.set_source_rgba(.85, .2, .2, .38) if (i + j) % 2 else c.set_source_rgba(.2, .55, .3, .32)
        c.rectangle(x + rw * .2, yy, rw * .6, rh * .16); c.fill()
    for j in range(5):
        c.move_to(x + rw * (.15 + .17 * j), cy + rh * .08); c.line_to(x + rw * (.15 + .17 * j), cy + rh * .92)
        c.set_source_rgba(.3, .25, .4, .25); c.set_line_width(max(1.5, w * .006)); c.stroke()
    g = cairo.LinearGradient(0, cy, 0, cy + rh); g.add_color_stop_rgba(0, 0, 0, .1, .3); g.add_color_stop_rgba(.3, 0, 0, 0, 0)
    g.add_color_stop_rgba(.7, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, .1, .3); c.set_source(g); c.paint()
    c.restore()


def piggy_bank(c, x, y, s=1.0):
    """The piggy bank (G2 audit): a coin slot on its back that shows, round ears forward of it, thicker legs, the snout, a curly tail."""
    c.save(); c.translate(x, y); c.scale(s, s)
    pink, dark = hx('ff9bb2'), hx('ea7799')
    for lx in (-52, -18, 20, 54): rr(c, lx - 15, 38, 30, 36, 10); fs(c, dark, 6)
    c.move_to(-92, -6); c.curve_to(-122, -30, -128, 6, -104, 4); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    ell(c, 0, 0, 96, 70); fs(c, pink, 7)
    for ex in (40, 70):                                                                                  # round ears, forward on the head
        c.save(); c.translate(ex, -58); c.rotate(.25 if ex > 50 else -.1)
        c.move_to(-18, 6); c.curve_to(-20, -26, -4, -40, 4, -40); c.curve_to(14, -36, 20, -18, 18, 6); c.close_path(); fs(c, pink, 6)
        c.move_to(-8, 0); c.curve_to(-10, -18, -2, -28, 3, -28); c.curve_to(8, -24, 10, -12, 9, 0); c.close_path(); c.set_source_rgb(*dark); c.fill()
        c.restore()
    ell(c, 92, 12, 26, 20); fs(c, dark, 6); ell(c, 86, 12, 4, 7); c.set_source_rgb(*INK); c.fill(); ell(c, 98, 12, 4, 7); c.fill()
    ell(c, 56, -12, 7, 8); c.set_source_rgb(*INK); c.fill()
    rr(c, -44, -78, 56, 16, 7); fs(c, hx('f7c4d2'), 5); rr(c, -36, -74, 40, 8, 4); fs(c, INK, 0)            # the coin slot on its back, with a rim
    c.restore()


# ---------------------------------------------------------------- the laptop
def laptop(c, x, y, k=1.0, state='open'):
    """Back to camera on the desk in the MED, screen to camera in the insert. (x, y) = the bottom middle on the desk.
    state: open_front (the slot face, insert 2) / open_back (lid back to camera, MED) / shut (carried out in 3)."""
    c.save(); c.translate(x, y); c.scale(k, k)
    if state == 'shut':
        rr(c, -170, -26, 340, 26, 8); fs(c, hx('aab4c4'), 6); rr(c, -160, -40, 320, 16, 6); fs(c, hx('cfd6e0'), 5)
    else:
        c.move_to(-196, 0); c.line_to(196, 0); c.line_to(170, -24); c.line_to(-170, -24); c.close_path(); fs(c, hx('aab4c4'), 6)   # the base
        rr(c, -170, -262, 340, 240, 16); fs(c, hx('cfd6e0') if state.startswith('open_back') else hx('2a2f3d'), 6)
        if state.startswith('open_back'): ell(c, 0, -142, 22, 22); fs(c, hx('aab4c4'), 4)        # a plain round mark, no logo
        else: slot_state(c, 0, -142 - 40, 300, state[len('open_front'):].strip('_') or 'rest')
    c.restore()


# ---------------------------------------------------------------- the car (ported from v4/src/06_car.js, then made whole)
def _p(c, d):
    """A tiny SVG-path reader for M L H V Q C Z with absolute coordinates (the v4 paths)."""
    import re
    toks = re.findall(r'[MLHVQCZ]|-?\d+\.?\d*', d); i = 0; cur = (0, 0); cmd = None
    while i < len(toks):
        t = toks[i]
        if t.isalpha(): cmd = t; i += 1
        if cmd == 'Z': c.close_path(); continue
        n = {'M': 2, 'L': 2, 'H': 1, 'V': 1, 'Q': 4, 'C': 6}[cmd]; a = [float(v) for v in toks[i:i + n]]; i += n
        if cmd == 'M': c.move_to(*a); cur = tuple(a)
        elif cmd == 'L': c.line_to(*a); cur = tuple(a)
        elif cmd == 'H': c.line_to(a[0], cur[1]); cur = (a[0], cur[1])
        elif cmd == 'V': c.line_to(cur[0], a[0]); cur = (cur[0], a[0])
        elif cmd == 'Q':
            x0, y0 = cur; c.curve_to(x0 + 2 / 3 * (a[0] - x0), y0 + 2 / 3 * (a[1] - y0), a[2] + 2 / 3 * (a[0] - a[2]), a[3] + 2 / 3 * (a[1] - a[3]), a[2], a[3]); cur = (a[2], a[3])
        elif cmd == 'C': c.curve_to(*a); cur = (a[4], a[5])

def _pf(c, d, col=None, lw=0, scol=INK):
    _p(c, d)
    if col: c.set_source_rgb(*col); c.fill_preserve() if lw else c.fill()
    if lw: c.set_source_rgb(*scol); c.set_line_width(lw); c.stroke()
    c.new_path()

def wheel(c, x, y, t=0.0):
    c.save(); c.translate(x, y); c.rotate(t)
    for r, col, lw in ((48, '121927', 3), (41, '292c3c', 1), (36, 'bdcddd', 2), (32, '252938', 2), (24, '707789', 1.8)):
        ell(c, 0, 0, r, r); fs(c, hx(col), lw)
    for i in range(5):
        c.save(); c.rotate(i * math.pi * 2 / 5); _pf(c, 'M-6 -6 L-3 -21 L-11 -31 H-5 L0 -24 L6 -31 H12 L3 -20 L6 -6Z', hx('e7eff4'), 1.2); c.restore()
    ell(c, 0, 0, 9, 9); fs(c, hx('292e42'), 2); ell(c, 0, 0, 5, 5); fs(c, GOLD, 1.3)
    c.restore()

CAR_RED, CAR_RED_D = hx('ef1c2a'), hx('a50c2c')
LEATHER, LEATHER_D = hx('efe2c6'), hx('c9b48c')
CAR = dict(front_wheel=(328, 632), rear_wheel=(650, 632), ground=680, door_top=500, rim=(247, 476), rim_r=23,
           stack=(318, 516, .46, 5), mid=455)                    # the stack wider than the robot: it shows either side of it                                  # G2 audit: the wheelbase 392 > 322 (18 % shorter)
CAR_STACK_TOP = CAR['stack'][1] - (CAR['stack'][3] * 13 + 44) * CAR['stack'][2]
CAR_EVA_H = (CAR['ground'] - CAR['door_top']) / .57                              # Eva's standing height in car units (door top = 0.57 of it)

def _car_space(c, x, y, k):
    c.translate(x, y); c.scale(k, k); c.translate(-CAR['mid'], -CAR['ground'])

def car_back(c, x, y, k=1.0, stack=True):
    """Layer 1, behind the people: the contact shadow, the cream leather tub, the seat backs, the cash stack (pick 4A)."""
    c.save(); _car_space(c, x, y, k)
    ell(c, CAR['mid'], 676, 330, 12); c.set_source_rgba(.1, .13, .22, .35); c.fill()
    rr(c, 236, 452, 410, 80, 36); fs(c, LEATHER_D, 3)
    for sx in (346, 520):
        rr(c, sx, 404, 56, 100, 18); fs(c, LEATHER, 3); c.move_to(sx + 12, 422); c.line_to(sx + 12, 484); c.set_source_rgb(*LEATHER_D); c.set_line_width(3); c.stroke()
    if stack: cash_stack(c, *CAR['stack'])
    c.restore()

def car_front(c, x, y, k=1.0, t=0.0):
    """Layer 3, in front of the people: the windscreen, the steering wheel, the body (door, lamps, bumpers), the wheels.
    Side view throughout (the v4 nose had a 3/4 headlamp and grille: redrawn side-on)."""
    c.save(); _car_space(c, x, y, k)
    _pf(c, 'M200 537 L228 412 Q231 396 242 406 L259 520Z', hx('91c6db'), 4)
    c.move_to(208, 499); c.line_to(228, 425); c.set_source_rgb(1, 1, 1); c.set_line_width(5); c.stroke()
    c.move_to(226, 506); c.line_to(247, 477); c.set_source_rgb(*hx('46536b')); c.set_line_width(8); c.stroke()
    ell(c, *CAR['rim'], CAR['rim_r'], CAR['rim_r']); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke_preserve(); c.set_source_rgb(*hx('4e5869')); c.set_line_width(3); c.stroke()
    _pf(c, 'M149 620 Q141 614 145 589 Q147 566 174 548 Q190 528 222 520 L306 512 Q355 504 421 500 L640 500 Q712 502 742 528 '
           'L756 572 Q760 620 744 646 H706 Q706 573 650 573 Q594 573 594 650 H384 Q385 573 328 573 Q270 573 272 650 L164 650 Q151 649 149 620Z',
        CAR_RED, 3)
    _pf(c, 'M150 612 Q200 626 262 604 L256 646 L162 646Z', CAR_RED_D, 0)                                  # the lower nose, darker
    c.move_to(146, 600); c.line_to(178, 600); c.set_source_rgb(*hx('232536')); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()   # the front bumper strip
    c.save(); c.translate(184, 556); c.rotate(-.22); ell(c, 0, 0, 24, 13); fs(c, hx('fff6d8'), 3); ell(c, -6, -2, 8, 5); c.set_source_rgb(*hx('b2d8e9')); c.fill(); c.restore()   # the headlamp, side-on
    _p(c, 'M172 551 Q215 532 272 540 Q323 512 368 526 L730 514'); c.set_source_rgb(*hx('ff8380')); c.set_line_width(5); c.stroke()
    _p(c, 'M398 519 L391 615 Q390 634 410 634 H560'); c.set_source_rgb(*hx('ae1023')); c.set_line_width(2.5); c.stroke()
    rr(c, 416, 533, 32, 7, 3); fs(c, hx('881524'), 1)
    c.move_to(394, 642); c.line_to(586, 642); c.set_source_rgb(*hx('9b0f26')); c.set_line_width(5); c.stroke()
    _p(c, 'M265 629 Q271 560 333 565 Q389 568 393 635'); c.set_source_rgb(*hx('b5092a')); c.set_line_width(3); c.stroke()
    _p(c, 'M587 629 Q593 560 655 565 Q711 568 715 635'); c.set_source_rgb(*hx('b5092a')); c.set_line_width(3); c.stroke()
    rr(c, 730, 534, 18, 24, 6); fs(c, hx('ff5a4a'), 3)
    c.move_to(724, 626); c.line_to(752, 626); c.set_source_rgb(*hx('232536')); c.set_line_width(9); c.stroke()
    _pf(c, 'M258 523 L257 506 H274 L274 523Z', hx('15161f'), 2); rr(c, 236, 497, 34, 17, 8); fs(c, hx('e23b3b'), 2)   # the mirror, forward: the stack shows
    wheel(c, *CAR['front_wheel'], t); wheel(c, *CAR['rear_wheel'], t)
    c.restore()

def car(c, x, y, k=1.0, t=0.0, stack=True, driver=None):
    """The whole car, layered: car_back, then driver(c) in car units (the people), then car_front."""
    car_back(c, x, y, k, stack)
    if driver: c.save(); _car_space(c, x, y, k); driver(c); c.restore()
    car_front(c, x, y, k, t)

def robot_driver(c, report=None):
    """MY AI on the cash stack, the screen-left hand on the rim (pose solved for the reach), legs hidden in the seat.
    In car units: its height = 0.6 of Eva's."""
    s = CAR_EVA_H * .6 / 464; x = 312; gy = CAR_STACK_TOP + 60 * s
    tgt = (CAR['rim'][0] - 4, CAR['rim'][1] - CAR['rim_r'] + 2)
    best = None
    for a1 in range(0, 166, 2):
        for a2 in range(-140, 141, 4):
            hx_, hy = AI.hand_at(x, gy, s, -1, (a1, a2)); d = math.hypot(hx_ - tgt[0], hy - tgt[1])
            if best is None or d < best[0]: best = (d, (a1, a2), (hx_, hy))
    pose = best[1]
    c.save(); c.rectangle(0, 0, 2000, CAR_STACK_TOP + 2); c.clip()
    AI.myai(c, x, gy, s, eye='happy', arms=(pose, 'down'))
    BL.bling(c, x, gy, s, arms=(pose, 'down'), bracelet=False)
    c.restore()
    if report is not None: report['reach_miss'] = round(best[0], 1); report['pose'] = pose; report['hand'] = best[2]
    return best[2], s

def robot_hand_over_rim(c, hand, s):
    ell(c, hand[0], hand[1], AI.HAND_R * s, AI.HAND_R * s); fs(c, hx('ffffff'), max(2, 6 * s))


# ---------------------------------------------------------------- MY AI's pinch (the series claw), G2 audit: two opposing jaws, four states
CLAW_STATES = {'open': .55, 'contact': 0.0, 'grip': -.06, 'release': .32}
OBJ = (66, 0)                                                                                           # the held thing's place: fixed to the hand

def claw(c, x, y, s, ang=0.0, state='open', holding=None):
    """MY AI's pinch over its round hand at (x, y): an upper and a lower jaw, flat inner pads facing each other, hinged at the
    hand's rim. state: open / contact (pads touch the thing) / grip (pressed) / release (opening, the thing dropping).
    The held thing stays at OBJ in every state except release, where it has dropped 16 units."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    half = {'coin': 13, 'bill': 3, None: 3}[holding]; a = CLAW_STATES[state]
    ox, oy = OBJ[0], OBJ[1] + (16 if state == 'release' else 0)
    if holding == 'coin': coin(c, ox, oy, .5)
    if holding == 'bill': bill(c, ox - 4, oy + 48, .4, 1.05)                                                # held by its corner, hanging down
    for q in (-1, 1):
        hinge = (14, q * (half + 4))                                                        # the pad's face meets the thing's edge at contact
        c.save(); c.translate(*hinge); c.rotate(q * a)
        c.move_to(0, -q * 4); c.line_to(52, -q * 4)                                                      # the pad (inner face) towards the thing
        c.curve_to(62, -q * 4, 64, q * 10, 56, q * 14); c.line_to(0, q * 16); c.close_path(); fs(c, hx('ffffff'), 5)
        c.move_to(8, -q * 4); c.line_to(50, -q * 4); c.set_source_rgb(*hx('c9d3e0')); c.set_line_width(5); c.stroke()   # the grey pad
        c.restore()
    ell(c, 0, 0, AI.HAND_R + 4, AI.HAND_R + 4); fs(c, hx('ffffff'), 6)
    ell(c, 0, 0, 7, 7); fs(c, hx('c9d3e0'), 3)                                                          # the hinge cap
    c.restore()


PINCER_L = 44                    # local units: hand centre to the fingertips


def pincer(c, x, y, s, ang=math.pi / 2, layer='front', opn=0.0):
    """Stage 6 v2 (Tomas 13 Dec): MY AI's SHORT pincer on its round hand at (x, y), pointing along ang: two thick, short
    fingers whose tips close on one point PINCER_L out (the grip). layer 'back': the finger behind the held thing (drawn
    before it, grey); 'front': the finger over it (drawn after it, white). The long two-jaw claw read as a tool fixed to
    its face; at feed size a finger must be ~5 px wide (16 units)."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    q = 1 if layer == 'back' else -1
    if opn: c.translate(AI.HAND_R - 4, 0); c.rotate(q * opn); c.translate(-(AI.HAND_R - 4), 0)   # stage 9 M2: the finger swung open about its root (0 = shut, as before)
    r0 = AI.HAND_R - 4
    c.move_to(r0, q * 2); c.line_to(r0, q * 19)                                    # the root on the hand's rim
    c.curve_to(r0 + 14, q * 20, PINCER_L - 6, q * 14, PINCER_L + 2, q * 3)        # the outer edge curls in to the tip
    c.curve_to(PINCER_L + 3, q * 0, PINCER_L, -q * 2, PINCER_L - 4, -q * 2)       # the tip, just past the centre line
    c.curve_to(PINCER_L - 12, -q * 1, r0 + 8, q * 2, r0, q * 2); c.close_path()
    fs(c, hx('c9d3e0') if layer == 'back' else hx('ffffff'), 5)
    c.restore()


# ---------------------------------------------------------------- the registry
REG = [
    # name, shots, parent, anchor / contact, z, states
    ('piggy bank', '1', "Hoody's near hand (under) + far palm", 'on his right hip, snout clear of his body; slot on top', 'between his near and far arm', 'full / $100 half out (F0) / jolts when let go'),
    ('$100 no. 1', '1-2', 'piggy slot > claw > laptop', 'corner in the claw tips', 'over the claw', 'half out / held up / fed in'),
    ('laptop', '1-3', 'desk top (505, 1236)', 'base on the desk', 'behind the robot', 'open_back (MED) / open_front slot face (insert 2) / shut, under its arm'),
    ('desk', '1-3', 'G1 HOME set', 'x 70-690, top 1236', 'set', 'robot stands on its corner (grill 2A)'),
    ('cup', '5-14', "Hoody's hand on the step", 'bottom on the step, his palm round it', 'in front of his knee', 'empty / coin (5-8) / $100 sticking out (13-14)'),
    ('ANYTHING HELPS sign', '5-13', 'the step', 'leaning on his knee', 'in front of his shin', 'one state'),
    ('coin', '5 > 8 > 9 > 10', 'passer-by hand > cup > claw > slot', 'in the cup / in the claw tips', 'over the claw', 'falls / in cup / pinched / into COIN_SLOT (650, 1190)'),
    ('red car (car3.py)', '6-9; parked 11-13', 'the street (ground line)', 'wheels on the road, contact shadow', '3 layers: back / people / front', 'arriving bounce / stopped / pulls across / parked'),
    ('cash stack', '6-13', 'driver seat', 'bottom on the seat; MY AI sits on it', 'under the robot', 'one state (stays in the car)'),
    ('gold shades', '6-11; Eva 11-13', 'MY AI face screen > Eva\'s hand', 'over the eyes (x +-36, y -8)', 'over the face screen', 'worn / falling / held by Eva'),
    ('gold chain', '6-11', "MY AI's neck", 'on the body top (NECK 0, 85)', 'over the body', 'one state'),
    ('gold bracelet', '6-14', "MY AI's right wrist", 'forearm, just before the hand', 'over the arm', 'NOT in frame 0: the loop sign (14)'),
    ('slot machine', '2 (screen), 10', 'G1 CASINO insert', 'COIN_SLOT (650, 1190), LEVER (950, 880)', 'set', 'rest reels / 7-7-7'),
    ('claw pinch', '1, 2, 8, 9, 10, 14', "MY AI's right hand (hand_at)", 'tips close on the coin / the bill corner', 'the held thing under the tips', 'open / closed empty / coin / bill'),
]


# ---------------------------------------------------------------- the sheet
def crop(path, box, w):
    src = cairo.ImageSurface.create_from_png(path); x0, y0, x1, y1 = box; k = w / (x1 - x0)
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, int(w), int((y1 - y0) * k)); c = cairo.Context(S); c.scale(k, k); c.set_source_surface(src, -x0, -y0); c.paint()
    return S

TILE_W, TILE_H = 640, 560

def tile(c, i, name, note, draw, feed_k):
    """One prop: big on the left part, the same at feed size (x 270/1080 of its scene scale) bottom right, a name and note."""
    col, row = i % 4, i // 4; X, Y = 40 + col * (TILE_W + 30), 150 + row * (TILE_H + 30)
    rr(c, X, Y, TILE_W, TILE_H, 18); fs(c, hx('fffaf2'), 3)
    txt(c, name.upper(), X + TILE_W / 2, Y + 34, 30, INK)
    c.save(); c.rectangle(X + 6, Y + 60, TILE_W - 12, TILE_H - 120); c.clip(); draw(c, X + TILE_W / 2, Y + 60 + (TILE_H - 120) / 2, 1.0); c.restore()
    # feed size
    c.save(); rr(c, X + TILE_W - 150, Y + TILE_H - 150, 136, 104, 10); fs(c, hx('fff4e6'), 2)
    c.rectangle(X + TILE_W - 150, Y + TILE_H - 150, 136, 104); c.clip(); draw(c, X + TILE_W - 82, Y + TILE_H - 98, feed_k * 270 / 1080); c.restore()
    txt(c, 'feed 270', X + TILE_W - 82, Y + TILE_H - 34, 16, hx('6b7280'))
    c.save(); c.select_font_face('Lilita One'); c.set_font_size(18); c.set_source_rgb(*hx('4b5563'))
    for j, ln in enumerate(note.split('\n')): c.move_to(X + 20, Y + TILE_H - 92 + j * 24); c.show_text(ln)
    c.restore()

def _robot(c, x, y, k, **kw):
    gy = y + 200 * k; AI.myai(c, x, gy, AS * k, **kw); return gy

def sheet():
    tiles = [
        ('piggy bank', 'coin slot on its back,\nround ears, thick legs', lambda c, x, y, k: piggy_bank(c, x, y + 20 * k, 1.1 * k), 1.0),
        ('$100 bill', 'no real currency design\nsame note x2', lambda c, x, y, k: bill(c, x, y, 1.6 * k), 1.0),
        ('cash stack', 'banded, MY AI sits on it\nin the car (pick 4A)', lambda c, x, y, k: cash_stack(c, x, y + 100 * k, 1.3 * k), .32 * 2.0),
        ('coin', 'passer-by > cup > claw\n> slot', lambda c, x, y, k: coin(c, x, y, 3 * k), 1.0),
        ('laptop: MED', 'lid back to camera\non the desk', lambda c, x, y, k: laptop(c, x, y + 120 * k, .9 * k, 'open_back'), 1.0),
        ('slot face: 3 states', 'rest / spin / 777\nlaptop (2) = casino (10)', lambda c, x, y, k: [slot_state(c, x + dx * k, y - 60 * k, 170 * k, st) for dx, st in ((-190, 'rest'), (0, 'spin'), (190, '777'))], 1.0),
        ('laptop: shut', 'under its arm, out\nright (shot 3)', lambda c, x, y, k: laptop(c, x, y + 10 * k, .9 * k, 'shut'), 1.0),
        ('cup', 'worn: dent, stain\nempty / coin / $100', lambda c, x, y, k: (cup(c, x - 150 * k, y + 110 * k, .8 * k), cup(c, x, y + 110 * k, .8 * k, 'coin'), cup(c, x + 150 * k, y + 110 * k, .8 * k, 'bill')), 1.0),
        ('sign', 'hand lettered cardboard\nreads at 270', lambda c, x, y, k: sign(c, x, y + 90 * k, 1.2 * k), 1.0),
        ('bling on MY AI', 'shades, chain, bracelet\nfilm layer (pick 3A)', lambda c, x, y, k: (lambda gy: BL.bling(c, x, gy, AS * k, arms=('down', 'hold')))(_robot(c, x, y + 10 * k, k, eye='happy', arms=('down', 'hold'))), 1.0),
        ('shades alone', "in Eva's hand (11-13)", lambda c, x, y, k: (c.save(), c.translate(x, y), BL.shades_local(c, 1.6 * k), c.restore()), 1.0),
        ('claw: 4 states', 'open > contact > grip >\nrelease; coin row, bill row', lambda c, x, y, k: [claw(c, x + (-225 + 150 * i) * k, y + dy * k, 1.05 * k, 0, st, h) for i, st in enumerate(('open', 'contact', 'grip', 'release')) for dy, h in ((-90, 'coin'), (40, 'bill'))], 1.0),
    ]
    rows = (len(tiles) + 3) // 4; SW = 40 * 2 + 4 * TILE_W + 3 * 30; SH = 150 + rows * (TILE_H + 30) + 1100
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, SW, SH); c = cairo.Context(S); c.set_source_rgb(*hx('ece6dc')); c.paint()
    txt(c, 'MY AI MADE ME RICH v5 - PROPS (G2 prep)', SW / 2, 70, 54, INK)
    for i, (n, note, fn, fk) in enumerate(tiles): tile(c, i, n, note, fn, fk)
    # the car, wide, with Eva and MY AI to scale
    Y0 = 150 + rows * (TILE_H + 30); rr(c, 40, Y0, SW - 80, 1040, 18); fs(c, hx('fffaf2'), 3)
    txt(c, 'RED CAR v3 (car3.py; layers back / people / front): reference proportions, our shapes; to scale with Eva', SW / 2, Y0 + 40, 30, INK)
    import car3 as C3
    k = 2.0; gy = Y0 + 900; cx = 1050; rep = {}
    C3.car3(c, cx, gy, k, report=rep); print('driver', rep)
    txt(c, 'MY AI on the cash stack, hand on the rim (miss %s units, elbow %s deg)' % (rep['reach_miss'], rep['elbow_inner']), 640, Y0 + 980, 24, hx('4b5563'))
    u = C3.E * k                                                                                  # Eva's standing height in px at this car scale
    C.CV.eva2(c, cx + 1150, gy, u / 826, 'evacalm') if hasattr(C.CV, 'eva2') else None
    AI.myai(c, cx + 1390, gy, u * .6 / 464, eye='happy')
    for hgt, lab in ((u, 'Eva'), (u * .6, 'MY AI 0.6')):
        c.move_to(SW - 90, gy); c.line_to(SW - 90, gy - hgt); c.set_source_rgb(*hx('6b7280')); c.set_line_width(3); c.stroke()
    S.write_to_png(os.path.join(OUT, 'mmr5_props.png'))
    # feed-size car
    return S

def registry_png():
    SW, RH = 2200, 64; SH = 120 + RH * (len(REG) + 1) + 40
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, SW, SH); c = cairo.Context(S); c.set_source_rgb(*hx('fffaf2')); c.paint()
    txt(c, 'PROP REGISTRY - one anchor, one parent; props never move per shot', SW / 2, 56, 40, INK)
    cols = [('prop', 40), ('shots', 300), ('parent', 520), ('anchor / contact', 960), ('z', 1430), ('states', 1700)]
    c.select_font_face('Lilita One')
    for j, (h, x) in enumerate(cols): c.set_font_size(24); c.set_source_rgb(*INK); c.move_to(x, 130); c.show_text(h)
    for i, row in enumerate(REG):
        y = 130 + RH * (i + 1)
        if i % 2 == 0: c.rectangle(20, y - 40, SW - 40, RH); c.set_source_rgb(*hx('f1ebe0')); c.fill()
        for (h, x), v in zip(cols, row):
            c.set_font_size(19 if len(v) < 46 else 15); c.set_source_rgb(*hx('1f2937')); c.move_to(x, y); c.show_text(v)
    S.write_to_png(os.path.join(OUT, 'mmr5_props_registry.png'))

if __name__ == '__main__':
    sheet(); registry_png(); print('ok', OUT)
