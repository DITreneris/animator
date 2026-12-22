"""MMR v6 (21 Dec, Tomas "proceed"): the two part masters as 540 px review frames + an mp4 each (out of git: /tmp/mmr6),
every shot through its v6 module (Gemini hands wired), and the G5 loop check per part.
  python3 master.py p1|p2 [step]     frames -> /tmp/mmr6/<part>/, mp4 -> /tmp/mmr6/mmr6_<part>_540.mp4, seam numbers
Part 1 (420 frames): 1 (60) 2a (30) 2b (45) 2c (39) 3 (60) 4 (30) 5 (42) 6 (60) 7 (54)
Part 2 (450 frames): R (24) 6 (20) 8 (57) 9 (33) 10 (45) 11 (36) 13 (95) 14 (140)   (round 2)"""
import os, sys, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__)); V5 = os.path.join(HERE, '..', 'v5')
for p in (V5, os.path.join(V5, 'stage9'), os.path.join(V5, 'stage6'), os.path.join(HERE, 'gemini_hands'), os.path.join(HERE, 'part1'), os.path.join(HERE, 'part2')):
    sys.path.insert(0, p)
import g2, g4
OUT = '/tmp/mmr6'


def load(name, rel):
    sp = importlib.util.spec_from_file_location(name, os.path.join(HERE, rel)); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m


def alive(f):
    import animatic as A_; A_.alive(f)


AI_LINES = {'p1': [('ai_trust', 40)], 'p2': [('ai_reinvest', 61), ('ai_yousaid', 376)]}   # MY AI's lines where sound.py places them


def talk_track(part):
    """v5 stage 10's talk track (animatic._talk_track) on this part's frames: the antenna glows, the visor squashes."""
    import numpy as np, soundfile as sf
    out = {}
    for fn, f0 in AI_LINES[part]:
        y, sr = sf.read(os.path.join(V5, 'vo', 'final', fn + '.wav'))
        if y.ndim > 1: y = y.mean(1)
        n = int(len(y) * 30 / sr) + 1; hop = sr / 30
        r = np.array([np.sqrt(np.mean(y[int(i * hop):int((i + 1) * hop)] ** 2)) if int(i * hop) < len(y) else 0 for i in range(n)])
        r = r / (r.max() or 1); r = np.convolve(r, [.25, .5, .25], 'same')
        for i, v in enumerate(r): out[f0 + i] = max(out.get(f0 + i, 0), float(min(1, v * 1.2)))
    return out


HOLD_PUSH = {420: [(81, 89), (164, 173), (294, 305), (353, 365)], 450: [(167, 178)]}   # iteration 2: the held beats after a stop (2a lose, 2c win, 5 cup down, 6 he watches; P2 10 jackpot) get a slow +3 % push to their cut
BREATH = [None]                                                                          # (film frame, part length): the camera breathes on every frame
_render0 = g4.render


def _render_breath(shot):
    """21 Dec polish (grill Q2 B): the camera's zoom +-0.4 %, 7 cycles a part (whole, so the loop closes), held at 1 on
    the first and last 4 frames (the seams stay exact)."""
    if BREATH[0]:
        import math
        g, n = BREATH[0]; w = min(1.0, g / 4, (n - 1 - g) / 4)
        k = 1 + .004 * max(0.0, w) * math.sin(2 * math.pi * 7 * g / n)
        for a, b in HOLD_PUSH.get(n, []):
            if a <= g <= b: t = (g - a) / (b - a); k *= 1 + .03 * t * t * (3 - 2 * t)
        z = shot[3]; shot = shot[:3] + ((z[0] * k, z[1], z[2]),) + shot[4:]
    return _render0(shot)


g4.render = _render_breath
BAR_A = [1.0]                                                                            # round 2: the outer title bar's alpha (P1 shot 7 hands over to the photo's own bar)
_bar0 = g4._bar


def _bar_a(c, label):
    a = BAR_A[0]
    if a >= 1: return _bar0(c, label)
    if a <= 0: return
    c.push_group(); _bar0(c, label); c.pop_group_to_source(); c.paint_with_alpha(a)


g4._bar = _bar_a


def part1():
    import h1, h2, h3, highfive_t6 as T6
    S1 = load('p1_shot2b', 'part1/shot2b.py'); AC = load('p1_shot2ac', 'part1/shot2ac.py'); P6 = load('p1_shot6', 'part1/shot6.py'); P7 = load('p1_shot7', 'part1/shot7.py')
    import s6_strip as S6
    P7.frame0()                                                                            # frame 0 (the photo) drawn once, before any breath or talk
    g2.PREV_POSE[0] = None; g4.master(lambda: g2.panel_A('slot')); cam0 = g4.seam_cam(g2.CLAW0[0])
    yield '1', 60, lambda f: h1.shot1_frame(f, cam0)[0]
    yield '2a', 30, lambda f: g4.render((2, 'F', g4.vector(AC.shot2a(f)[0]), AC.shot2a(f)[1], 'OUR MONEY', {}, [], False))[0]
    c0 = S1.cam()
    def f2b(f):
        if f == 0: g2.PREV_POSE[0] = None; S6.BETA_OUT[0] = None
        return S1.frame(f, c0)[0]
    yield '2b', 45, f2b
    yield '2c', 39, lambda f: g4.render((2, 'F', g4.vector(AC.shot2c(f)[0]), AC.shot2c(f)[1], 'OUR MONEY', {}, [], False))[0]
    yield '3', 60, lambda f: h2.render((3, 'F', T6.shot3(f)[0], T6.shot3(f)[1], T6.label3(f), {}, [], False))[0]
    yield '4', 30, lambda f: h3.render4(f)[0]
    yield '5', 42, lambda f: h3.render5(f)[0]
    yield '6', 60, lambda f: P6.render(f)[0]
    def f7(f):
        M, z = P7.frame(f); BAR_A[0] = P7.bar_alpha(f)
        try: return g4.render((7, 'F', M, z, P7.label(f), {}, [], False))[0]
        finally: BAR_A[0] = 1.0
    yield '7', 54, f7


