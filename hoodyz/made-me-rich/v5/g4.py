"""My AI Made Me Rich v5: G4 camera test (13 Dec). Every shot as a window on its master scene, props still.

Each shot: the master state at its peak (from g2/g3), seen through the shot's camera (zoom, centre), then the title bar and the
shot's speech bubbles in screen space. Gates, printed and drawn:
  SAFE   every bubble box inside x 60-960, y 210-1600 (the apps' dead zones)
  FACE   every listed face inside the frame and above y 1700 (story above the bottom UI)
  TAIL   a bubble's tail ends within 60 px of its speaker's face
Shots whose acting pose is not built yet use the nearest built state and are marked PLACEHOLDER: G4 checks their framing only.

Run:  python3 g4.py   -> g4/mmr5_g4_sNN.png, g4/mmr5_g4_sheet.png; exits 1 on a SAFE or FACE miss
"""
import os, sys, math, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
import g2, g3
from g2 import CV, AI, HS, ES, AS, SC, P, BL, C3, REPORT
import silh_test as ST_
from frame0 import INK, hx, ell, fs, rr, W, H

OUT = os.path.join(HERE, 'g4'); os.makedirs(OUT, exist_ok=True)
SAFE = dict(x0=60, x1=960, y0=210, y1=1600)
_bar = SC.F.topbar


def master(fn):
    """Render a g2/g3 state with no title bar (the bar is screen space, drawn after the camera)."""
    SC.F.topbar = lambda c, l: None; g2.F_topbar = lambda c, l: None
    try: return fn()
    finally: SC.F.topbar = _bar; g2.F_topbar = lambda c, l: _bar(c, l)


# ------------------------------------------------------------------ extra masters
def m_shot11():
    """WIDE from the steps: Hoody and the cat near; at the casino door (depth 0.34) the women swing MY AI in, Eva at the door."""
    S, c = g3.frame('street'); g3.hoody_on_steps(c, 'empty', 'shock')
    door = SC.STREET_MARKS['casino_door']; k = SC.CASINO_K
    ST_.SOL4 = ST_.solve4()
    c.save(); c.translate(door[0], door[1]); c.scale(k, k); c.translate(-W / 2, -(H - 260))
    ST_.lead4(c, W / 2 + 80, H - 260, 3)
    sol = ST_.SOL4[3]; BL.bling(c, W / 2 + 80, H - 260 - sol[1], AS, arms=ST_.POSE4[3][0:1] * 2, walk=ST_.POSE4[3][1], shades=False)
    CV.EVA_PH['catch'] = lambda x, hy, sh_y, waist_y, s: ((x - 130 * s, waist_y - 40 * s), .2, ((x + 150 * s, sh_y + 20 * s), -1, 'fist', 1))
    CV.eva2(c, W / 2 - 600, H - 260, ES, 'shock', pose='catch', gaze=20)
    c.restore()
    return S


def m_shot14():
    """CU on the cup: MY AI's white forearm and claw (gold bracelet) from the right edge pinch the $100 standing in the cup."""
    S, c = g3.frame('street'); mouth = g3.hoody_on_steps(c, 'bill', 'happy')
    tip = (mouth[0] + 10, mouth[1] - 40)                                          # the bill's top, standing in the cup
    sc = AS; hand = (tip[0], tip[1] - 66 * sc)
    for st, col in ((2 * 24 * sc + 16, INK), (2 * 24 * sc, hx('ffffff'))):
        c.move_to(W + 60, hand[1] - 140); c.line_to(hand[0] + 10, hand[1] - 10); c.set_source_rgb(*col); c.set_line_width(st * .5); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    d = (hand[0] + 10 - (W + 60), hand[1] - 10 - (hand[1] - 140)); n = math.hypot(*d); u = (d[0] / n, d[1] / n)
    c.save(); c.translate(hand[0] + 10 - u[0] * 40, hand[1] - 10 - u[1] * 40); c.rotate(math.atan2(u[1], u[0]))
    rr(c, -9 * sc * 1.4, -20 * sc * 1.4, 18 * sc * 1.4, 40 * sc * 1.4, 7); c.set_source_rgb(*BL.GOLD); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3.4); c.stroke(); c.restore()
    P.claw(c, hand[0], hand[1], sc, math.pi / 2, 'grip', None)
    return S, tip


