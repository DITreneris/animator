"""MMR v6 part 1, shot 6 (21 Dec, Tomas "darom"; PLAN.md row 6: 2.0 s): v5 stage9/street_b.shot6 (the car arrives with
MY AI and Eva, Hoody sees them and gets up) plus MY AI's wave to Hoody with its claw-side hand, the one that missed the
high five in shot 3 (T6, q -1). g3.DRIVE_WAVE (opt-in) raises it from the cash; its elbow stays out (solve_fine).

  F0-33   v5: alone, the car in, the stop at 33
  F34-40  the hand comes up off the cash beside its head
  F40-54  three swings (side to side)
  F54-59  held up
  Hoody: up by 41 (v5), then stays standing, eyes on MY AI (STAY; v5 walked him off left from 42)
  python3 shot6.py      key stills -> keys/shot6_stills.png
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); V5 = os.path.join(HERE, '..', '..', 'v5')
sys.path.insert(0, V5); sys.path.insert(0, os.path.join(V5, 'stage9')); sys.path.insert(0, os.path.join(HERE, '..', 'gemini_hands'))
import g3, g4, street_b as SB

N = 60; UP0, UP1, SW1 = 34, 40, 54
WAVE = (-140, -200); SWING = 50                                                         # 21 Dec: higher (over its head line) and wider, to read at 270 px                                                         # RS units from its shoulder line: up and out on Hoody's side


def ease(x): x = min(1.0, max(0.0, x)); return x * x * (3 - 2 * x)


def wave_at(f):
    if f < UP0: return None
    u = ease((f - UP0) / (UP1 - UP0)); rest = (-104, 226)                               # from beside its hip (the cash hand) up
    sw = SWING * math.sin(2 * math.pi * (f - UP1) / ((SW1 - UP1) / 3)) if UP1 <= f < SW1 else 0.0
    return (rest[0] + (WAVE[0] - rest[0]) * u + sw, rest[1] + (WAVE[1] - rest[1]) * u)


STAY = True                                                                              # 21 Dec (Tomas): Hoody stays standing, watching the wave (v5 walked him off left at 42): he is still in the last wide before 7's photo of him


CAR_DX = -90                                                                           # round 4 (dead zones, Tomas 21 Dec): the car stops 90 px further left, MY AI's visor out of the apps' right rail (x > 950)


def face_at(f):
    """Round 2 (3 of 3 audits: he smiled at the robot that took his money): no second smile. The coin's smile while he
    sits, he sees the car, recognises it, the shock held through the wave, then crushed and flat to the cut."""
    if f < 12: return 'hopeful'
    if f < 22: return 'disbelief'
    if f < 30: return 'realise'
    if f < 44: return 'aghast'
    return 'deflated'


def frame(f):
    M0, z = SB.shot6(f); w = wave_at(f); fc = face_at(f)
    if STAY and f >= 42:                                                                   # v5's pose at 41, held (no walk off)
        SB.shot6(41); p = dict(g3.HOODY6[0]); p.update(gz=-8)
    else: p = g3.HOODY6[0]
    def M(c):
        g3.DRIVE_WAVE[0] = w; g3.HOODY6[0] = p; t3 = g3.T3_frame
        def T3(state, eva=True, hoody_expr=None, car_dx=0, hoody='stand'): return t3(state, eva, fc, car_dx + CAR_DX, hoody)
        g3.T3_frame = T3
        try: M0(c)
        finally: g3.DRIVE_WAVE[0] = None; g3.T3_frame = t3
    return M, z


def render(f, label='ITS MONEY'):
    """With Hoody's Gemini steps hands (H4) while he sits (F0-11; once up the car covers his hands), as part 2's shot 6."""
    import g2, h4
    if f >= 12:
        M, z = frame(f); return g4.render((6, 'F%d' % f, M, z, label, {}, [], False))
    M, z = frame(f); g2.STEPS_HANDS[0] = h4.draw_in_pair()                               # in place: the cat's tail stays in front of his cup hand (as in v5)
    try: return g4.render((6, 'F%d' % f, M, z, label, {}, [], False))
    finally: g2.STEPS_HANDS[0] = None


def still(fs=(0, 24, 33, 37, 40, 44, 48, 52, 56, 59)):
    from PIL import Image, ImageDraw
    sh = Image.new('RGB', (len(fs) * 216, 384 + 250), 'white'); dr = ImageDraw.Draw(sh)
    for i, f in enumerate(fs):
        S, fl = render(f)
        S.write_to_png('/tmp/s6.png'); im = Image.open('/tmp/s6.png').convert('RGB')
        sh.paste(im.resize((216, 384)), (i * 216, 24)); sh.paste(im.crop((560, 760, 1080, 1280)).resize((216, 216)), (i * 216, 414)); dr.text((i * 216 + 6, 6), 'F%d' % f, fill='black')
    out = os.path.join(HERE, 'keys', 'shot6_stills.png'); sh.save(out); return out


if __name__ == '__main__':
    print(still())
