"""MMR v6 part 2, shot 13 (21 Dec; PLAN.md row 13: 2.4 s = 72 frames): v5 stage9/shades_t8.shot13 (T8, Tomas's D: Eva
with the shades on, the chin, the glint; the $100 drifts into Hoody's cup, ITS -> OUR on F26 as it lands; F33 the grin)
plus 0.4 s more on the grin (the tester's set: shot 9's 0.4 s goes here): v5 F0-59, then F60-71 its last frame held
alive (the film's breath, blinks, the cat's tail). Hoody's hands: Gemini H4 (his steps pose is H4's own: both wrists
within 1 px of its anchor on every frame).
  python3 shot13.py     key stills -> keys/shot13_stills.png"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); V5 = os.path.join(HERE, '..', '..', 'v5')
sys.path.insert(0, V5); sys.path.insert(0, os.path.join(V5, 'stage9')); sys.path.insert(0, os.path.join(HERE, '..', 'gemini_hands'))
import g2, g4, shades_t8 as T8

N = 95; V5N = 60; ARR = 14                                                              # round 2 (Tomas B): F0-13 Eva walks in from the left and sits; v5's 60 from F14; held to F94
F0_FILM = 24 + 20 + 57 + 33 + 45 + 36                                                   # shot 13's first frame in part 2 (R, 6, 8, 9, 10, 11): the blink/sway/wag clock
WALK1 = 10  # (unused since the blend)                                                                              # F0-9 the walk in (standing); F10-13 she drops onto the step and settles (try 1: a 90 px lowered seat read as stiff long legs)


SIT = (7, 11, 13)                                                                        # round 3 (Tomas A, try 3): F0-6 walk in, F7-11 the hips go down onto the step (feet fixed), F11-13 a small settle


def _eva_lower(c, x, hip, feet, s, t):
    """Eva below the waist, one rig for standing (t 0) to seated (t 1): fixed-length thighs and shins from the hips to
    feet fixed on the step, the knees spreading and rising as she sits; the skirt from the waist to just over the knees."""
    from cast import CV
    import frame0 as F0
    kx = (14 + 26 * t) * s; ky = (hip + feet) / 2 + ((hip + 26 * s) - (hip + feet) / 2) * t
    F0.ell(c, x, hip + 6 * s, (40 + 46 * t) * s, 12 * s * t); c.set_source_rgba(.1, .12, .2, .22 * t); c.fill()
    for q in (-1, 1): F0.ell(c, x + q * 46 * s, feet + 2, 40 * s, 9 * s); c.set_source_rgba(.1, .12, .2, .25); c.fill()
    for q in (-1, 1):
        kn = (x + q * kx, ky); ft = (x + q * 46 * s, feet)
        CV.taper(c, [kn, ((kn[0] + ft[0]) / 2, (kn[1] + ft[1]) / 2), (ft[0], ft[1] - 14 * s)], [42 * s, 38 * s, 30 * s], CV.SKIN_E)
        F0.ell(c, ft[0] + q * 6 * s, ft[1] - 4 * s, 34 * s, 16 * s); F0.fs(c, F0.hx('1f2230'), max(3, 5 * s))
    hem = ky + (18 - 0 * t) * s; wide = (60 + 14 * t) * s                                    # the skirt: waist to just over the knees, flaring a little as they spread
    c.move_to(x - 70 * s, hip - 50 * s); c.line_to(x + 70 * s, hip - 50 * s); c.line_to(x + kx + wide * .55, hem)
    c.curve_to(x + 20 * s, hem + 12 * s, x - 20 * s, hem + 12 * s, x - kx - wide * .55, hem); c.close_path(); F0.fs(c, CV.COAT, max(3, 6 * s))


def _eva(c, x, hip, t, tilt=0.0):
    """Eva at hip height `hip`: eva2's upper body (as eva_steps draws it, clipped above the hips) over _eva_lower."""
    from cast import CV
    s = g2.ES; egy = hip + 300 * s
    CV.EVA_PH['steps_shades'] = g2.STEPS_EVA; _ph = CV.phone; CV.phone = lambda *a, **k: None
    c.save(); c.rectangle(-2000, 0, 6000, hip - 20 * s); c.clip()
    try: CV.eva2(c, x, egy, s, 'amused', pose='steps_shades', gaze=14, head_tilt=tilt)
    finally: CV.phone = _ph; c.restore()
    _eva_lower(c, x, hip, T8.FEET_Y, s, t)
    g2.eva_shades_on(c, x, egy - 690 * s, s, tilt)


