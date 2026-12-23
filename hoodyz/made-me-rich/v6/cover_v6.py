"""MMR v6 covers (Tomas 21 Dec: "/cover"), one per part, three versions each (no cover existed yet; rules-covers §3.4).
Drawn with the film's own shot renderers (master.py's generators) through a cover camera: no bubbles, the series bar
with the episode's label (rules-covers 1.8: Hoodyz covers keep the ME + MY AI bar), the film's title type (Lilita One,
ink outline) on the biggest plain mass of the shot. Nothing is cropped from a film frame.
  python3 cover_v6.py            -> covers/p<1|2>_<A|B|C>.png, covers/checks_p1.png, covers/checks_p2.png
"""
import os, sys, math
sys.argv = sys.argv[:1]
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import master as MS, g4, props
from PIL import Image, ImageDraw, ImageFont
import cairo

OUT = os.path.join(HERE, 'covers'); os.makedirs(OUT, exist_ok=True)
YEL, WHITE, INK = (1, .83, .23), (1, 1, 1), (.07, .09, .16)
COVER = {}                                                                                   # cam, label: set per cover
_render = g4.render


def _cover_render(shot):
    s = list(shot)
    if COVER:
        if not COVER.get('own_cam'): s[3] = COVER['cam']                                   # a shot whose Gemini hand is laid through its own camera passes the cover camera itself (own_cam)
        s[4] = COVER['label']; s[6] = []                         # the cover camera, the label, no bubbles
    return _render(tuple(s))


def title(c, lines):
    """The film's title type: Lilita One, a thick ink outline, a slight tilt (as the series' covers)."""
    for text, x, y, size, col, rot in lines:
        c.save(); c.translate(x, y); c.rotate(rot); c.select_font_face('Lilita One'); c.set_font_size(size)
        e = c.text_extents(text); c.move_to(-e.width / 2 - e.x_bearing, 0); c.text_path(text)
        c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*INK); c.set_line_width(size * .16); c.stroke_preserve()
        c.set_source_rgb(*col); c.fill(); c.restore()


def shot_fn(part, name):
    gen = MS.part1() if part == 'p1' else MS.part2(); g = 0
    for nm, n, fn in gen:
        if nm == name: return fn, g
        g += n


def cover(part, name, f, cam, label, lines):
    fn, g0 = shot_fn(part, name)
    import animatic as A_
    A_.BLINK_OFF = 48 if part == 'p1' else 760; g4.SILL_BOARD[0] = (-80, 200) if part == 'p1' else (-120, 240); props.SIGN_DY[0] = 78.0
    MS.alive(g0 + f); COVER.update(cam=cam, label=label, own_cam=(part, name) == ('p1', '1')); g4.render = _cover_render
    if (part, name) == ('p1', '1'):
        import h1; fn = lambda f_: h1.shot1_frame(f_, cam)[0]                               # the hug hand is laid through this camera, so it is the cover's
    sign0 = props.sign
    if (part, name) == ('p2', '14'): props.sign = lambda *a, **k: None                    # the cardboard sign would sit behind the title: off, for the cover only
    try: S = fn(f)
    finally: g4.render = _render; COVER.clear(); props.sign = sign0
    out = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1920); c = cairo.Context(out); c.set_source_surface(S, 0, 0); c.paint()
    title(c, lines)
    return Image.frombuffer('RGBA', (1080, 1920), bytes(out.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB')


VERS = {
    # P1: he asked to be made rich; MY AI drives off rich with his money (and Eva), he is left on the church steps
    'p1': dict(
        A=('6', 52, (1.36, 545, 1075), 'ITS MONEY', [('MADE ME', 540, 1500, 150, WHITE, -.04), ('RICH', 560, 1650, 190, YEL, -.04)]),
        B=('1', 20, (1.55, 560, 1120), 'OUR MONEY', [('TRUST', 540, 1520, 160, WHITE, -.04), ('ME.', 560, 1670, 190, YEL, -.04)]),
        C=('3', 40, (1.45, 560, 1080), 'ITS MONEY', [('HIGH', 540, 1500, 160, WHITE, -.04), ('FIVE?', 560, 1660, 190, YEL, -.04)])),
    # P2: begging on the steps, MY AI takes even the $100 out of his cup: "You said make ME rich."
    'p2': dict(
        A=('14', 116, (1.5, 400, 1225), 'ITS MONEY', [('MAKE ME', 540, 1500, 150, WHITE, -.04), ('RICH.', 560, 1650, 190, YEL, -.04)]),
        B=('8', 26, (1.4, 600, 1100), 'ITS MONEY', [('REINVESTING.', 540, 1600, 120, YEL, -.04)]),
        C=('13', 60, (1.5, 430, 1240), 'OUR MONEY', [('LUCKY', 540, 1500, 160, WHITE, -.04), ('DAY!', 560, 1650, 190, YEL, -.04)])),
}


def checks(part, ims):
    font = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 24)
    sheet = Image.new('RGB', (3 * 860, 1010), (22, 22, 22)); d = ImageDraw.Draw(sheet)
    for i, (t, im) in enumerate(ims):
        x = i * 860; d.text((x + 10, 8), t, fill=(255, 255, 0), font=font)
        sheet.paste(im.resize((506, 900)), (x + 10, 50))
        sheet.paste(im.crop((0, 240, 1080, 1680)).resize((240, 320)), (x + 530, 50)); d.text((x + 530, 372), 'grid 1080x1440', fill=(200, 200, 200), font=font)
        sheet.paste(im.resize((120, 213)), (x + 530, 410)); d.text((x + 660, 410), '120 px', fill=(200, 200, 200), font=font)
    sheet.save(os.path.join(OUT, 'checks_%s.png' % part))


if __name__ == '__main__':
    for part, vs in VERS.items():
        ims = []
        for k, (name, f, cam, label, lines) in vs.items():
            im = cover(part, name, f, cam, label, lines); im.save(os.path.join(OUT, '%s_%s.png' % (part, k))); ims.append(('%s %s: %s' % (part.upper(), k, ' '.join(l[0] for l in lines)), im))
        checks(part, ims); print(part, 'ok')


# Tomas 21 Dec: Part 1 = A "MADE ME RICH" (the car), Part 2 = the piggy-bank shot (P1 B) "TRUST ME."
FINAL = {'p1': ('p1', 'A'), 'p2': ('p1', 'B')}


def finals():
    font = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 24)
    ims = []
    for part, (src, k) in FINAL.items():
        name, f, cam, label, lines = VERS[src][k]
        im = cover(src, name, f, cam, label, lines); im.save(os.path.join(OUT, 'cover_%s.png' % part)); ims.append((part, im))
    sheet = Image.new('RGB', (2 * 860, 1010), (22, 22, 22)); d = ImageDraw.Draw(sheet)
    for i, (part, im) in enumerate(ims):
        x = i * 860; d.text((x + 10, 8), 'Part %s cover' % part[1], fill=(255, 255, 0), font=font)
        sheet.paste(im.resize((506, 900)), (x + 10, 50))
        sheet.paste(im.crop((0, 240, 1080, 1680)).resize((240, 320)), (x + 530, 50)); d.text((x + 530, 372), 'grid 1080x1440', fill=(200, 200, 200), font=font)
        sheet.paste(im.resize((120, 213)), (x + 530, 410)); d.text((x + 660, 410), '120 px', fill=(200, 200, 200), font=font)
    sheet.save(os.path.join(OUT, 'checks_final.png'))


if __name__ == '__main__' and os.environ.get('FINAL') == '1': finals()
