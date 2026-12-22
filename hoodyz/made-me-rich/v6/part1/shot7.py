"""MMR v6 part 1, shot 7 (21 Dec, Tomas "darom"; PLAN.md row 7: 1.8 s): Eva in the car looks at MY AI's phone; on it, the
photo of Hoody at home with the piggy (part 1's frame 0); she raises an eyebrow; the camera pushes into the screen until
the photo fills the frame and is frame 0 (the label ITS -> OUR on the push, with the photo as its cause).
v5's shot 7 (Eva CU in the car, camera (2.2, 790, 1080)) is the base. MY AI holds the phone up with its claw-side hand
(the one that waved in 6): g3.DRIVE_WAVE puts the hand at the phone's foot, g3.DRIVE_AFTER draws the phone over it and
the thumb over the phone's front; g3.EVA_CAR turns her eyes to it (opt-ins, off by default: v5 unchanged).

  F0-9    she looks at the phone (calm)
  F10-21  one brow up ('amused': her signature brow, the smirk)
  F22-53  the push into the screen (log zoom), the label turns OUR at F40; F53 = frame 0 under the bar
  python3 shot7.py      key stills -> keys/shot7_stills.png
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); V5 = os.path.join(HERE, '..', '..', 'v5')
sys.path.insert(0, V5); sys.path.insert(0, os.path.join(V5, 'stage9')); sys.path.insert(0, os.path.join(V5, 'stage6')); sys.path.insert(0, os.path.join(HERE, '..', 'gemini_hands'))
import cairo
import g2, g3, g4
from frame0 import INK, hx, ell, fs, rr

N = 54; BROW, PUSH0, LABEL = 10, 22, 40
PUSH1 = 50                                                                             # round 2 (audit: the bezel still showed at 13.8 s): the push lands on F50, F50-53 held on the photo
BAR_FADE = (36, 42)                                                                    # round 2 (audit: two bars at 13.6 s): the outer bar fades out, the photo's own bar takes its place (master.py)
SHOW = 12; PH_LOW = (30, 70)                                                         # 21 Dec: F0-12 the phone comes up from its chest toward her (it shows her), then holds for the push
F0_FILM = 420 - N                                                                      # shot 7's first frame in part 1 (the blink and sway clock)
CAM = (2.2, 790, 1080)
PH = (772, 1118); SW = 54.0; SH = SW * 16 / 9; BEZ = 5.0                                 # the screen's centre and size (master px), exactly 9:16
_F0 = []
PHF = [PH]                                                                             # this frame's phone centre


def frame0():
    """Part 1's frame 0 (v5 shot 1 F0 through the seam camera), as a surface: the photo on the phone."""
    if not _F0:
        import s6_strip as S6
        g2.PREV_POSE[0] = None; g4.master(lambda: g2.panel_A('slot')); cam0 = g4.seam_cam(g2.CLAW0[0])
        import animatic as A_; A_.alive(0)                                                  # as the film draws its frame 0 (the film clock at 0)
        import h1; surf, fails, _ = h1.shot1_frame(0, cam0); _F0.append(surf)                 # frame 0 as part 1 draws it: with the Gemini hug hand (H1)
    return _F0[0]


def ease(x): x = min(1.0, max(0.0, x)); return x * x * (3 - 2 * x)