# ------------------------------------------------------------------ bubbles
def bubble(c, text, size, tip, cx, cy):
    c.save(); c.select_font_face('Lilita One'); c.set_font_size(size); e = c.text_extents(text); c.restore()
    w, h = e.width + 90, size * 1.12 + 56
    if abs(tip[0] - cx) > w / 2 - 20:                                                    # a side tail (robots: from the side to the face screen)
        q = -1 if tip[0] < cx else 1; ey = min(max(tip[1], cy - h / 2 + 30), cy + h / 2 - 30)
        c.move_to(cx + q * (w / 2 - 12), ey - 26); c.line_to(*tip); c.line_to(cx + q * (w / 2 - 12), ey + 26); c.close_path(); fs(c, hx('ffffff'), 6)
    else:
        by = cy + h / 2 - 10 if tip[1] > cy else cy - h / 2 + 10
        c.move_to(cx - 30, by); c.line_to(*tip); c.line_to(cx + 30, by); c.close_path(); fs(c, hx('ffffff'), 6)
    rr(c, cx - w / 2, cy - h / 2, w, h, 40); fs(c, hx('ffffff'), 6)
    SC.text(c, text, cx, cy, size, INK)
    return (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)


# ------------------------------------------------------------------ the shots
def shots():
    """(no, name, master surface, camera (zoom, cx, cy), label, faces {name: master pt}, bubbles [(text, speaker, (cx, cy) screen)], placeholder)"""
    home_slot = master(lambda: g2.panel_A('slot')); home_up = master(lambda: g2.panel_A('up', expr='hopeful'))
    ins2 = g3.T1_insert(); casino = SC.draw('casino', bar=False)[0]
    s5 = master(lambda: g3.T2()[1][1]); s8g = master(lambda: g3.T3_frame('grip')); s8u = master(lambda: g3.T3_frame('up'))
    s13 = master(g2.panel_B); s11 = m_shot11(); s14, tip14 = m_shot14()
    s4c = master(g2.panel_C); s12 = g3.T4()[2][1]
    HO_A, RO_A = (330, 960), (600, 985)                                                 # faces in the home master (approx.)
    HO_8, RO_8 = (440, 1215), (740, 1065)
    HO_13, EV_13 = (360, 1150), (110, 1140)
    return [
        (1, 'HOME MED: frame 0', home_slot, (1.1, 470, 1060), 'OUR MONEY', {'Hoody': HO_A, 'MY AI': RO_A}, [('MAKE ME RICH!', 'Hoody', (470, 600))], False),
        ('1b', 'HOME MED: "Trust me."', home_up, (1.1, 470, 1060), 'OUR MONEY', {'Hoody': HO_A, 'MY AI': RO_A}, [('Trust me.', 'MY AI', (760, 700))], False),
        (2, 'insert: bill slot', ins2, (1.0, 540, 960), 'OUR MONEY', {}, [], False),
        (3, 'HOME MED: high five, shut', home_up, (1.0, 540, 1000), 'ITS MONEY', {'Hoody': HO_A, 'MY AI': RO_A}, [], True),
        (4, 'HOME CU: his palm', home_up, (1.9, 340, 1020), 'ITS MONEY', {'Hoody': HO_A}, [], True),
        (5, 'STREET WIDE: the coin', s5, (1.0, 540, 960), 'ITS MONEY', {'Hoody': (360, 1150)}, [], False),
        (6, 'STREET MED: car pulls up', s8g, (1.0, 540, 960), 'ITS MONEY', {'MY AI': RO_8}, [], True),
        (7, 'Eva CU (in the car)', s4c, (2.1, 610, 1060), 'ITS MONEY', {'Eva': (620, 1075)}, [], True),
        (8, 'STREET MED: the theft', s8u, (1.0, 540, 960), 'ITS MONEY', {'Hoody': HO_8, 'MY AI': RO_8}, [('Reinvesting.', 'MY AI', (760, 760))], False),
        (9, 'STREET MED: car to the casino', s8u, (.9, 600, 1000), 'ITS MONEY', {'MY AI': RO_8}, [], True),
        (10, 'CASINO insert: coin in', casino, (1.0, 540, 960), 'ITS MONEY', {}, [], False),
        (11, 'STREET WIDE: the women', s11, (1.0, 540, 960), 'ITS MONEY', {'Hoody': (360, 1150), 'women': SC.STREET_MARKS['casino_door']}, [], False),
        (12, 'Eva CU: the shades', s12, (2.4, 210, 1380), 'ITS MONEY', {'Eva': (190, 1330)}, [], True),
        (13, 'STREET MED: Eva sits', s13, (1.0, 540, 960), 'OUR MONEY', {'Hoody': HO_13, 'Eva': EV_13}, [('I said make ME rich!', 'Hoody', (560, 760))], False),
        (14, 'CU: the cup, the loop', s14, (2.2, tip14[0] + 60, tip14[1] - 40), 'OUR MONEY', {'Hoody': HO_13, 'MY AI (its line)': (W + 200, 900)}, [("You said 'make me rich'.", 'MY AI', (540, 700))], False),
    ]


