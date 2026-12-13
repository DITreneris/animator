"""Comfort Zone animatic v8 - safe-zone gate and loop seam. Strict (inside x 60-960, y 210-1600 on every frame): bubbles, the bar,
REC, the title LEAVE YOUR / COMFORT ZONE! in the opener. World props cropped by the camera are reported, not failed. Exits 1 on a miss."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import animatic_v8 as AN
import world_v3 as W3, world_v4 as W4, world_v5 as W5, world_v6 as W6, tv_v3 as T3, tv_v5 as T5, animatic_v5 as A5
V3 = AN.V3
from PIL import Image, ImageChops
REC = []
def wrap(mod):
    orig = mod.txt
    def txt(c, s, x, y, size, *a, **k):
        if s and c.get_target().get_width() == 1080 and c.get_target().get_height() == 1920:
            c.save(); c.select_font_face('Lilita One'); c.set_font_size(size); w = c.text_extents(s).width; c.restore()
            pts = [c.user_to_device(px, py) for px, py in ((x - w / 2, y - size * .4), (x + w / 2, y - size * .4), (x - w / 2, y + size * .4), (x + w / 2, y + size * .4))]
            REC.append(('text:' + s, min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)))
        return orig(c, s, x, y, size, *a, **k)
    mod.txt = txt
for m in (W3, W4, W5, W6, V3, T3, T5, A5): wrap(m)
ob, op = V3.F.topbar, V3.KP.capsule_pop
V3.F.topbar = lambda c, l, *a, **k: (REC.append(('bar:' + l, 64, 218.5, 956, 222 + 142 * V3.F.BARK)), ob(c, l, *a, **k))[1]
V3.KP.capsule_pop = lambda c, l, k=1.0: (REC.append(('bar:' + l, 64, 218.5, 956, 222 + 142 * V3.F.BARK)), op(c, l, k))[1]
bad, crop = {}, set()
for f in range(AN.NF):
    REC.clear(); V3.TL.BOXES.clear(); AN.draw(f)
    boxes = REC[:] + [('bubble:' + l, *b) for l, *b in V3.TL.BOXES]
    for l, a, b, c_, d in boxes:
        if c_ < 0 or a > 1080 or d < 0 or b > 1920: continue
        if a < 60 or c_ > 960 or b < 210 or d > 1600:
            strict = l.startswith(('bubble:', 'bar:', 'text:REC')) or (l in ('text:LEAVE YOUR', 'text:COMFORT ZONE!') and f < 36)
            if strict: bad.setdefault(l, []).append((f, round(a), round(b), round(c_), round(d)))
            else: crop.add(l)
def im(S): return Image.frombuffer('RGBA', (1080, 1920), bytes(S.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB')
seam = max(ImageChops.difference(im(AN.draw(0)), im(AN.draw(AN.NF - 1))).getextrema(), key=lambda e: e[1])[1]
near = max(ImageChops.difference(im(AN.draw(0)), im(AN.draw(AN.NF - 2))).getextrema(), key=lambda e: e[1])[1]
print('seam', seam, '/255; the frame before it differs by at most', near)
print('cropped world props (allowed):', sorted(crop))
for l, v in bad.items(): print('FAIL', l, len(v), v[:3])
sys.exit(1 if bad or seam else 0)
