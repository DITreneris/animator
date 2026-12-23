"""MMR v6 part 2, shot 8 (21 Dec; PLAN.md row 8: 2.5 s): v5 stage9/street_b.shot8 (75 frames: he walks in from the car's
tail, the robot takes the coin from his cup, "Reinvesting.") with Hoody's Gemini hands H6 (gemini_hands/h6.py: H6a the
other hand down and the cup hand, H6b the other hand out for 'Seriously?').
  python3 shot8.py     key stills -> keys/shot8_stills.png"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); V5 = os.path.join(HERE, '..', '..', 'v5')
sys.path.insert(0, V5); sys.path.insert(0, os.path.join(V5, 'stage9')); sys.path.insert(0, os.path.join(HERE, '..', 'gemini_hands'))
import g4

N = 75 - 18; OFF = 18                                                                  # round 2: opens on v5 F18, he is already at the car's door (the walk-in from the left cut: it read as a teleport)


_SH = []


def render(f, label='ITS MONEY'):
    """With "Reinvesting." from its line's frame (v5 timing: 395 - 360 = F35), v5's faces and bubble."""
    import h6
    if not _SH: _SH.append({str(s[0]): s for s in g4.shots()}['8'])
    f = f + OFF; sh = _SH[0]; on = f >= 35
    faces = sh[5] if f >= 18 else {'MY AI': sh[5]['MY AI']}
    return h6.render(f, label, faces if on else {}, sh[6] if on else [])


def still(fs=(0, 12, 24, 36, 48, 56, 62, 68, 74)):
    from PIL import Image, ImageDraw
    sh = Image.new('RGB', (len(fs) * 216, 408), 'white'); d = ImageDraw.Draw(sh)
    for i, f in enumerate(fs):
        S, _ = render(f); S.write_to_png('/tmp/p8.png')
        sh.paste(Image.open('/tmp/p8.png').convert('RGB').resize((216, 384)), (i * 216, 24)); d.text((i * 216 + 6, 6), 'F%d' % f, fill='black')
    out = os.path.join(HERE, 'keys', 'shot8_stills.png'); sh.save(out); return out


if __name__ == '__main__':
    print(still())