def phone(c, d):
    """MY AI's phone, upright, the screen to us; its mitt behind the foot, the thumb over the front's lower edge."""
    PH = PHF[0]
    x0, y0 = PH[0] - SW / 2, PH[1] - SH / 2
    rr(c, x0 - BEZ, y0 - BEZ * 2.2, SW + 2 * BEZ, SH + BEZ * 4.4, 8); c.set_source_rgb(*hx('20232c')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    c.save(); c.rectangle(x0, y0, SW, SH); c.clip(); c.translate(x0, y0); c.scale(SW / 1080, SH / 1920)
    c.set_source_surface(frame0(), 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
    RS = d['RS']; gy_ = PH[1] + SH * .30                                                   # phone grip (rules): palm behind, the thumb on the edge toward its body, two fingertips round the other edge
    ell(c, PH[0] + SW / 2 + 12 * RS + 2, gy_, 8 * RS, 11 * RS); fs(c, hx('ffffff'), max(2.5, 4 * RS))   # off the screen (on the bezel and out): at the push's end nothing of it is in frame
    for dy in (-9, 9): ell(c, PH[0] - SW / 2 - 11 * RS - 2, gy_ + dy * RS, 7 * RS, 7 * RS); fs(c, hx('ffffff'), max(2.5, 4 * RS))


def frame(f):
    import faces as K_                                                                     # noqa (the kit is loaded through g2)
    u = ease(f / SHOW); ph = (PH[0] + PH_LOW[0] * (1 - u), PH[1] + PH_LOW[1] * (1 - u)); PHF[0] = ph
    import animatic as A_; A_.alive(F0_FILM + f)                                          # blinks and MY AI's sway on part 1's clock
    grip = (ph[0] + 6, ph[1] + SH * .30)                                                 # the mitt behind the phone's lower third (hidden by it)
    expr = 'evacalm' if f < BROW else 'amused'; frame0(); wv = _grip_rs(grip)              # both rendered before the frame's own draw (a nested render inside it breaks g4.vector)
    def M(c):
        g3.EVA_CAR[0] = dict(expr=expr, gaze=50); g3.DRIVE_AFTER[0] = phone
        g3.DRIVE_WAVE[0] = wv                                                              # RS units from its shoulder line (solved inside g3)
        try:
            g3.T3_frame('drive', car_dx=g3.ACT_DX[0])
        finally: g3.EVA_CAR[0] = None; g3.DRIVE_AFTER[0] = None; g3.DRIVE_WAVE[0] = None
    t = ease((f - PUSH0) / (PUSH1 - PUSH0)) if f >= PUSH0 else 0.0
    br = 1 + .004 * math.sin(2 * math.pi * f / 60) if f < PUSH0 else 1.0                   # held part: the camera breathes (stage 10's breath)
    ze = 1080 / SW; z = CAM[0] * br * (ze / CAM[0]) ** t
    p0 = ((PH[0] - CAM[1]) * CAM[0] + 540, (PH[1] - CAM[2]) * CAM[0] + 960)                  # where the screen sits at the start
    p = (p0[0] + (540 - p0[0]) * t, p0[1] + (960 - p0[1]) * t)                             # it slides to the frame's centre as it grows
    cx = PH[0] - (p[0] - 540) / z; cy = PH[1] - (p[1] - 960) / z
    return g4.vector(M), (z, cx, cy)


_RS = []


def _grip_rs(grip):
    """The grip point as DRIVE_WAVE's (dx, dy) in RS units from (mx, rgy - 280 RS): mx, rgy, RS read once from a probe."""
    if not _RS:
        box = {}
        def probe(c, d): box.update(d)
        g3.DRIVE_AFTER[0] = probe
        S = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1920)
        try: g4.vector(lambda c: g3.T3_frame('drive', car_dx=g3.ACT_DX[0]))(cairo.Context(S))
        finally: g3.DRIVE_AFTER[0] = None
        _RS.append(box)
    d = _RS[0]
    return ((grip[0] - d['mx']) / d['RS'], (grip[1] - (d['rgy'] - 280 * d['RS'])) / d['RS'])


def label(f): return 'OUR MONEY' if f >= LABEL else 'ITS MONEY'


def bar_alpha(f): return 1.0 - ease((f - BAR_FADE[0]) / (BAR_FADE[1] - BAR_FADE[0]))


def still(fs_=(0, 9, 14, 22, 30, 36, 40, 46, 50, 53)):
    from PIL import Image, ImageDraw
    sh = Image.new('RGB', (len(fs_) * 216, 384 + 24), 'white'); dr = ImageDraw.Draw(sh)
    for i, f in enumerate(fs_):
        M, z = frame(f); S, fl = g4.render((7, 'F%d' % f, M, z, label(f), {}, [], False))
        S.write_to_png('/tmp/s7.png'); im = Image.open('/tmp/s7.png').convert('RGB')
        sh.paste(im.resize((216, 384)), (i * 216, 24)); dr.text((i * 216 + 6, 6), 'F%d' % f, fill='black')
        if f == 22: im.save(os.path.join(HERE, 'keys', 'shot7_F22_full.png'))
    out = os.path.join(HERE, 'keys', 'shot7_stills.png'); sh.save(out); return out


if __name__ == '__main__':
    print(still())
