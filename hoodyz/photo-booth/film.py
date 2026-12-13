"""Photo Booth rough cut v1 (Tomas 13 Dec: animatic A, then the rough, mute A). 498 frames, 30 fps, the last frame = frame 0.
Every shot is drawn by its own shot function with continuous parameters; at the KEYS frames the parameters are the key's
own, so those frames ARE the locked stills (gate: --keys, 0/255 before encoding).
Usage: python3 film.py            -> photo_booth_rough_v13.mp4 (+ _label.mp4 with key names and frame numbers)
       python3 film.py --keys     -> the key gate only
       python3 film.py --frames 40,60,110   -> stills/film_<n>.png for a look"""
import os, sys, math, subprocess, importlib.util
import numpy as np, cv2

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
def _load(name, file):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, file)); m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m; spec.loader.exec_module(m); return m
X = _load('exterior_film', 'exterior.py'); F = X.F
S2 = _load('shot2_film', 'shot2.py'); S3 = X.S3
import life as LF
LF_N = LF.install(X, S2, F, S3)                                              # the life layer (grill 13 Dec, 3A)
N = 498

def ss(t): t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)
def seg(n, a, b): return ss((n - a) / (b - a))                    # 0 before a, 1 after b, eased between
def back(t, o=1.15):                                              # ease out with a small overshoot (a pop that settles)
    t = max(0.0, min(1.0, t)); t -= 1; return 1 + (o + 1) * t ** 3 + o * t ** 2

KEYS = {0: 'k0_frame0', 12: 'k1_contact', 16: 'k2_out', 35: 'k3_photo',     # k3 at 35: frames 30-35 are identical (the photo holds) 52: 's2a1', 74: 's2a2', 88: 's2b',
        117: 's3a1', 135: 's3a2', 148: 's3b', 184: 'ext_s4', 215: 'ext_s5a', 236: 'ext_s5ab', 250: 'ext_h5', 270: 'ext_s5b',
        280: 'ext_s6a', 318: 'ext_s6', 330: 'ext_s7a', 338: 'ext_h7', 364: 'ext_s7b', 382: 'ext_s8a', 404: 'ext_s8b', 436: 'ext_s9',
        488: 'ext_s10a', 497: 'k0_frame0'}
SHOTS = [('1a', 0, 20), ('1b', 20, 36), ('2a', 36, 80), ('2b', 80, 96), ('3a', 96, 140), ('3b', 140, 156), ('4', 156, 200),
         ('5', 200, 274), ('6', 274, 328), ('7', 328, 368), ('8', 368, 428), ('9', 428, 480), ('10', 480, 498)]
CUTS = [36, 80, 96, 140, 156, 200, 243, 249, 251, 261, 266, 274, 328, 333, 337, 339, 345, 351, 368, 392, 402, 428, 470, 480]   # cuts, flashes and the snatch (continuity)

def flash(surf, k):
    import cairo
    if k > 0: c = cairo.Context(surf); c.rectangle(0, 0, F.W, F.H); c.set_source_rgba(1, 1, 1, k); c.fill()
    return surf
FL = lambda n, a: [.85, .6, .35, .15][n - a] if 0 <= n - a < 4 else 0.0