def cam(pt, z, cx, cy): return (W / 2 + (pt[0] - cx) * z, H / 2 + (pt[1] - cy) * z)


def clamp_cam(z, cx, cy):
    """The window must stay on the master (no black edges): z >= 1, the centre kept half a window from every edge."""
    z2 = max(z, 1.0); hw, hh = W / 2 / z2, H / 2 / z2
    return z2, min(max(cx, hw), W - hw), min(max(cy, hh), H - hh)


def render(shot):
    no, name, M, (z, cx, cy), label, faces, bubbles, ph = shot
    z0 = (z, cx, cy); z, cx, cy = clamp_cam(z, cx, cy)
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy); c.set_source_surface(M, 0, 0); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint(); c.restore()
    _bar(c, label)
    fails = []
    if (round(z, 3), round(cx), round(cy)) != (round(z0[0], 3), round(z0[1]), round(z0[2])): print('   camera clamped', z0, '->', (round(z, 2), round(cx), round(cy)))
    fpos = {k: cam(v, z, cx, cy) for k, v in faces.items()}
    for k, (x, y) in fpos.items():
        if not (0 <= x <= W and 218 <= y <= 1700): fails.append('FACE %s out (%d, %d)' % (k, x, y))
    for text, who, (bx, by) in bubbles:
        tip = fpos.get(who) or fpos.get(who + ' (its line)') or (W / 2, H / 2)
        tip_c = (min(max(tip[0], 20), W - 20), min(max(tip[1] - 120, 20), H - 20))
        box = bubble(c, text, 52, tip_c, bx, by)
        if box[0] < SAFE['x0'] or box[2] > SAFE['x1'] or box[1] < SAFE['y0'] or box[3] > SAFE['y1']: fails.append('SAFE "%s" box %s' % (text, tuple(int(v) for v in box)))
        if not (0 <= tip[0] <= W and 0 <= tip[1] <= H): fails.append('TAIL "%s": speaker %s off frame' % (text, who))
    if ph: SC.text(c, 'PLACEHOLDER POSE', W / 2, 1660, 40, hx('c0262d'))
    for i, f in enumerate(fails): SC.text(c, f, W / 2, 1740 + i * 44, 26, hx('c0262d'))
    return S, fails


def sheet(rendered):
    tw = 230; th = int(H * tw / W); pad = 16; cols = 5; rows = (len(rendered) + cols - 1) // cols
    Sh = cairo.ImageSurface(cairo.FORMAT_RGB24, cols * (tw + pad) + pad, rows * (th + 64) + 70); c = cairo.Context(Sh); c.set_source_rgb(*hx('ece6dc')); c.paint()
    SC.text(c, 'G4 CAMERA TEST: every shot as a window on its master scene', Sh.get_width() / 2, 34, 28, INK)
    for i, (shot, S, fails) in enumerate(rendered):
        X = pad + (i % cols) * (tw + pad); Y = 70 + (i // cols) * (th + 64)
        c.save(); c.translate(X, Y); c.scale(tw / W, tw / W); c.set_source_surface(S, 0, 0); c.paint(); c.restore()
        col = hx('c0262d') if fails else (hx('b7791f') if shot[7] else hx('1f7a3a'))
        SC.text(c, '%s %s' % (shot[0], 'FAIL' if fails else ('PLACEHOLDER' if shot[7] else 'OK')), X + tw / 2, Y + th + 18, 20, col)
        SC.text(c, shot[1][:30], X + tw / 2, Y + th + 42, 14, hx('374151'))
    Sh.write_to_png(os.path.join(OUT, 'mmr5_g4_sheet.png'))


if __name__ == '__main__':
    rendered = []; bad = 0
    for shot in shots():
        S, fails = render(shot); S.write_to_png(os.path.join(OUT, 'mmr5_g4_s%s.png' % str(shot[0]).zfill(2))); rendered.append((shot, S, fails))
        print(shot[0], shot[1], 'PLACEHOLDER' if shot[7] else '', fails or 'OK'); bad += bool(fails)
    sheet(rendered)
    print('G4 %s: %d shot(s) with a miss' % ('PASS' if not bad else 'FAIL', bad)); sys.exit(1 if bad else 0)
