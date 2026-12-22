"""MMR v6 H6 (21 Dec): Hoody's hands in shot 8 (v5 stage9/street_b.shot8, part 2's 8): the cup held up to MY AI and
the other hand; two Gemini paints: H6a (F36, the other hand down) and H6b (F66, the other hand out: "Seriously?").
g2.STEPS_HANDS (list) records the two wrists (the other hand first, the cup hand second) and draws no coded hand;
the other hand is H6b's once its wrist is up (y < 1540 master px), else H6a's; the cup hand is H6a's all shot. The cup stays the rig's.
  python3 h6.py      builds both cuts and a review sheet of shot 8
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); V5 = os.path.join(HERE, '..', '..', 'v5')
sys.path.insert(0, V5); sys.path.insert(0, os.path.join(V5, 'stage9')); sys.path.insert(0, HERE)
import gcut
D = os.path.join(HERE, 'poses', 'H6'); NAMES = ('other', 'cup'); UP_Y = 1540


def wrists_of(f):
    import cairo, g2, g4, street_b as SB
    M, z = SB.shot8(f); g2.STEPS_HANDS[0] = []; g2.STEPS_DEV[0] = True
    try: g4.render((8, 'F%d' % f, M, (1.0, 540, 960), '', {}, [], False)); return list(g2.STEPS_HANDS[0])
    finally: g2.STEPS_HANDS[0] = None; g2.STEPS_DEV[0] = False


def build():
    for tag, f in (('H6a', 36), ('H6b', 66)):
        print(tag, gcut.build(D, tag, wrists_of(f), NAMES, cup='cup'))


def render(f, label='ITS MONEY', faces=None, bubbles=None):
    import g2, g4, street_b as SB
    W = wrists_of(f); M, z = SB.shot8(f); g2.STEPS_HANDS[0] = []
    try: S, fails = g4.render((8, 'F%d' % f, M, z, label, faces or {}, bubbles or [], False))
    finally: g2.STEPS_HANDS[0] = None
    if len(W) == 2:
        tag = 'H6b' if W[0][0][1] < UP_Y else 'H6a'
        gcut.lay(S, D, tag, W, NAMES, z, only=('other',))
        gcut.lay(S, D, 'H6a', W, NAMES, z, only=('cup',))                       # one cup hand all shot (H6b's painted cup sat wider than the rig's: a double edge)
    return S, fails


if __name__ == '__main__':
    from PIL import Image
    build()
    fs = (12, 24, 36, 48, 52, 56, 60, 66, 74); sh = Image.new('RGB', (len(fs) * 216, 384 + 220), 'white')
    for i, f in enumerate(fs):
        S, fl = render(f); S.write_to_png('/tmp/h6f.png'); im = Image.open('/tmp/h6f.png').convert('RGB')
        sh.paste(im.resize((216, 384)), (i * 216, 0)); sh.paste(im.crop((60, 1060, 760, 1760)).resize((216, 216)), (i * 216, 388))
    sh.save(os.path.join(D, 'H6_shot8_review.png'))
