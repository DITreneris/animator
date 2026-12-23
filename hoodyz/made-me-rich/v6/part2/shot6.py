"""MMR v6 part 2, shot 6 (21 Dec; PLAN.md row 6, Q4 A: 1.0 s): v5 stage9/street_b.shot6 shortened to 30 frames, the coin
already in his cup (v5's seated pose has it). Its whole action is kept (alone, the car in and its stop, he gets up, he
walks off left round the car's tail: shot 8 opens with him walking in from the left, as in v5), re-timed piecewise:
  v5 F0-12 (alone)       -> F0-6
  v5 F12-41 (car, rise)  -> F6-19
  v5 F42-59 (walk off)   -> F19-29   (1.6x, the walk still reads as a walk)
  Hoody's hands: Gemini H4 (render()).
  python3 shot6.py     key stills -> keys/shot6_stills.png"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); V5 = os.path.join(HERE, '..', '..', 'v5')
sys.path.insert(0, V5); sys.path.insert(0, os.path.join(V5, 'stage9')); sys.path.insert(0, os.path.join(HERE, '..', 'gemini_hands'))
import g4, street_b as SB

N = 20                                                                                  # round 2 (audit: he vanished behind the car and reappeared in front): cut on F19, he is up; no walk off
KEYS = ((0, 0), (6, 12), (19, 41), (29, 59))


def v5f(f):
    for (a, A), (b, B) in zip(KEYS, KEYS[1:]):
        if a <= f <= b: return A + (B - A) * (f - a) / (b - a)
    return 59


def frame(f): return SB.shot6(v5f(f))


def render(f, label='ITS MONEY'):
    """With Hoody's Gemini steps hands (H4, painted on the same seated pose: wrists within 1 px of its anchor at F0):
    g2.STEPS_HANDS records his two wrists at camera 1 and draws no coded hand; the cuts ride the wrists (turned with the
    forearm), the camera scales them. Only while he sits (v5 F0-11): once up, he is behind the car, which covers his hands."""
    import g2, h4
    if v5f(f) >= 12:                                                                       # up behind the car: the car covers his hands (H5 not needed); a laid cut would sit on the car
        M, z = frame(f); return g4.render((6, 'F%d' % f, M, z, label, {}, [], False))
    M, z = frame(f); g2.STEPS_HANDS[0] = h4.draw_in_pair()                               # in place: the cat's tail stays in front of his cup hand (as in v5)
    try: return g4.render((6, 'F%d' % f, M, z, label, {}, [], False))
    finally: g2.STEPS_HANDS[0] = None


def still(fs=(0, 4, 8, 12, 16, 19, 22, 26, 29)):
    from PIL import Image, ImageDraw
    sh = Image.new('RGB', (len(fs) * 216, 408), 'white'); d = ImageDraw.Draw(sh)
    for i, f in enumerate(fs):
        S, _ = render(f); S.write_to_png('/tmp/p6.png')
        sh.paste(Image.open('/tmp/p6.png').convert('RGB').resize((216, 384)), (i * 216, 24)); d.text((i * 216 + 6, 6), 'F%d (v5 %.0f)' % (f, v5f(f)), fill='black')
    out = os.path.join(HERE, 'keys', 'shot6_stills.png'); sh.save(out); return out


if __name__ == '__main__':
    print(still())
