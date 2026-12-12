"""Comfort Zone V9 - prop sheet: HIS SLIPPERS (Tomas 12 Dec: "the slippers are the worst; a detailed prop sheet, several slipper shots").
Four cold mute reads missed that the robot takes HIS slippers. Measured cause: the slippers are peach (d98c5f) on an orange rug
(e0905a-ish): no contrast, ~65 px wide in the wide shot (~16 px on a phone), and nothing ties them to Hoody.
The sheet shows the current pair and three designs side by side, each in the film's own frames, at full size and at feed size (270 px):
  1 alone, big (the design)   2 shot 1: on his feet, pointing   3 shot 3: left empty on the rug   4 FEET: the robot steps in
  5 shot 14: on the robot on the sofa
  python3 props_slippers_v9.py -> cz9_props_slippers.png (nothing in the film changes until Tomas picks)"""
import os, sys, math, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import scene_v9 as SC, stage_v9 as ST, cast_cz2 as CV, cam_v9 as CAM
import motion_v9 as MV
from scene_v9 import hx, fs, ell, rr, txt, INK
from PIL import Image, ImageDraw, ImageFont

def body_path(c):
    c.move_to(-30, 8); c.curve_to(-32, -16, -4, -24, 14, -16); c.curve_to(34, -10, 46, -2, 44, 10); c.line_to(-30, 10); c.close_path()

def draw(c, style):
    """One slipper in its own units (toe to +x, sole on y=10), as the film draws it."""
    if style == 'now':
        body_path(c); fs(c, hx('d98c5f'), 5)
        for i in range(5): ell(c, -18 + i * 9, -16 + abs(i - 2) * 2, 8, 6); c.set_source_rgb(*hx('f6e3cf')); c.fill()
    elif style == 'hoodie':                                              # his hoodie as a slipper: navy, the hood's rim round the opening, two white drawstrings
        c.rectangle(-32, 6, 78, 8); c.set_source_rgb(*hx('f2f2f2')); c.fill()                       # a white sole: it parts the navy from the rug
        body_path(c); fs(c, hx('22305e'), 5)
        c.move_to(-26, -6); c.curve_to(-24, -20, 2, -24, 14, -16); c.set_source_rgb(*hx('3a4f8f')); c.set_line_width(9); c.stroke()   # the hood's rim
        for dx in (12, 22):
            c.move_to(dx, -14); c.curve_to(dx + 4, -6, dx - 2, 0, dx + 3, 6); c.set_source_rgb(1, 1, 1); c.set_line_width(4); c.stroke()
            ell(c, dx + 3, 7, 3.5, 3.5); c.set_source_rgb(1, 1, 1); c.fill()
    elif style == 'bunny':                                               # big white bunny slippers: ears up, pink inside, two eyes: a silhouette nobody misses
        for ex, r in ((14, -.25), (26, .18)):
            c.save(); c.translate(ex, -14); c.rotate(r); ell(c, 0, -22, 7, 22); fs(c, hx('fbfbfb'), 4); ell(c, 0, -20, 3.5, 15); c.set_source_rgb(*hx('f4a7b9')); c.fill(); c.restore()
        body_path(c); fs(c, hx('fbfbfb'), 5)
        for ex in (26, 34): ell(c, ex, -6, 2.6, 3.2); c.set_source_rgb(*INK); c.fill()
        ell(c, 42, 2, 3, 2.4); c.set_source_rgb(*hx('f4a7b9')); c.fill()
        ell(c, -18, -12, 10, 5); c.set_source_rgb(*hx('f4a7b9')); c.fill()                       # the opening, pink inside
    elif style == 'final': SC.bunny(c)
    elif style == 'monogram':                                            # navy with a big white H: his name on it
        c.rectangle(-32, 6, 78, 8); c.set_source_rgb(*hx('f2f2f2')); c.fill()
        body_path(c); fs(c, hx('22305e'), 5)
        ell(c, 18, -5, 13, 12); c.set_source_rgb(1, 1, 1); c.fill()
        txt(c, 'H', 18, -4, 18, hx('22305e'), lw=0)

