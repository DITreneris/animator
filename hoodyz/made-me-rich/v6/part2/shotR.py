"""MMR v6 part 2, shot R (21 Dec; Tomas C: "neliko antroje dalyje prisiminimo apie pirmą dalį"): 0.8 s = 24 frames.
Part 1's last shot (7: the push into the photo on MY AI's phone) played backwards, F53 -> F22: part 2 opens on frame 0
("MAKE ME RICH!", the seam as before), the camera pulls out of the photo onto the phone, Eva and MY AI in the car, where
part 1 ended. The bar is ITS (Q2 A; the photo keeps its own OUR). Hoody's hug hand in the photo is H1 (shot 7's frame0()).
  python3 shotR.py     key stills -> keys/shotR_stills.png"""
import os, sys, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__)); V5 = os.path.join(HERE, '..', '..', 'v5')
for p in (V5, os.path.join(V5, 'stage9'), os.path.join(V5, 'stage6'), os.path.join(HERE, '..', 'gemini_hands'), os.path.join(HERE, '..', 'part1')):
    sys.path.insert(0, p)
import g4

N = 24; LABEL = 'ITS MONEY'; SRC0, SRC1 = 53, 22
_P7 = []


def p7():
    if not _P7:
        sp = importlib.util.spec_from_file_location('p1_shot7_for_R', os.path.join(HERE, '..', 'part1', 'shot7.py')); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); _P7.append(m)
    return _P7[0]


def frame(f):
    """Shot 7's frame at SRC0 -> SRC1, linear in its own frames (its eased push, reversed: slow out of the photo, then quicker)."""
    return p7().frame(SRC0 + (SRC1 - SRC0) * f / (N - 1))


def still(fs=(0, 6, 12, 18, 23)):
    from PIL import Image, ImageDraw
    sh = Image.new('RGB', (len(fs) * 216, 408), 'white'); d = ImageDraw.Draw(sh)
    for i, f in enumerate(fs):
        M, z = frame(f); S, _ = g4.render((0, 'R', M, z, LABEL, {}, [], False)); S.write_to_png('/tmp/r.png')
        sh.paste(Image.open('/tmp/r.png').convert('RGB').resize((216, 384)), (i * 216, 24)); d.text((i * 216 + 6, 6), 'R F%d' % f, fill='black')
    out = os.path.join(HERE, 'keys', 'shotR_stills.png'); sh.save(out); return out


if __name__ == '__main__':
    print(still())