YANK = {4: .12, 5: .3, 6: .62, 7: 1.0}                                          # the insert's yank (frames 4-7 of 12); .3 = its key
def _frame(n):
    # 1a/1b (0-35): shot 1 is frame0.booth's own timeline (bonk f9-12, pop 12-21, flash 22-25, the photo holds)
    if n < 36: return F.booth(n)
    # 2a (36-79): he climbs back in from the left; MY AI up on its toes; its neck telescopes past him; 2b (80-95) the photo
    if n < 80:
        toes = seg(n, 40, 50)
        if n < 40:                                                              # 4A: his hand first, grabbing the bench's edge
            return S2.shot2('a1', lift=0, toes=toes, climb=back((n - 36) / 3), body=False)
        if n < 48:                                                              # then he heaves himself up and in
            e = back((n - 40) / 7, 1.3)
            return S2.shot2('a1', lift=0, toes=toes, enter=.45 * (1 - e), rise=260 * (1 - e), climb=1.0 if n < 43 else None)
        if n <= 57: return S2.shot2('a1', lift=0, toes=toes)
        lift = 360 * back((n - 58) / 12) if n < 70 else 360 + (10 * math.sin(math.pi * (n - 70) / 4) * (1 - (n - 70) / 10) if n < 74 else 0)
        return S2.shot2('a2', lift=lift, toes=1.0, expr='confident' if lift < 170 else 'shock')
    if n < 96: return S2.shot2b(FL(n, 80))
    # 3a (96-139): he pushes in face-first; MY AI's arm telescopes up over him; the claw takes the edge and pulls
    if n < 140:
        push = ss((n - 96) / 9)
        reach = seg(n, 103, 113)
        if n <= 117: t = .22 * seg(n, 113, 117)
        else: t = .22 + .68 * seg(n, 118, 131)
        stage = '1' if n <= 117 else '2'
        expr = 'forced' if t < .5 else 'shock'
        if n in (117, 135): return S2.shot3a(stage)
        return S2.shot3a(stage, t=t, push=push, reach=reach, expr=expr)
    if n < 156: return flash(S3.booth3b(), FL(n, 140))
    # 4 (156-199): the strip prints down out of the slot; Eva's hand to it; she lights up
    if n < 200:
        if n == 184: return X.shot4()
        slide = seg(n, 158, 170); reach = seg(n, 168, 180)
        bub = back((n - 157) / 4, 1.6) if n < 172 else max(0.0, 1 - (n - 172) / 3)       # 2B-A: her date bubble (heart + Hoody)
        return X.shot4(slide=slide, reach=reach, expr='charmed' if n >= 178 else 'evacalm', feet_dx=4 * math.sin((n - 184) * .5),
                       lift=seg(n, 187, 197), bubble=bub if n >= 157 else 0.0)
    # 5 (200-273): he steps out (shock), his hand to the corner, the snatch (impact 243); round 2 (Tomas 1A): her empty
    #   pinch out and her shock HELD 15 frames, so the grab reads in a 4 fps grid; then her hand drops to her hip
    if n < 274:
        if n in (215, 236, 270): return X.shot5({215: 'a', 236: 'ab', 270: 'b'}[n])
        if n < 222: return X.shot5('a', out=seg(n, 200, 210))
        if n < 239: return X.shot5('ab', grab=seg(n, 222, 232))
        if n < 243: return X.shot5('ab', lean=.05 * seg(n, 239, 242))                 # anticipation: he leans back
        if n < 261:                                                             # 1A (13 Dec), round A: the INSERT, 243-260:
            return X.handover('snatch', YANK.get(n - 245, 0.0 if n < 249 else 1.0))   # both hold 6, his yank 4, her empty pinch 8
        if n < 266: return X.shot5('b', eva_hold='empty', eva_expr='shock')     # back wide: her empty pinch + her shock, held
        return X.shot5('b')
    # 6 (274-327): the insert: the whole strip, the push 1.6x on photo 3, MY AI brings the magnifier on the thumb
    if n < 328:
        if n == 280: return X.shot6a()
        if n == 318: return X.shot6()
        e = seg(n, 286, 302); lin = seg(n, 298, 314)
        if n < 286: return X.shot6(push=True, lens=False, e=0.0)
        return X.shot6(push=True, lens=lin > 0, e=e, lens_in=lin)
    # 7 (328-367): Eva takes it back: the strip zips to her (333-339); HIS empty pinch stays out, deadpan, 15+ frames
    if n < 368:
        if n == 330: return X.shot7('a')
        if n == 364: return X.shot7('b', ai=(112, None, 6))                    # the relocked 7b (2A)
        if n < 333: return X.shot7('a')
        if n < 345:                                                             # 1A (13 Dec): the hand-over INSERT, 333-344
            return X.handover('back', YANK.get(n - 333, 0.0 if n < 337 else 1.0))
        X.shot7('a')                                                            # measures 7a's contact for the in-between
        # 2A (13 Dec): the curtain ripples (345-352), MY AI rolls out from behind him to the left (347-360) and turns to Eva
        # round A (13 Dec): the curtain bulges twice (MY AI pushing from inside), then MY AI pops out through it in front
        cur = .45 + .30 * math.sin(math.pi * (n - 345) / 5) ** 2 if n < 355 else .45
        if n < 351: ai = None
        else: ai = (112, None, -6 + 12 * seg(n, 353, 362))
        return X.shot7('b', e=1.0, e_hand=seg(n, 355, 361), ai=ai, curtain=cur) # back wide: his empty pinch out, deadpan
    # 8 (368-427): she bends, MY AI hops up; the kiss HELD 18 frames, the print appears on the dome at the contact;
    #   they part, the dog trots off; she walks out right
    if n < 428:
        if n == 382: return X.shot8('a', mark=False)
        if n == 404: return X.shot8('b')
        # Tomas 13 Dec ("the robot hops unnaturally"): crouch, jump straight up, the kiss at the apex (the locked 8a),
        # fall, land with a squash; the kiss's result (the print, the hearts) held on the ground
        AX = 640                                                                # 8a's x (from her lips at 12 deg)
        if n < 373:
            k = seg(n, 368, 372); return X.shot8('a', bend=12 * k, hop_k=0.0, heart_k=0.0, squash=.12 * k, ax_fix=AX)
        if n < 379:
            t = (n - 373) / 6; return X.shot8('a', hop_k=1 - (1 - t) ** 2, heart_k=0.0, squash=-.06 * (1 - t), ax_fix=AX)
        if n < 386:
            return X.shot8('a', hop_k=1 - .03 * ((n - 382) / 3) ** 2, heart_k=back((n - 379) / 4), smooch=(n - 379) / 16, mark=n >= 384, ax_fix=AX)
        if n < 392:
            t = (n - 385) / 6; return X.shot8('a', hop_k=1 - t * t, heart_k=1.0, smooch=(n - 379) / 16, mark=True, squash=-.05 * t, ax_fix=AX)
        if n < 395:
            return X.shot8('a', hop_k=0.0, heart_k=1.0, smooch=(n - 379) / 16, mark=True, squash=.12 * (1 - (n - 392) / 3), ax_fix=AX)
        if n < 402:
            k = 1 - seg(n, 395, 401)
            return X.shot8('a', bend=12 * k, hop_k=0.0, dog_dx=90 * (n - 394) ** 1.2, heart_k=k, mark=True, ax_fix=AX)
        return X.shot8('b', walk_dx=(n - 404) * 13, walk_ph=1.0 + (n - 404) * .35)
    # 9 (428-479): the coin, MY AI shrugs, they step in, the coin drops, the flash flares through the curtain; OUR PHOTO
    if n < 480:
        if n == 436: return X.shot9()
        if n < 444: return X.shot9(coin_dy=-14 * math.sin(math.pi * (n - 428) / 8))
        if n < 454: return X.shot9(tilt=6 - 12 * math.sin(math.pi * (n - 444) / 10))
        if n < 470:                                                             # 4A: MY AI rolls in leaning, he follows in three
            w = ((n - 454) / 15) * .999                                         # steps (linear: a walk keeps its pace), both hop
            return X.shot9(walk=w, hop=50 * math.sin(math.pi * (n - 464) / 6) if n >= 464 else 0.0)
        return X.shot9(inside=True, glow=[0, 0, .9, .7, .45, .25, .1, 0, 0, 0][n - 470], label='OUR PHOTO' if n >= 472 else 'ITS PHOTO')
    # 10 (480-497): they drop onto the bench into frame 0's pose; the last frame IS frame 0
    if n == 488: return X.shot10(0.45)
    t = (n - 480) / 8 * .45 if n < 488 else .45 + (n - 488) / 9 * .55
    return X.shot10(t)