K_BIG = {'final': 1.25, 'now': 1.0, 'hoodie': 1.35, 'bunny': 1.35, 'monogram': 1.35}    # the new designs 35 % bigger (the wide shot: ~88 px, ~22 px on a phone)

def install(style):
    if style == 'final': SC.slipper = SLIP0; ST.shoe = SHOE0; CV.shoe = SHOE0; return
    """Swap the film's two slipper painters (on the floor; on feet) for this design."""
    KB = K_BIG[style]
    def slipper(c, x, y, q=1, s=.877):
        SC.shadow(c, x + q * 6, y + 8, 40 * s * KB, .3)
        c.save(); c.translate(x, y); c.scale(q * s * KB, s * KB); draw(c, style); c.restore()
    def shoe(c, x, y, s, q, k=1.2, toe=0.0, _old=SHOE0):
        m = ST.FEET['mode']; m = m.get(q, 'shoes') if isinstance(m, dict) else m
        if m != 'slippers': return _old(c, x, y, s, q, k, toe)
        tip = ST.FEET.get('tip', 0)
        c.save(); c.translate(x, y + tip); c.rotate(toe); c.scale(q * s * k * KB, s * k * KB)
        if tip: c.translate(36, 8); c.rotate(.46); c.translate(-36, -8)
        draw(c, style); c.restore()
    SC.slipper = slipper; ST.shoe = shoe; CV.shoe = shoe
SHOE0 = ST.shoe; SLIP0 = SC.slipper

def alone(style, w=420, h=300):
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); c = cairo.Context(S); c.set_source_rgb(*hx('e3925a')); c.paint()   # on the rug's own orange
    for q, x in ((-1, 150), (1, 270)):
        c.save(); c.translate(x, 190); c.scale(q * 2.6, 2.6); draw(c, style); c.restore()
    return Image.frombuffer('RGBA', (w, h), bytes(S.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB')

def frame(n, crop=None):
    im = MV.picture(n)
    return im.crop(crop) if crop else im

if __name__ == '__main__':
    F = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'; fb = ImageFont.truetype(F, 26); fs_ = ImageFont.truetype(F, 18)
    STYLES = [('now', 'BEFORE: peach on orange'), ('final', 'B FINAL (Tomas 12 Dec): bunny, ears -15 % and forward, eyes + nose on each, one size everywhere')]
    COLS = [('the design (on the rug)', None), ('shot 1: on his feet', (30, None)), ('shot 3: left on the rug', (148, None)),
            ('FEET: it steps in', (184, None)), ('shot 14: on the robot', (505, None)), ('shot 1 at 270 px (a phone)', (30, 'feed'))]
    TW, TH = 300, 533; LW = 330
    out = Image.new('RGB', (LW + len(COLS) * (TW + 10), 70 + len(STYLES) * (TH + 40)), (22, 22, 22)); d = ImageDraw.Draw(out)
    d.text((10, 14), 'COMFORT ZONE V9 - prop sheet: HIS SLIPPERS. Same frames of the film, only the slippers change.', fill=(255, 255, 0), font=fb)
    for j, (t, _) in enumerate(COLS): d.text((LW + j * (TW + 10), 48), t, fill=(200, 200, 200), font=fs_)
    for i, (st, name) in enumerate(STYLES):
        install(st); y = 70 + i * (TH + 40)
        d.text((10, y + 10), name, fill=(255, 255, 255), font=fs_)
        for j, (t, spec) in enumerate(COLS):
            x = LW + j * (TW + 10)
            if spec is None: im = alone(st).resize((TW, int(TW * 300 / 420)))
            elif spec[1] == 'feed': im = frame(spec[0]).resize((270, 480)).resize((TW, TH), Image.NEAREST)
            else: im = frame(spec[0]).resize((TW, TH), Image.LANCZOS)
            out.paste(im, (x, y + 30))
    SC.slipper = SLIP0; ST.shoe = SHOE0; CV.shoe = SHOE0
    out.save(os.path.join(HERE, 'cz9_props_slippers.png')); print('ok')