def part2():
    R = load('p2_R', 'part2/shotR.py'); P6 = load('p2_shot6', 'part2/shot6.py'); P8 = load('p2_shot8', 'part2/shot8.py'); P9 = load('p2_shot9', 'part2/shot9.py')
    TT = load('p2_shot10_11', 'part2/shot10_11.py'); P13 = load('p2_shot13', 'part2/shot13.py'); P14 = load('p2_shot14', 'part2/shot14.py')
    import shotR as R2; R2.p7().frame0(); R.p7().frame0()                                    # frame 0 (shot 14's dissolve, R's photo) drawn once, before any breath or talk
    def fR(f):
        M, z = R.frame(f); return g4.render((0, 'R', M, z, 'ITS MONEY', {}, [], False))[0]
    yield 'R', 24, fR
    yield '6', 20, lambda f: P6.render(f)[0]
    yield '8', 57, lambda f: P8.render(f)[0]
    yield '9', 33, lambda f: P9.render(f)[0]
    yield '10', 45, lambda f: TT.render10(f)[0]
    yield '11', 36, lambda f: TT.render11(f)[0]
    yield '13', 95, lambda f: P13.render(f)[0]
    yield '14', 140, lambda f: P14.render(f)[0]


FULL = os.environ.get('MMR_FULL') == '1'                                                 # MMR_FULL=1: also write the 1080 final


def main(part, step=1):
    from PIL import Image
    import numpy as np, subprocess, json
    d = os.path.join(OUT, part); os.makedirs(d, exist_ok=True); os.makedirs(d + '_1080', exist_ok=True)
    from cast import AI as _AI
    import animatic as A_
    A_.BLINK_OFF = 48 if part == 'p1' else 760                                             # round 2 (audit: a blink on P1's frame 1, right after the seam): P1's blinks moved off both seam ends
    g4.SILL_BOARD[0] = (-80, 200) if part == 'p1' else (-120, 240)
    import props as P_; P_.SIGN_DY[0] = 78.0                                                 # round 2 (Q2 A): the sign up one step (its foot at y 1557), out of the caption zone                          # round 2 (audit 8.2 s): the sill board no longer sticks out left of the pig in the push
    gen = part1() if part == 'p1' else part2(); g = 0; cuts = []; TALK = talk_track(part); N = 420 if part == 'p1' else 450
    for name, n, fn in gen:
        cuts.append((name, g))
        for f in range(n):
            if f % step == 0 or f == n - 1:
                alive(g); _AI.TALK[0] = TALK.get(g, 0.0); BREATH[0] = (g, N)
                try: S = fn(f)
                finally: _AI.TALK[0] = 0.0; BREATH[0] = None
                S.write_to_png('/tmp/mmr6_f_%s.png' % part)
                im = Image.open('/tmp/mmr6_f_%s.png' % part).convert('RGB')
                if FULL: im.save(os.path.join(d + '_1080', '%04d.png' % g))                        # the final: full 1080 frames too
                im.resize((540, 960), Image.LANCZOS).save(os.path.join(d, '%04d.png' % g))
            g += 1
        print(name, n, 'frames, ends at', g - 1, flush=True)
    alive(None); json.dump(cuts, open(os.path.join(d, 'cuts.json'), 'w'))
    print('total', g)
    if step == 1:
        a = np.asarray(Image.open(os.path.join(d, '%04d.png' % (g - 1))), np.int16); b = np.asarray(Image.open(os.path.join(d, '0000.png')), np.int16)
        print('G5 seam: last frame vs frame 0, mean |diff| %.3f /255' % np.abs(a - b).mean())
        mp4 = os.path.join(OUT, 'mmr6_%s_540.mp4' % part)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '30', '-i', os.path.join(d, '%04d.png'), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', mp4], check=True); print(mp4)
        if FULL:                                                                               # the final: 1080x1920, BT.709 tagged
            a = np.asarray(Image.open(os.path.join(d + '_1080', '%04d.png' % (g - 1))), np.int16); b = np.asarray(Image.open(os.path.join(d + '_1080', '0000.png')), np.int16)
            print('G5 seam 1080: %.3f /255' % np.abs(a - b).mean())
            mp4 = os.path.join(OUT, 'mmr6_%s_1080.mp4' % part)
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '30', '-i', os.path.join(d + '_1080', '%04d.png'), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17',
                            '-pix_fmt', 'yuv420p', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-color_range', 'tv', mp4], check=True); print(mp4)


if __name__ == '__main__':
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 1)