FREEZE = [(20, 36), (80, 96), (140, 156), (243, 261), (274, 328), (333, 345), (470, 480)]   # photos and inserts: no rigs
TAKES = {'hoody': {206: -.05, 207: .06, 208: .02, 60: -.04, 61: .05, 62: .015},             # 5: shock stepping out; 2a: "Huh"
         'myai': {351: .10, 352: -.06, 353: .03},                                             # 7: it pops out of the curtain
         'eva': {261: -.05, 262: .06, 263: .02,                                               # 5: her shock, her pinch emptied
                 160: -.03, 161: -.05, 162: .02, 163: .06, 164: .07, 165: .06, 166: .05, 167: .03, 168: .015}}   # 4: the strip!
LEAN = {'eva': {162: -.02, 163: -.05, 164: -.07, 165: -.07, 166: -.06, 167: -.04, 168: -.02, 169: -.01}}  # 4: she leans to the slot
AMP = lambda n: .012 if 156 <= n < 200 else .008                                                       # 4: a deeper breath (wide)
PHASE = {'hoody': 0.0, 'eva': 1.3, 'myai': 2.6, 'dog': 0.0}

# ---- lip sync (Tomas 13 Dec): Perfect Date's way (render.py env/talk): the take's loudness per frame, smoothed, opens
# his mouth. The line positions are read from audio.py itself, so picture and sound cannot drift apart.
def _lip_table():
    import re, ast, soundfile as sf
    src = open(os.path.join(HERE, 'audio.py')).read(); block = src[src.index('LINES = ['):src.index('lines = []')]
    out = {}
    for name, t in re.findall(r"\('(h_\w+)',\s*([^,]+),", block):
        t0 = eval(t, {'fr': lambda f: f / 30})
        a, sr = sf.read(os.path.join(HERE, 'vo', name + '.wav')); hop = sr // 30
        e = np.array([np.sqrt(np.mean(a[i:i + hop] ** 2)) for i in range(0, len(a) - hop + 1, hop)])
        lo, hi = np.percentile(e, 10), np.percentile(e, 95)
        e = np.clip((e - lo) / (hi - lo + 1e-9), 0, 1); e = np.convolve(e, [.25, .5, .25], 'same')
        out[name] = (int(round(t0 * 30)), e)
    return out