def eva_arrive(c, f):
    """Round 3 (try 3; tries 1-2: a lowered seat read as stiff legs, a dissolve read as a ghost): one opaque rig from the
    walk to the seat. F0-6 she walks in from the left edge (a step bob), F7-11 her hips ease down from standing height
    onto the step while her feet stay put, F11-13 a 6 px settle; F14 on, v5's seated Eva (eva_steps) takes over."""
    s = g2.ES; ex = T8.EX; stand = T8.FEET_Y - 300 * s; seat = T8.SEAT_Y
    if f < SIT[0]:
        u = T8.ease(f / (SIT[0] - 1)); x = ex - 300 * (1 - u); bob = -10 * abs(math.sin(math.pi * f / 3.5))
        return _eva(c, x, stand + bob, 0.0)
    if f < SIT[1]:
        t = T8.ease((f - SIT[0] + 1) / (SIT[1] - SIT[0] + 1)); return _eva(c, ex, stand + (seat - stand) * t, t)
    return _eva(c, ex, seat + (6 if f == SIT[1] else 2 if f == SIT[1] + 1 else 0), 1.0)


def draw(c, f):
    """v5 shades_t8.draw with Eva's arrival before it (F0-13): the bill stays in the casino until v5's F0."""
    lf = f - ARR
    if lf >= 0: return T8.draw(c, min(lf, V5N - 1))
    T8.SC.street(c); eva_arrive(c, f)
    g2.hoody_steps(c, T8.HX, T8.SEAT_Y, T8.FEET_Y, 'empty', 'sheepish', gaze=-6)          # he glances at her as she sits
    T8.P.sign(c, T8.SC.STREET_PROPS[1][1][0], T8.FEET_Y - 4, .62)
    T8.C.ST.cat(c, T8.SC.STREET_MARKS['cat'][0] + 40, T8.FEET_Y - 70, T8.CS, 'awake', look=-1)


def frame(f):
    import animatic as A_
    A_.alive(F0_FILM + f); z = T8.shot13(0)[1]
    u = T8.ease((f - ARR - 33) / (N - 1 - ARR - 33))                                       # polish: the slow push onto his grin and the bill, from the grin to the cut
    z = (z[0] + .14 * u, z[1] + (380 - z[1]) * u, z[2] + (1250 - z[2]) * u)
    return g4.vector(lambda c: draw(c, f)), z


def label(f): return T8.label13(min(max(0, f - ARR), V5N - 1))


def render(f):
    """The H4 cuts drawn in place (h4.draw_in_pair), so the cat's tail stays in front of his cup hand as in v5."""
    import h4
    M, z = frame(f); g2.STEPS_HANDS[0] = h4.draw_in_pair()
    try: return g4.render((13, 'F%d' % f, M, z, label(f), {}, [], False))
    finally: g2.STEPS_HANDS[0] = None


def still(fs=(0, 3, 6, 8, 10, 12, 14, 26, 40, 47, 70, 94)):
    from PIL import Image, ImageDraw
    sh = Image.new('RGB', (len(fs) * 216, 384 + 250), 'white'); d = ImageDraw.Draw(sh)
    for i, f in enumerate(fs):
        S, _ = render(f); S.write_to_png('/tmp/p13.png'); im = Image.open('/tmp/p13.png').convert('RGB')
        sh.paste(im.resize((216, 384)), (i * 216, 24)); sh.paste(im.crop((150, 1150, 650, 1650)).resize((216, 216)), (i * 216, 414)); d.text((i * 216 + 6, 6), 'F%d' % f, fill='black')
    out = os.path.join(HERE, 'keys', 'shot13_stills.png'); sh.save(out); return out


if __name__ == '__main__':
    print(still())
