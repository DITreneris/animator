"""Comfort Zone V9 - the timing sheet (step 1 of the animation process, Tomas 12 Dec): the ONE source of every shot's frames, the voice
lines, the sound events and the named holds. 120 BPM at 30 fps: a beat is 15 frames, a bar 60; 9 bars = 540 frames = 18.0 s, so the
picture and the music loop together. Cuts are on action (the camera never moves inside a shot).
  python3 timing_v9.py -> cz9_timing.png; exits 1 if the shots do not tile 0..540 or a line does not fit its shot"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
FPS, BEAT, BAR, BARS = 30, 15, 60, 9
TOTAL = BAR * BARS

# shot, camera, start, end, G3 keys it plays, what happens (the action that carries the cut)
SHOTS = [
 ( 0, 'CARD',   0,  24, ['card'],        'the payoff card (his caption) rests, then flies off: the story starts'),
 ( 1, 'WIDE',  24,  96, ['1'],           'hero pose for her phone; the motto'),
 ( 2, 'TWO',   96, 122, ['2'],           'step 1: the right foot out of its slipper, over the line'),
 ( 3, 'WIDE', 122, 150, ['3'],           'step 2: the left foot out; hero pose outside, in socks'),
 ( 4, 'WIDE', 150, 172, ['4'],           'the robot sees the empty slippers (heart eyes), walks to them; the cloud drifts in'),
 ( 4, 'FEET', 172, 192, ['5'],           '(Tomas 12 Dec, 1A: three cold reads missed the slippers) at the floor: its feet drop into HIS slippers and wiggle'),
 ( 5, 'SOFA', 192, 222, ['6', '7'],      'it walks back and sits; the cat makes room'),
 ( 6, 'SOFA', 222, 248, ['8', '9'],      'plaid over its knees, the cat curls up under its hand; wind'),
 ( 7, 'WIDE', 248, 270, ['10'],          'rain; on tiptoe he reaches for the medal, a palm short'),
 ( 8, 'WIDE', 270, 295, ['11'],          'LIGHTNING hits the sign (bar 5, beat 3); the hook flings the medal'),
 ( 9, 'ZONE', 295, 325, ['12', '13'],    'the medal flies in over the line, lands on its edge, bounces once (big in this camera)'),
 (10, 'ZONE', 325, 355, ['14', '15'],    'it rolls and stops under the slippers; the robot\'s eyes follow it'),
 (11, 'TWO',  355, 385, ['16', '17'],    'the robot hops down and bends to it; Hoody realises'),
 (12, 'TWO',  385, 420, ['18'],          'it lifts it: a shiny thing! (held)'),
 (13, 'WIDE', 420, 475, ['19'],          'ITS MEDAL: a selfie with the robot, the flash; "...magic." in the rain'),
 (14, 'WIDE', 475, 510, ['20'],          'her phone swings back to him: a forced hero pose, the flash'),
 (15, 'CARD', 510, 540, ['card'],        'the same card falls onto the dark: the seam'),
]
# voice: line, file, the take's start and end inside it (s), the shot, the frame it starts on
LINES = [
 dict(name='motto', text='Leave your comfort zone!', file='sound_v9/tomas_rec70_motto.m4a', take=(0.70, 3.75), dur=2.34, shot=1, start=25),
 dict(name='magic', text='magic', file='sound_v9/tomas_rec73_magic.m4a', take=(14.39, 15.52), dur=0.88, shot=13, start=440),
]
# sound events on contact frames; music: warm zone music under everything, darker on the rain shots, full on the card
SFX = [(16, 'card whoosh'), (100, 'slipper off'), (130, 'slipper off'), (176, 'slippers on'), (206, 'cushion'), (240, 'purr'), (248, 'rain starts'),
       (270, 'CRACK + thunder'), (273, 'spark'), (313, 'medal clink'), (350, 'medal stops'), (362, 'hop'), (398, 'chime'), (436, 'flash'),
       (492, 'flash'), (512, 'card whoosh'), (525, 'card lands')]
HOLDS = [(0, 16, 'the card (caption)'), (50, 96, 'hero pose (motto)'), (140, 150, 'pose outside'), (400, 420, 'a shiny thing!'), (445, 475, 'ITS MEDAL'), (495, 510, 'forced pose'), (525, 540, 'the card')]
BAR_SWITCH = [(20, 'HIS MEDAL', 'when the card leaves'), (436, 'ITS MEDAL', 'on the selfie flash (2A: after it hops back onto the seat); it stays through the card and the seam')]

def check():
    bad = []
    t = 0
    for n, cam, a, b, *_ in SHOTS:
        if a != t: bad.append('shot %d starts at %d, expected %d' % (n, a, t))
        t = b
    if t != TOTAL: bad.append('the shots end at %d, not %d' % (t, TOTAL))
    for L in LINES:
        s = [x for x in SHOTS if x[0] == L['shot']][0]; end = L['start'] + round(L['dur'] * FPS)
        if not (s[2] <= L['start'] and end <= s[3]): bad.append('line %s (%d-%d) leaves shot %d (%d-%d)' % (L['name'], L['start'], end, s[0], s[2], s[3]))
    return bad

if __name__ == '__main__':
    from PIL import Image, ImageDraw, ImageFont
    import cam_v9 as CAM, loop_v9 as LP
    F = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'; fb = ImageFont.truetype(F, 20); fs = ImageFont.truetype(F, 16); ft = ImageFont.truetype(F, 30)
    W, L0 = 2700, 40; k = (W - 2 * L0) / TOTAL; X = lambda f: L0 + f * k
    tw, th = 166, 296; top = 70
    out = Image.new('RGB', (W, top + th + 60 + sum(h_ + 28 for _, h_ in [('bars', 30), ('shots', 70), ('holds', 34), ('voice', 34), ('sound', 120), ('title bar', 34), ('music', 34)]) + 20), (22, 22, 22)); d = ImageDraw.Draw(out)
    d.text((L0, 18), 'COMFORT ZONE V9 - timing sheet: 120 BPM, 30 fps, 9 bars = 540 frames = 18.0 s (the picture and the music loop together)', fill=(255, 255, 0), font=ft)
    for i, (n, cam, a, b, keys, what) in enumerate(SHOTS):                      # thumbnails, one per shot, under its own time
        if keys == ['card']: im = LP.pil(LP.seam())
        else:
            st = CAM.K[keys[-1]]; bar = 'ITS MEDAL' if st.get('medal') == 'chest' else 'HIS MEDAL'; im = CAM.shot(st, CAM.CAMS[cam], bar)
        x = int(L0 + i * (W - 2 * L0) / len(SHOTS)); out.paste(im.resize((tw - 8, th)), (x, top)); d.text((x + 2, top + th + 4), '%d %s %d-%d' % (n, cam, a, b), fill=(255, 255, 255), font=fs)
    y = top + th + 60
    rows = [('bars', 30), ('shots', 70), ('holds', 34), ('voice', 34), ('sound', 120), ('title bar', 34), ('music', 34)]
    ys = {}; yy = y
    for r, hgt in rows: ys[r] = (yy, hgt); d.text((L0, yy - 22), r, fill=(150, 150, 150), font=fs); yy += hgt + 28
    y0, hh = ys['bars']
    for bnum in range(BARS + 1):
        d.line((X(bnum * BAR), y0, X(bnum * BAR), yy - 20), fill=(90, 90, 90), width=2)
        if bnum < BARS: d.text((X(bnum * BAR) + 4, y0 + 4), 'bar %d  (%.0f s)' % (bnum + 1, bnum * 2), fill=(200, 200, 200), font=fs)
        for b_ in range(1, 4):
            if bnum < BARS: d.line((X(bnum * BAR + b_ * BEAT), y0 + 22, X(bnum * BAR + b_ * BEAT), y0 + 30), fill=(90, 90, 90), width=1)
    y0, hh = ys['shots']; cols = dict(WIDE=(70, 110, 180), TWO=(160, 90, 60), SOFA=(90, 140, 80), ZONE=(150, 120, 40), CARD=(200, 200, 200))
    for n, cam, a, b, keys, what in SHOTS:
        d.rectangle((X(a) + 1, y0, X(b) - 1, y0 + hh), fill=cols[cam]); d.text((X(a) + 4, y0 + 4), str(n), fill=(255, 255, 255), font=fb)
        d.text((X(a) + 4, y0 + 34), '%.1fs' % ((b - a) / FPS), fill=(230, 230, 230), font=fs)
    y0, hh = ys['holds']
    for a, b, t in HOLDS: d.rectangle((X(a), y0, X(b), y0 + hh), fill=(110, 60, 140)); d.text((X(a) + 3, y0 + 8), t, fill=(255, 255, 255), font=fs)
    y0, hh = ys['voice']
    for Lx in LINES:
        a = Lx['start']; b = a + round(Lx['dur'] * FPS); d.rectangle((X(a), y0, X(b), y0 + hh), fill=(200, 160, 30)); d.text((X(a) + 3, y0 + 8), '"%s" %.2fs' % (Lx['text'], Lx['dur']), fill=(0, 0, 0), font=fs)
    y0, hh = ys['sound']
    for i, (f, t) in enumerate(SFX):
        yl = y0 + (i % 4) * 30; d.line((X(f), y0, X(f), y0 + hh), fill=(255, 120, 120), width=2); d.text((X(f) + 4, yl), t, fill=(255, 170, 170), font=fs)
    d.rectangle((X(248), y0 + hh - 8, X(510), y0 + hh), fill=(120, 160, 230)); d.text((X(250), y0 + hh - 28), 'rain bed (rec 67): loud on him, soft inside the zone; stops on the card', fill=(150, 190, 255), font=fs)
    y0, hh = ys['title bar']
    d.rectangle((X(0), y0, X(20), y0 + hh), fill=(255, 140, 40)); d.rectangle((X(20), y0, X(420), y0 + hh), fill=(230, 190, 40)); d.text((X(20) + 4, y0 + 8), 'HIS MEDAL (from the card leaving)', fill=(0, 0, 0), font=fs)
    d.rectangle((X(420), y0, X(540), y0 + hh), fill=(255, 140, 40)); d.text((X(420) + 4, y0 + 8), 'ITS MEDAL (on the selfie flash, through the seam)', fill=(0, 0, 0), font=fs)
    y0, hh = ys['music']
    for a, b, t, col in ((0, 248, 'warm zone music', (180, 110, 60)), (248, 420, 'the same, darker, under the rain', (100, 80, 70)), (420, 510, 'warm again (the robot has it all)', (180, 110, 60)), (510, 540, 'full on the card', (230, 140, 70))):
        d.rectangle((X(a), y0, X(b), y0 + hh), fill=col); d.text((X(a) + 4, y0 + 8), t, fill=(255, 255, 255), font=fs)
    out.save(os.path.join(HERE, 'cz9_timing.png'))
    bad = check(); print('\n'.join(bad) if bad else 'timing ok: %d shots tile 0-540, both lines fit their shots' % len(SHOTS)); sys.exit(1 if bad else 0)
