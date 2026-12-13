"""Comfort Zone V9 - Hoody's faces for shots 9-12 (Tomas 12 Dec, "visi a": the shock was the same face four times).
shock (9) -> realise (10) -> disbelief (11) -> resentment with clenched fists (12). The faces come from the rig's own parts (eyes,
brows, mouths); the fists are the rig's own 'fist' at the end of its own arms. New gesture: three variants of the resentful body as
black silhouettes, for two cold viewers, before anything goes into the film.
  python3 faces_v9.py -> cz9_faces.png, faces_test/{seq.png, body_a.png, body_b.png, body_c.png}"""
import os, sys, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import stage_v9 as ST, scene_v9 as SC, cam_v9 as CAM, g3_v9 as G
from scene_v9 import W, H, HS, MID, B_X
K = ST.K
K.FACES.setdefault('realise', ('big', ('worried', 'worried'), 'flat'))       # it dawns on him: eyes wide, the brows knit, the mouth shut
K.FACES.setdefault('disbelief', ('big', ('raised', 'flat'), 'wobble'))      # no... one brow up, the mouth wobbling
K.FACES.setdefault('resent', ('half', ('angry', 'angry'), 'frown'))         # lids down, brows in, the mouth turned down
waist = MID - 300 * HS
FIST = {q: ((B_X + q * 104 * HS, waist + 40 * HS), -q, 'fist', q) for q in (-1, 1)}   # both fists clenched, hanging by his hips (the rig's 'rest' line, closed)
BODY = dict(a=dict(arms=('free', 'free'), free=FIST, note='A fists clenched by his sides'),
            b=dict(arms=('hip', 'hip'), free=None, note='B hands on his hips'),
            c=dict(arms=('rest', 'ease'), free=None, note='C arms hang, the face only'))
SEQ = [('9 shock', 'shock', 'b0'), ('10 realise', 'realise', 'b0'), ('11 disbelief', 'disbelief', 'b0'), ('12 resentment', 'resent', 'a')]

def state(key, expr, body):
    st = dict(CAM.K[key]); h = dict(st['hoody_']); h['expr'] = expr
    b = BODY.get(body)
    if b: h['arms'] = b['arms']
    st['hoody_'] = h; return st, (b['free'] if b else None)

def draw(st, free, cam):
    if free: ST.CV.FREE.update(free)
    try: return CAM.shot(st, cam, 'HIS MEDAL')
    finally:
        ST.CV.FREE.clear(); ST.CV.FREE[-1] = ((B_X - 150, MID - 505 - G.TIP), -1, 'palm', -1)

def sil(body):
    st, free = state('18', 'resent', body); h = st['hoody_']
    if free: ST.CV.FREE.update(free)
    S = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ST.hoody(cairo.Context(S), **h)
    ST.CV.FREE.clear(); ST.CV.FREE[-1] = ((B_X - 150, MID - 505 - G.TIP), -1, 'palm', -1)
    T = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); t = cairo.Context(T); t.set_source_rgb(1, 1, 1); t.paint(); t.set_source_rgb(0, 0, 0); t.mask_surface(S, 0, 0); return T

if __name__ == '__main__':
    from PIL import Image, ImageDraw, ImageFont
    pil = lambda S: Image.frombuffer('RGBA', (W, H), bytes(S.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB') if isinstance(S, cairo.ImageSurface) else S
    font = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 22); os.makedirs(os.path.join(HERE, 'faces_test'), exist_ok=True)
    keys = dict(zip(('9 shock', '10 realise', '11 disbelief', '12 resentment'), ('13', '15', '17', '18')))
    cams = {'13': CAM.CAMS['WIDE'], '15': CAM.CAMS['WIDE'], '17': CAM.CAMS['TWO'], '18': CAM.CAMS['TWO']}
    out = Image.new('RGB', (4 * 432 + 3 * 300, 34 + 768 + 34 + 250), (22, 22, 22)); d = ImageDraw.Draw(out); seq = Image.new('RGB', (4 * 300, 300), 'white')
    for i, (t, expr, body) in enumerate(SEQ):
        st, free = state(keys[t], expr, body); im = pil(draw(st, free, cams[keys[t]])); d.text((i * 432 + 6, 6), t, fill=(255, 255, 0), font=font)
        out.paste(im.resize((432, 768)), (i * 432, 34))
        st2 = dict(st); face = pil(draw(st2, free, (3.2, B_X - 170, MID - 640))).crop((0, 300, 1080, 1380)).resize((300, 300)); seq.paste(face, (i * 300, 0))
        out.paste(face.resize((240, 240)), (i * 432, 34 + 768 + 34))
    for j, b in enumerate('abc'):
        s_ = pil(sil(b)).crop((B_X - 260, MID - 720, B_X + 260, MID + 30)).resize((270, 390)); s_.save(os.path.join(HERE, 'faces_test', 'body_%s.png' % b))
        out.paste(s_.resize((280, 404)), (4 * 432 + j * 300, 34)); d.text((4 * 432 + j * 300 + 4, 6), BODY[b]['note'], fill=(255, 255, 0), font=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 16))
    seq.save(os.path.join(HERE, 'faces_test', 'seq.png')); out.save(os.path.join(HERE, 'cz9_faces.png')); print('ok')