LIP = _lip_table()
def mouth(n):
    for name, (f0, e) in LIP.items():
        if f0 <= n < f0 + len(e): return float(e[n - f0])
    return 0.0
def life_for(n):
    """The life layer's settings for frame n; {} on keys (so they stay the locked stills) and in photos and inserts."""
    if n in KEYS or any(a <= n < b for a, b in FREEZE): return {}
    d = min(abs(n - k) for k in KEYS); w = min(1.0, d / 6)                      # fades to 0 into every key (and the seam)
    nk = min(KEYS, key=lambda k: abs(n - k))
    L = {}
    for name, ph in PHASE.items():
        e = {}
        if name != 'dog': e['b'] = AMP(n) * w * math.sin(2 * math.pi * n / 70 + ph)
        else: e['f'] = (n - nk) * 1.0                                            # tail: sin(f*.6) is 0 on the key frame
        e['rot'] = LEAN.get(name, {}).get(n, 0.0)
        e['take'] = TAKES.get(name, {}).get(n, 0.0)
        if name == 'hoody': e['op'] = .1 + .9 * mouth(n) if mouth(n) > .05 else 0.0   # lip sync
        if name in ('hoody', 'eva') and d >= 3:                                  # a 2-frame blink, every ~2.5 s, off the keys
            e['blink'] = (n + int(ph * 17)) % 76 in (0, 1)
        L[name] = e
    return L

