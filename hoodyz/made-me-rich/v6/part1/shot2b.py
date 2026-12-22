"""v6 part 1, shot 2b (1.5 s = 45 frames). Tomas 21 Dec: staging A, after the pig on its side failed (the robot's arm folded
into a V at the slot's height). The pig stays upright on the desk, as in frame 0; Hoody shakes it; the $100 rises out of
the top slot into MY AI's pincer, which is already waiting there (it knows), and the robot draws it up with frame 0's
approved arm (g2.panel_A's motion path, unchanged): the same gesture as shot 1's tug, now caused by Hoody himself.

Stills first (hands audit): REACH (the pincer waiting at the slot while he shakes), PULL (half out, the grip plain),
WIN (out, held up to its side, clear of both faces), each at full size and at 270 px.
python3 part1/shot2b.py   the three stills
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); V5 = os.path.join(HERE, '..', '..', 'v5')
sys.path.insert(0, V5)
import g2, g4, props as P
import s6_strip as S6                                                               # the film's faces (mmr_dawn, mmr_hopeful)

KB = P.SEAM_BILL_K
sys.path.insert(0, os.path.join(HERE, '..', 'gemini_hands')); import h1, h1_rot
H1 = [True]                                                                          # 21 Dec: Hoody's hug hand = the Gemini cut-out (gemini_hands/h1.py); False = the coded mitt
STILLS = {
    'REACH': (dict(grip=(0, 110 * KB - 10), pig=(6, -4), lean=4, rot=0.06, out=False), 'worried'),   # the bill still inside; he shakes
    'PULL': (dict(grip=(10, 50 * KB), pig=(-8, 0), lean=-6, rot=0.0, out=False), 'shock'),            # half out, between the fingers
    'WIN': (None, 'mmr_dawn'),                                                                        # out, up to its side (1b's place)
}


def cam():
    g2.PREV_POSE[0] = None; g4.master(lambda: g2.panel_A('slot')); return g4.seam_cam(g2.CLAW0[0])


# the move (Tomas 21 Dec: the stills "good"): the shake, the bill rises into the waiting pincer, the pause, the pull, out and up
ROCK = [(0, 0), (4, .06), (8, -.05), (12, .07), (15, -.08), (19, .05), (23, .09), (26, 0)]
BOB = [(0, 0), (4, -6), (8, 2), (12, -7), (15, 3), (19, -5), (23, -8), (26, 0)]
RISE0, RISE1, GRAB, PULL0, OUT_F, END = 26, 31, 31, 33, 38, 44
EDGE_Y = 110 * KB - 10                                                             # the pincer waits with its grip just over the slot                                         # the grip's drop below frame 0's: the bill inside; its edge just out


def key(f, seq): return S6.key(f, seq)


def motion(f):
    """(mo, expr, robot eye) for 2b's frame f (F38 on: shot 1's own out-and-up motion, F28-F40 of it, time-compressed)."""
    if f >= OUT_F: mo, _ = S6.motion(28 + (f - OUT_F) * 2); ex = 'shock' if f < 40 else 'mmr_dawn'; return mo, ex, ('happy', (-10, 2)) if f >= 40 else ('focus', (-20, 10))
    if f < PULL0:
        mo = dict(grip=(0, EDGE_Y), sink=(400 if f < RISE0 else key(f, [(RISE0, 260), (RISE1, 0)])), pig=(0, key(f, BOB)), lean=key(f, BOB) * .5, rot=key(f, ROCK), out=False)
    else:
        e = S6.ease_io((f - PULL0) / (OUT_F - PULL0)); mo = dict(grip=(28 * e, EDGE_Y + (-30 - EDGE_Y) * e), pig=(-20 * e, 0), lean=-20 * e, rot=0.0, out=False)
    ex = 'doubt' if f < RISE1 - 2 else ('hopeful' if f < PULL0 else 'shock')
    eye = ('happy', (-14, 4)) if f < 20 else (('open', (-18, 8)) if f < 26 else ('focus', (-20, 10)))
    return mo, ex, eye


def frame(f, c0):
    if f >= OUT_F and S6.BETA_OUT[0] is None:                                         # the bill's angle as it leaves the slot (as shot 1 does)
        keep = g2.PREV_POSE[0]; mo, ex, _ = motion(OUT_F - 1); g4.master(lambda: g2.panel_A('slot', expr=ex, mo=mo)); S6.BETA_OUT[0] = g2.MO['beta']; g2.PREV_POSE[0] = keep
    mo, ex, eye = motion(f); g2.ROBOT_EYE[0] = eye; g2.BILL_SINK[0] = mo.pop('sink', 0) if mo else 0
    z = c0                                                                          # the seam camera held: 2c cuts in after (a pull-back over 6 frames read as a jolt)
    try:
        if H1[0]:                                                                    # the Gemini hug hand, turning with the pig (h1_rot: one cut per even frame F0..F30)
            g2.HUG_HAND[0] = {}
            try: M = g4.master(lambda: g2.panel_A('slot', expr=ex, mo=mo)); wr = g2.HUG_HAND[0].get('wr')
            finally: g2.HUG_HAND[0] = None
            S, fails = g4.render((2, 'F%d' % f, M, z, 'OUR MONEY', {}, [], False))
            if wr: h1_rot.lay(S, f, wr, z)
            return S, fails
        M = g4.master(lambda: g2.panel_A('slot', expr=ex, mo=mo))
    finally:
        g2.ROBOT_EYE[0] = None; g2.BILL_SINK[0] = 0
    return g4.render((2, 'F%d' % f, M, z, 'OUR MONEY', {}, [], False))


def review(fs=(0, 4, 12, 24, 28, 31, 33, 36, 39, 44)):
    from PIL import Image, ImageDraw
    c0 = cam(); g2.PREV_POSE[0] = None; S6.BETA_OUT[0] = None; ims = {}
    for f in range(0, END + 1):                                                       # every frame in order (the arm solve follows the previous pose)
        s, fails = frame(f, c0)
        if f in fs: p = '/tmp/s2bA_%02d.png' % f; s.write_to_png(p); ims[f] = p
        if fails: print(f, fails)
    sheet = Image.new('RGB', (270 * len(fs), 510), 'white'); d = ImageDraw.Draw(sheet)
    for i, f in enumerate(fs):
        sheet.paste(Image.open(ims[f]).convert('RGB').resize((270, 480)), (i * 270, 26)); d.text((i * 270 + 6, 6), 'F%d' % f, fill='black')
    sheet.save(os.path.join(HERE, 'keys', 'shot2b_A_review.png'))


def still():
    from PIL import Image, ImageDraw
    os.makedirs(os.path.join(HERE, 'keys'), exist_ok=True)
    c0 = cam(); full = []
    for name in ('REACH', 'PULL', 'WIN'):
        mo, ex = STILLS[name]
        if name == 'WIN':
            S6.BETA_OUT[0] = None; g2.PREV_POSE[0] = None
            mo27, _ = S6.motion(27); g4.master(lambda: g2.panel_A('slot', expr='shock', mo=mo27)); S6.BETA_OUT[0] = g2.MO['beta']
            mo, _ = S6.motion(40)
        g2.PREV_POSE[0] = None
        M = g4.master(lambda: g2.panel_A('slot', expr=ex, mo=mo))
        s, fails = g4.render((2, name, M, c0 if name != 'WIN' else S6.camera(40, c0), 'OUR MONEY', {}, [], False))
        p = os.path.join(HERE, 'keys', 'shot2b_A_%s.png' % name); s.write_to_png(p); full.append(p)
        if fails: print(name, fails)
    sheet = Image.new('RGB', (3 * 545 + 3 * 275, 1000), 'white'); d = ImageDraw.Draw(sheet)
    for i, p in enumerate(full):
        im = Image.open(p).convert('RGB'); sheet.paste(im.resize((540, 960)), (i * 545, 34)); d.text((i * 545 + 6, 8), os.path.basename(p)[11:-4] + '  (540)', fill='black')
        sheet.paste(im.resize((270, 480)), (3 * 545 + i * 275, 34)); d.text((3 * 545 + i * 275 + 4, 8), '270 px', fill='black')
    sheet.save(os.path.join(HERE, 'keys', 'shot2b_A_stills.png'))


if __name__ == '__main__':
    review() if 'review' in sys.argv else still()
