"""Comfort Zone animatic v7 - safe-zone gate (safe_v2-v6 untouched); also the REC on the phone insert: bubbles, the bar and the chalked motto (LEAVE YOUR / COMFORT ZONE!) inside
x 60-960, y 210-1600 on every frame they show; world signs cropped by the camera are reported, not failed (cropped props are allowed).
Also the loop seam (frame 0 vs the last frame). Exits 1 on a miss."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import animatic_v7 as AN, animatic_v3 as V3, world_v4 as W4, world_v3 as W3, world_v5 as W5, tv_v2 as TV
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
for m in (W3, W4, W5, V3, TV, AN): wrap(m)
ob, op = V3.F.topbar, V3.KP.capsule_pop
V3.F.topbar = lambda c, l, *a, **k: (REC.append(('bar:' + l, 64, 218.5, 956, 222 + 142 * AN.F.BARK)), ob(c, l, *a, **k))[1]
V3.KP.capsule_pop = lambda c, l, k=1.0: (REC.append(('bar:' + l, 64, 218.5, 956, 222 + 142 * AN.F.BARK)), op(c, l, k))[1]
STRICT = ('bubble:', 'bar:', 'text:LEAVE YOUR', 'text:!', 'text:REC', 'text:REW')
bad, crop = {}, set()
for f in range(AN.NF):
    REC.clear(); AN.TL.BOXES.clear(); AN.draw(f)
    boxes = REC[:] + [('bubble:' + l, *b) for l, *b in AN.TL.BOXES]
    for l, a, b, c_, d in boxes:
        if c_ < 0 or a > 1080 or d < 0 or b > 1920: continue
        if a < 60 or c_ > 960 or b < 210 or d > 1600:
            of = f - AN.STORY0 if AN.STORY0 <= f < AN.FL0 else None
            if of is None:                                                # the TV room and the rewind: its caption is strict at frame 0's scale, a cropped prop in the zoom
                strict = l.startswith(('bubble:', 'bar:', 'text:REC', 'text:REW')) or (l in ('text:LEAVE YOUR', 'text:COMFORT ZONE!') and f < AN.NA)
                if strict: bad.setdefault(l, []).append((f, round(a), round(b), round(c_), round(d)))
                else: crop.add(l)
                continue
            mot = 1 - V3.ss(V3.seg(AN.V5.old(of), 24, 29))                   # the motto's opacity (v3's fade); under 2 % it is not visible
            if l in ('text:LEAVE YOUR', 'text:!') and mot < .02: continue
            strict = l.startswith(STRICT) or (l == 'text:COMFORT ZONE' and mot >= .02)
            if strict: bad.setdefault(l, []).append((f, round(a), round(b), round(c_), round(d)))
            else: crop.add(l)
def im(S): return Image.frombuffer('RGBA', (1080, 1920), bytes(S.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB')
seam = max(ImageChops.difference(im(AN.draw(0)), im(AN.draw(AN.NF - 1))).getextrema(), key=lambda e: e[1])[1]
print('seam', seam, '/255'); print('cropped world props (allowed):', sorted(crop))
for l, v in bad.items(): print('FAIL', l, len(v), v[:3])
sys.exit(1 if bad or seam else 0)