POPS = [(22, 'ITS PHOTO'), (472, 'OUR PHOTO')]                                 # grill 13 Dec, 5A: the label switch pops
POP_LEN = 13                                                                      # 22-34 (k3 at 35) and 472-484 (s10a at 488)
def pill_pop(surf, label, k):
    """The bar's pill, popped: it jumps down-left out of the bar at up to 1.6x, tilts, holds, goes back (series rule: "pop it
    big for half a second"). Its box stays inside the apps' safe zone (x 60-960, y 210-1600). k: 0..1 through the pop."""
    import cairo
    c = cairo.Context(surf)
    c.select_font_face('Lilita One'); c.set_font_size(58); w = max(200, c.text_extents(label).width + 96)
    px, iy = 1020 - w / 2, 222 + 69                                               # where the bar draws it (chars.topbar)
    up = back(k / .3, 1.7) if k < .3 else (1.0 if k < .75 else 1 - ss((k - .75) / .25))
    sc = 1 + .6 * up; cx = px + (960 - w * 1.6 / 2 - 10 - px) * up; cy = iy + 35 * up       # clear of the caption (top y 412)
    c.save(); c.translate(cx, cy); c.rotate(-.06 * up); c.scale(sc, sc)
    X.rr(c, -w / 2, -44, w, 88, 44); X.fs(c, X.YEL, 7); X.txt(c, label, 0, 0, 58, X.INK, lw=0)
    c.restore()
    return (cx - w * sc / 2, cy - 44 * sc, cx + w * sc / 2, cy + 44 * sc)         # its box (axis-aligned, before the tilt)

def frame(n):
    LF.LIFE.clear(); LF.LIFE.update(life_for(n))
    try: surf = _frame(n)
    finally: LF.LIFE.clear()
    for a, label in POPS:
        if a <= n < a + POP_LEN: pill_pop(surf, label, (n - a) / (POP_LEN - 1))
    return surf

def arr(surf):
    a = np.frombuffer(surf.get_data(), np.uint8).reshape(surf.get_height(), surf.get_stride() // 4, 4)[:, :surf.get_width(), :3]
    return np.ascontiguousarray(a)                                              # BGR (cairo's byte order on little-endian)

def _one(n): return n, arr(frame(n)).tobytes()

def key_gate():
    bad = []
    for n, k in KEYS.items():
        a = arr(frame(n)).astype(int); b = cv2.imread(os.path.join(HERE, 'baseline', k + '.png')).astype(int)
        d = int(np.abs(a - b).max()); print(f'{"PASS" if d == 0 else "FAIL"}  f{n} = {k}: {d}/255')
        if d: bad.append(k)
    print('KEYS PASS' if not bad else 'KEYS FAIL: ' + ', '.join(bad)); return not bad

if __name__ == '__main__':
    if '--keys' in sys.argv: sys.exit(0 if key_gate() else 1)
    if '--frames' in sys.argv:
        for n in map(int, sys.argv[sys.argv.index('--frames') + 1].split(',')):
            frame(n).write_to_png(os.path.join(HERE, 'stills', f'film_{n}.png'))
        sys.exit(0)
    from multiprocessing import Pool
    out = os.path.join(HERE, 'photo_booth_rough_v13.mp4'); outl = out.replace('.mp4', '_label.mp4')
    enc = lambda path: subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', '30',
        '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p',
        '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', path], stdin=subprocess.PIPE)
    p, pl = enc(out), enc(outl)
    with Pool(2) as pool:
        for n, b in pool.imap(_one, range(N), chunksize=4):
            p.stdin.write(b)
            img = np.frombuffer(b, np.uint8).reshape(1920, 1080, 3).copy()
            tag = KEYS.get(n, '') ; sh = [s for s, a, z in SHOTS if a <= n < z][0]
            cv2.putText(img, f'{sh}  f{n}  {tag}', (40, 1880), cv2.FONT_HERSHEY_SIMPLEX, 1.1, (40, 40, 40), 3, cv2.LINE_AA)
            pl.stdin.write(img.tobytes())
    for q in (p, pl): q.stdin.close(); q.wait()
    import json; json.dump([[s, a / 30, z / 30] for s, a, z in SHOTS], open(os.path.join(HERE, 'cuts.json'), 'w'))
    print(out)
