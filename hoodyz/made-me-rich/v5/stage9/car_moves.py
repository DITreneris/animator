"""Stage 9: the car's arrival with a bounce (shot 6, 60 frames) and its pull-away (shot 9, 45 frames). Key poses first.
Body on springs: CAR_DY moves the body and everyone in it, the tyres stay on the road; the wheels turn with the distance."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import g3, car3 as C3
ease_out = lambda t: 1 - (1 - t) ** 3
ease_in = lambda t: t ** 2.2
RPX = C3.R * (740 / C3.E * ((1770 - g3.SC.VP[1]) / (g3.SC.NEAR_Y - g3.SC.VP[1])))      # the wheel's radius in px


HOLD6 = 9                                                                             # Tomas 15 Dec: Hoody alone on the church steps first (0.4 s), then the car comes in


def arrive(f):
    """Shot 6: Hoody alone by the church (0-11), the car from fully off the left edge, braking to a stop at 36,
    the body dips (12 px), rebounds (-4 at 44), settles by 52."""
    g = f - HOLD6
    dx = -1750 * (1 - ease_out(min(1, max(0, g) / 24)))
    if g < 20: dy = 0.0
    elif g < 24: dy = 8 * (g - 20) / 4                                                  # the nose dips as it brakes
    else: u = (g - 24) / 16; dy = 8 * math.exp(-2.2 * u) * math.cos(math.pi * 2 * u) if u <= 1 else 0.0
    return dx, dy


def leave(f, end_dx=240):
    """Shot 9: still for 3 frames, the body squats back as it pulls away (6 px), then accelerates right to end_dx."""
    t = max(0, (f - 3) / 41); dx = end_dx * ease_in(min(1, t))
    dy = 6 * math.sin(math.pi * min(1, max(0, (f - 3) / 10)))
    return dx, dy


def draw(shot, f):
    if shot == '6':
        dx, dy = arrive(f); st = 'drive'
        if f < 38: kw = dict(hoody='seated', hoody_expr='hopeful' if f < 33 else 'disbelief')       # alone and calm; the car stops (33): he sees who it is
        else:                                                                                     # 38-50 he gets up, 50-59 the first step toward the car's tail
            g3.HOODY6[0] = dict(t=min(1, (f - 38) / 12), step=max(0, min(1, (f - 50) / 9))); kw = dict(hoody='rise', hoody_expr='hopeful')
    else: dx, dy = leave(f); st, kw = 'leave', {}
    g3.CAR_DY[0] = dy; g3.WHEEL_T[0] = (dx - (0 if shot == '6' else 0)) / RPX
    try: return g3.T3_frame(st, car_dx=dx, **kw)
    finally: g3.CAR_DY[0] = 0.0; g3.WHEEL_T[0] = 0.0


if __name__ == '__main__':
    from PIL import Image, ImageDraw, ImageFont
    F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 26)
    keys = [('6', 0), ('6', 20), ('6', 33), ('6', 38), ('6', 44), ('6', 50), ('6', 59), ('9', 0), ('9', 8), ('9', 24), ('9', 44)]
    tiles = []
    for shot, f in keys:
        S = draw(shot, f); p = '/tmp/cm.png'; S.write_to_png(p); im = Image.open(p).convert('RGB').resize((324, 576))
        t = Image.new('RGB', (324, 616), (235, 235, 235)); t.paste(im, (0, 40)); ImageDraw.Draw(t).text((6, 6), 'k%s F%d' % (shot, f), fill=(0, 0, 0), font=F); tiles.append(t)
        print(shot, f, [round(v, 1) for v in (arrive(f) if shot == '6' else leave(f))])
    sh = Image.new('RGB', (len(tiles) * 330, 616), (235, 235, 235))
    for i, t in enumerate(tiles): sh.paste(t, (i * 330, 0))
    sh.save('stage9/car_moves_keys.png')
