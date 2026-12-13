"""Comfort Zone V9 - step 5: the full motion pass (Tomas 12 Dec: "taip, tinka" after the five motion tests).
One function per frame: the approved motion tests own their frames (walk, robot, medal, pickup, phone), the card is the loop's own,
and the shots between them get their in-betweens here. On top of all of it: breathing (Hoody's knees, the robot's body), Hoody's
hair bob and blinks (the rig's own clock), his mouth on his two lines (from his recordings' loudness), the cloud drifting in,
the rain coming up, the plaid and the cat onto the robot's lap, the reach on tiptoe, the selfie flash, the title label popping big.
  python3 motion_v9.py           -> cz9_motion.mp4 (1080x1920, 30 fps, 540 frames, silent), cz9_motion_540.mp4 (review copy)
  python3 motion_v9.py --sheet   -> motion_test/sheet_*.png (neutral names for the cold mute test)"""
import os, sys, math, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
import stage_v9 as ST, scene_v9 as SC, cam_v9 as CAM, g3_v9 as G, timing_v9 as T, loop_v9 as LP, cast_cz2 as CV
import walk_v9, robot_v9, medal_v9, pickup_v9, phone_v9
from scene_v9 import W, H, F, B_X, RX, SEAT_Y
from PIL import Image

def ease(u): u = min(1., max(0., u)); return u * u * (3 - 2 * u)
def lerp(a, b, u): return a + (b - a) * u
def seg(n, a, b): return min(1., max(0., (n - a) / float(b - a)))

# ---- the mouth: his own recordings' loudness, frame by frame ----
def envelope(L):
    p = os.path.join(HERE, 'sound_v9', 'line_%s.wav' % L['name'])          # the clip the mix plays (sound_v9 writes it), if it is there
    if os.path.exists(p):
        import soundfile as sf
        x, sr = sf.read(p); hop = sr // 30; rms = np.array([np.sqrt(np.mean(x[i:i + hop] ** 2)) for i in range(0, len(x) - hop, hop)])
        on = np.where(rms > rms.max() * .12)[0]; rms = rms[on[0]:on[-1] + 1]; return np.clip(rms / np.percentile(rms, 90), 0, 1)
    return envelope_take(L)
def envelope_take(L):
    a, b = L['take']; raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(a), '-t', str(b - a), '-i', os.path.join(HERE, L['file']), '-ac', '1', '-ar', '48000', '-f', 's16le', '-'],
                                            capture_output=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768.; hop = 1600
    rms = np.array([np.sqrt(np.mean(x[i:i + hop] ** 2)) for i in range(0, len(x) - hop, hop)])
    on = np.where(rms > rms.max() * .12)[0]; rms = rms[on[0]:on[-1] + 1]                # the voiced part: it starts on the line's frame
    return np.clip(rms / np.percentile(rms, 90), 0, 1)
MOUTH = {L['name']: (L['start'], envelope(L)) for L in T.LINES}
def mouth(n):
    for start, env in MOUTH.values():
        if start <= n < start + len(env): return float(env[n - start]) ** .7
    return 0.

# ---- the title label pops big for half a second when it changes (series rule) ----
_topbar = F.topbar
POP = {'k': 1.0}
def topbar(c, label):
    """The series bar; while the label changes, only its capsule swells from its right end (every-failure keyposes.capsule_pop, the
    series' own pop: measured never to run over ME + MY AI, and the bar's ends never move, so it stays inside x 60-960)."""
    k = POP['k']
    if k == 1.0: return _topbar(c, label)
    import cairo
    from kit import rr, fs, txt, INK
    YEL = F.YEL
    cc = cairo.Context(F.BAR); cc.set_operator(cairo.OPERATOR_CLEAR); cc.paint(); cc.set_operator(cairo.OPERATOR_OVER)
    F.Sh.topbar(cc, label)
    cc.select_font_face('Lilita One'); cc.set_font_size(58); w = max(200, cc.text_extents(label).width + 96); iy = 291
    cc.set_font_size(68); k = 1 + (k - 1) * min(1, ((1020 - 274 - cc.text_extents('ME + MY AI').width - 14) / w - 1) / (k - 1))
    cc.save(); cc.translate(1020, iy + 40 * (k - 1)); cc.scale(k, k); rr(cc, -w, -44, w, 88, 44); fs(cc, YEL, 7); txt(cc, label, -w / 2, 0, 58, INK, lw=0); cc.restore()
    if POP.get('flash'): cc.save(); cc.translate(1020, iy + 40 * (k - 1)); cc.scale(k, k); rr(cc, -w, -44, w, 88, 44); cc.set_source_rgba(1, 1, 1, .85); cc.fill(); cc.restore()   # one white blink as the label turns
    c.save(); c.translate(64, 222); c.scale(F.BARK, F.BARK); c.translate(-36, -222); c.set_source_surface(F.BAR, 0, 0); c.paint(); c.restore()
F.topbar = topbar
def pop(n):
    for f0 in (20, 436):
        if f0 <= n < f0 + 15: u = (n - f0) / 15.; return 1 + .35 * math.sin(math.pi * u) * (1 - u * .3)   # (cold: scaling the whole pill ran off the left edge; now only the label capsule swells)
    return 1.0

def bar_at(n): return 'HIS MEDAL' if 20 <= n < 436 else 'ITS MEDAL'          # (2A) ITS on the selfie flash, after it is back on the seat
def cam_at(n):
    for num, c, a, b, keys, what in T.SHOTS:
        if a <= n < b: return num, c
    return 15, 'CARD'

# ---- the shots between the tests ----
PLAID_BACK = (SC.A['plaid'][0], SC.A['plaid'][1], 186, 118, .04); PLAID_LAP = (RX, SEAT_Y + ST.SINK - 4 + 22, 236, 44, 0.)
def shot6(n):                                                            # 222-248: the plaid comes off the back onto its knees; the cat hops onto its lap
    st = dict(robot=('seat', dict(look=(14, -4))), slippers='robot', hoody_=dict(G.DOUBT), cat_='left')
    u = seg(n, 224, 238)                                                # (polish 2: at 7 frames it 'snapped' onto its lap)
    if u <= 0: st['plaid'] = 'back'
    elif u < 1:
        e = ease(u); p = [lerp(a, b, e) for a, b in zip(PLAID_BACK, PLAID_LAP)]; p[1] -= 40 * math.sin(math.pi * u)
        st['plaid'] = ('at', *p)
    else: st['plaid'] = 'lap'
    v = seg(n, 239, 247)
    if 0 < v < 1:
        a, b = ST.CAT_AT['left'], ST.CAT_LAP; st['cat_'] = ('at', lerp(a[0], b[0], ease(v)), lerp(a[1], b[1], ease(v)) - 60 * math.sin(math.pi * v))
    elif v >= 1: st['cat_'] = 'lap'
    if n >= 238: st['eva_'] = ('charmed', 'him')
    return st

def state(n):
    if 24 <= n < 96: st = dict(CAM.K['1'])
    elif 96 <= n < 150: st = walk_v9.state(n)
    elif 150 <= n < 222: st = robot_v9.state(n); st.setdefault('plaid', 'back')
    elif 222 <= n < 248: st = shot6(n)
    elif 248 <= n < 355: st = medal_v9.state(n)
    elif 355 <= n < 420: st = pickup_v9.state(n)
    else: st = phone_v9.state(n)
    st = dict(st)
    # the cloud: drifts in over shot 4 (no rain yet), the rain comes up on shot 7
    if n >= 150:
        dx = 560 * (1 - ease(seg(n, 158, 194))); rain = ease(seg(n, 246, 256))
        st['weather'] = (rain, n, dx) if n < 256 else (1, n)
    # shot 1 (motion gate: 0.39, 'frozen'): he jabs his point on the motto's two stresses; the robot glances at his slippers (the want, planted)
    if 24 <= n < 96:
        g = math.sin(math.pi * seg(n, 66, 84))
        if g > 0:
            kw = dict(st['robot'][-1]); kw['look'] = (lerp(16, 10, g), lerp(-6, 22, g)); kw['tilt'] = 8 * g; st['robot'] = st['robot'][:-1] + (kw,)
    # (Tomas 12 Dec, slippers 1A) FEET: its arms hang (arms up read 'it stretches'); its feet settle into his slippers with two little bounces, the ears flop each time
    if 172 <= n < 192 and st['robot'][0] == 'stand':
        kw = dict(st['robot'][-1]); kw['arms'] = ('down', 'down')
        if 184 <= n < 191: kw['bob'] = kw.get('bob', 0) - 7 * abs(math.sin(math.pi * (n - 184) / 3.5))   # two little bounces settle its feet in (the legs stay in the slippers)
        st['robot'] = st['robot'][:-1] + (kw,)
    # (slippers 2A) shot 3: out in the rain-to-be, he glances back at the slippers he left (their ears still swinging)
    if 140 <= n < 149:
        h = dict(st['hoody_']); h['gaze'] = -34 * math.sin(math.pi * seg(n, 140, 149)); hd = dict(h.get('head') or {}); hd['rot'] = -.06 * math.sin(math.pi * seg(n, 140, 149)); h['head'] = hd; st['hoody_'] = h
    # (slippers 3A) the end: on the sofa, its legs swing up and down, his bunny slippers on its feet
    if 442 <= n < 510 and st['robot'][0] == 'seat':
        kw = dict(st['robot'][1]); ph = 2 * math.pi * (n - 442) / 20.; kw['kick'] = (.55 + .35 * math.sin(ph), .55 + .35 * math.sin(ph + math.pi)); st['robot'] = ('seat', kw)
    # (continuity: his reaching arm snapped down in one frame at 278) the arm comes down over 7 frames, off his toes
    if 277 <= n < 285:
        e = ease(seg(n, 277, 284)); CV.ARM_MIX.update({-1: ('free', 'rest', e), 1: ('rest', 'ease', e)})
        h = dict(G.SHOCK); h['arms'] = ('mix', 'mix'); h['tiptoe'] = G.TIP * (1 - e); h['expr'] = 'shock'; st['hoody_'] = h
    # shot 10 (motion gate: 0.17, 'frozen'): once it stops, the robot WANTS it: heart eyes on the medal, as on the slippers in shot 4
    if 336 <= n < 355 and st['robot'][0] == 'seat':
        kw = dict(st['robot'][1]); kw['eye'] = 'heart'; kw['tilt'] = 10 * ease(seg(n, 336, 342)); st['robot'] = ('seat', kw)
    # the reach: on tiptoe he strains for the medal, a palm short (248-270)
    if 248 <= n < 270:
        h = dict(st['hoody_']); h['tiptoe'] = G.TIP + 7 * max(0., math.sin(2 * math.pi * (n - 248) / 11.)); st['hoody_'] = h
    # the selfie flash (bar 7: ITS MEDAL), and the robot waving to her phone
    if 420 <= n < 442:                                                   # (Tomas 12 Dec, 2A: no teleport) it hops back up onto the seat with the medal on
        st['cat_'] = 'left'; st['plaid'] = 'seat'
        if n < 423: st['robot'] = ('stand', pickup_v9.PX, SC.FRONT, dict(eye='happy', look=(-16, -6), arms=('hold', 'hold'), bob=-8 * seg(n, 420, 423)))
        elif n < 433:
            t = n - 423; T_ = 10.; gv = 3.45; vy = ((ST.SEAT_GY - SC.FRONT) - .5 * gv * T_ * T_) / T_; gy = SC.FRONT + vy * t + .5 * gv * t * t
            st['robot'] = ('stand', lerp(pickup_v9.PX, RX, ease(t / T_)), gy, dict(eye='happy', look=(-16, -6), arms=('up', 'up'), air=SC.FRONT - gy))
        else:
            st['robot'] = ('seat', dict(look=(-10, -16), eye='happy')); st['plaid'] = 'lap'
            v = seg(n, 434, 441)
            if v >= 1: st['cat_'] = 'lap'
            elif v > 0: a, b = ST.CAT_AT['left'], ST.CAT_LAP; st['cat_'] = ('at', lerp(a[0], b[0], ease(v)), lerp(a[1], b[1], ease(v)) - 50 * math.sin(math.pi * v))
    if 420 <= n < 475:
        e = list(st['eva_']);
        if 436 <= n < 440: e[3] = 1 - (n - 436) / 4.
        st['eva_'] = tuple(e)
        if 441 <= n < 478 and st['robot'][0] == 'seat':
            kw = dict(st['robot'][1]); kw['wave'] = True; st['robot'] = ('seat', kw)
        if 433 <= n < 478 and st['robot'][0] == 'seat': kw = dict(st['robot'][1]); kw['tilt'] = 6 * math.sin(2 * math.pi * (n - 420) / 14.); st['robot'] = ('seat', kw)
    st = polish(n, st)
    # secondary on everyone: Hoody's head clock (hair bob, blinks), his mouth, his breath; the robot's breath
    h = st.get('hoody_')
    if h:
        h = dict(h); hd = dict(h.get('head') or {}); hd.setdefault('f', n)
        m = mouth(n)
        if m > .02: hd['op'] = m
        h['head'] = hd
        if not (96 <= n < 150): h['crouch'] = h.get('crouch', 0) + 3 * (1 + math.sin(2 * math.pi * n / 54.)) / 2
        st['hoody_'] = h
    r = st.get('robot')
    if r:
        kw = dict(r[-1]); kw['bob'] = kw.get('bob', 0) + 2.5 * math.sin(2 * math.pi * n / 46.)
        st['robot'] = r[:-1] + (kw,)
    return st

# ---------------- polish round 1 (Tomas 12 Dec, grill: "visi A") ----------------
import random, cairo
from keyposes import A as AI
OV = {}                                                                  # this frame's overlays and transforms
_eva, _cat, _frame, _myai = ST.eva, ST.cat, ST.frame, AI.myai
def eva_w(c, *a, **k):
    dy, rot = OV.get('eva', (0., 0.))
    c.save(); c.translate(ST.EVA_X, ST.EVA_HIP + dy); c.rotate(rot); c.translate(-ST.EVA_X, -ST.EVA_HIP); _eva(c, *a, **k); c.restore()
def cat_w(c, x, y, s=ST.CS, state='asleep', *a, **k):
    if OV.get('cat_awake') and state == 'asleep': state = 'awake'
    _cat(c, x, y - OV.get('cat_dy', 0.), s, state, *a, **k)
def myai_w(c, x, gy, s, **kw):
    q = OV.get('rsq', 0.)
    if not q: return _myai(c, x, gy, s, **kw)
    c.save(); c.translate(x, gy); c.scale(1 + q * .6, 1 - q); c.translate(-x, -gy); _myai(c, x, gy, s, **kw); c.restore()
def frame_w(c, **state):
    B = _frame(c, **state)
    for (x, y, u) in OV.get('dust', []):                                 # a puff where something lands
        for q in (-1, 1):
            SC.ell(c, x + q * (26 + 46 * u), y - 6 - 10 * u, 16 + 14 * u, 9 + 7 * u); c.set_source_rgba(.95, .9, .8, .55 * (1 - u)); c.fill()
    for (x, y, u) in OV.get('splash', []):                               # raindrops breaking on the floor and on his shoulders
        for q in (-1, 1):
            c.move_to(x, y); c.curve_to(x + q * 6, y - 10 * u - 4, x + q * 12, y - 12 * u - 4, x + q * (10 + 12 * u), y - 2); c.set_source_rgba(.75, .88, 1, .85 * (1 - u)); c.set_line_width(3); c.stroke()
    if OV.get('scorch'):                                                 # the plate's corner stays burnt and smokes to the end
        sx, sy = SC.SIGN[0] + SC.SIGN[2] / 2 + 4, SC.SIGN[1] - SC.SIGN[3] / 2 - 4; t = OV['scorch']
        for dx, dy, r in ((0, 0, 30), (-22, 10, 20), (8, 22, 18)): SC.ell(c, sx + dx, sy + dy, r, r * .8); c.set_source_rgba(.05, .05, .07, .82); c.fill()
        for ph in (0, 17, 34):
            u = ((t * 1.1 + ph) % 50) / 50.; SC.ell(c, sx + 14 * math.sin(u * 6 + ph), sy - 26 - 90 * u, 10 + 16 * u, 10 + 16 * u); c.set_source_rgba(.75, .78, .85, .45 * (1 - u)); c.fill()
    if OV.get('bolt'):                                                   # (nine silent reads missed the cause) a long forked bolt from the sky onto the plate's corner; the plate flashes white
        sx, sy = SC.SIGN[0] + SC.SIGN[2] / 2 + 4, SC.SIGN[1] - SC.SIGN[3] / 2 - 6
        pts = [(1040, 150), (992, 232), (1022, 276), (962, 352), (990, 392), (sx, sy)]; fork = [(1022, 276), (1062, 330), (1044, 372), (1072, 430)]
        for lw, col in ((34, (1, .95, .5, .35)), (16, (1, 1, .8, .9)), (7, (1, 1, 1, 1))):
            for P_ in (pts, fork):
                c.move_to(*P_[0]); [c.line_to(*p) for p in P_[1:]]; c.set_source_rgba(*col); c.set_line_width(lw if P_ is pts else lw * .6); c.set_line_join(cairo.LINE_JOIN_MITER); c.stroke()
        x, y, w, h = SC.SIGN; SC.rr(c, x - w / 2 - 13, y - h / 2 - 13, w + 26, h + 26, 32); c.set_source_rgba(1, 1, .92, .7); c.fill()
        for a in range(8): c.move_to(sx, sy); c.line_to(sx + 70 * math.cos(a * math.pi / 4 + .3), sy + 70 * math.sin(a * math.pi / 4 + .3)); c.set_source_rgba(1, 1, .8, .9); c.set_line_width(8); c.stroke()
    for (x, y) in OV.get('drip', []):
        c.move_to(x, y); c.line_to(x, y + 12); c.set_source_rgba(.62, .82, 1, .9); c.set_line_width(4); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    return B
ST.eva, ST.cat, ST.frame, AI.myai = eva_w, cat_w, frame_w, myai_w

def pulse(n, f0, d): return math.sin(math.pi * seg(n, f0, f0 + d)) if f0 <= n < f0 + d else 0.
MOTTO_R = [(24, 'pointfwd'), (29, 'diag2'), (37, 'diag2'), (45, 'tuck'), (58, 'tuck'), (66, 'pump'), (73, 'pointfwd'), (96, 'pointfwd')]   # Leave (up at the sign) / your comfort (fist to his chest) / zone! (a sweep out)
def polish(n, st):
    from scene_v9 import MID, FRONT, A_X, HS
    OV.clear(); SC.ENVS.clear(); ST.CATFX.clear()
    # 4 the set lives: the medal sways and the bulbs chase from the first frame; the lamp blinks on the thunder
    SC.ENVS['sway'] = .10 * math.sin(2 * math.pi * n / 40.) if n < 270 else 0.; SC.ENVS['chase'] = n // 5
    if n in (270, 271, 274, 275, 279): SC.ENVS['lamp_off'] = True
    ST.CATFX['wag'] = 14 * math.sin(2 * math.pi * n / 23.) * (1 if (n // 46) % 2 == 0 else .3)      # 3 the cat: its tail never stops
    # 1 shot 1: he acts the motto in three poses, his body springing on each stress
    if 24 <= n < 96:
        h = dict(st['hoody_']); cr = 24 * (pulse(n, 26, 9) + pulse(n, 42, 10) + pulse(n, 60, 6)); h['air'] = 22 * pulse(n, 66, 9)   # a dip on each stress, a little hop on 'zone!'
        for (a, pa), (b, pb) in zip(MOTTO_R, MOTTO_R[1:]):
            if a <= n <= b:
                k = ease((n - a) / float(b - a)); ta, tb = (walk_v9.arm_target(p, 1, A_X, cr, 0) for p in (pa, pb))
                h['free'] = {1: ((lerp(ta[0][0], tb[0][0], k), lerp(ta[0][1], tb[0][1], k)),) + (tb if k > .5 else ta)[1:]}; break
        la = 'hip' if n < 62 or n >= 84 else 'diag2'                       # both fists up on 'zone!'
        h['arms'] = (la, 'free'); h['crouch'] = cr; hd = dict(h.get('head') or {}); hd['rot'] = .07 * (pulse(n, 26, 9) - pulse(n, 42, 10) + pulse(n, 64, 10)); h['head'] = hd; st['hoody_'] = h
        # the room answers him: the robot bounces on every beat and cheers on 'zone!'; her phone flashes on the pose
        r = st['robot']; kw = dict(r[-1]); kw['bob'] = kw.get('bob', 0) + 9 * abs(math.sin(math.pi * n / 15.))
        if 62 <= n < 84: kw['arms'] = ('wave', 'wave'); kw['eye'] = 'happy'
        st['robot'] = r[:-1] + (kw,)
        SC.EAR['flop'] = .25 * (pulse(n, 28, 8) + pulse(n, 44, 8) + pulse(n, 64, 8))
    # polish 2.1: outside, he is no statue while it takes his medal: 'hey, that's mine!', a step to the line, then his shoulders drop
    if 372 <= n < 420 and st.get('hoody_'):
        h = dict(st['hoody_']); ur = ease(seg(n, 376, 384)) * (1 - ease(seg(n, 400, 410)))
        if ur > 0: CV.ARM_MIX[-1] = ('rest', 'pointfwd', ur); h['arms'] = ('mix', h.get('arms', ('rest', 'ease'))[1])
        h['x'] = h['x'] - 36 * ease(seg(n, 380, 388)) + 36 * ease(seg(n, 411, 419)); sl = ease(seg(n, 404, 412))
        h['crouch'] = h.get('crouch', 0) + 9 * pulse(n, 380, 8) + 9 * pulse(n, 411, 8) + 12 * sl; hd = dict(h.get('head') or {}); hd['rot'] = .09 * sl - .05 * ur; h['head'] = hd; st['hoody_'] = h
    # polish 2.2: the bolt is long and stays (flickering) 10 frames; the corner is burnt from then on
    if 269 <= n < 280:
        fx = dict(st.get('fx') or {}); on = n in (269, 270, 271, 272, 274, 275, 276, 278); fx.pop('bolt', None)
        if on: fx['bolt'] = 1; OV['bolt'] = True
        st['fx'] = fx
    if n >= 270: OV['scorch'] = n
    # polish 2.3: the two stretches still under the motion mark: his landing pose outside (the robot cheers him), the waiting robot's legs
    if 124 <= n < 150:
        h = dict(st['hoody_']); h['air'] = h.get('air', 0) + 14 * pulse(n, 141, 5) + 14 * pulse(n, 146, 4); st['hoody_'] = h
        r = st['robot']; kw = dict(r[-1]); kw['bob'] = kw.get('bob', 0) + 9 * abs(math.sin(math.pi * n / 7.5)) * (1 - seg(n, 140, 150))
        if n < 140: kw['arms'] = ('wave', 'wave')
        st['robot'] = r[:-1] + (kw,)
    if 311 <= n < 355 and st['robot'][0] == 'seat':
        kw = dict(st['robot'][1]); ph = 2 * math.pi * (n - 311) / 9.; kw['kick'] = (.3 + .3 * math.sin(ph), .3 + .3 * math.sin(ph + math.pi)); st['robot'] = ('seat', kw)
    # 2 Eva reacts: follows his leap, laughs at the robot in his slippers, flinches at the bolt, watches the medal, shakes laughing
    e = list(st.get('eva_') or ('evacalm', 'him')); e += [26, 0.][len(e) - 2:] if len(e) < 4 else []
    dy = rot = 0.
    if 24 <= n < 96: dy = 4 * abs(math.sin(math.pi * n / 30.)); e[3] = max(0., 1 - (n - 74) / 4.) if 74 <= n < 78 else 0.; e[0] = 'charmed' if n >= 62 else e[0]
    if 106 <= n < 150: e[0] = 'impressed' if n >= 112 else e[0]; rot = .05 * ease(seg(n, 106, 124)) * (1 - seg(n, 138, 150)); e[2] = 26 + 10 * pulse(n, 108, 24)
    if 184 <= n < 222: e[0] = 'laugh'; dy = 5 * abs(math.sin((n - 184) * .9))
    if 270 <= n < 296: e[0] = 'notices'; rot = -.09 * math.exp(-(n - 270) / 7.) ; dy = -8 * math.exp(-(n - 270) / 4.)
    if 296 <= n < 355: e[0] = 'notices' if n < 312 else 'amused'; e[2] = lerp(26, 6, seg(n, 296, 330))
    if 404 <= n < 420: e[0] = 'laugh'; dy = 4 * abs(math.sin((n - 404) * .9))
    if 442 <= n < 475 or 493 <= n < 510: dy = 4 * abs(math.sin((n - 442) * .85))
    st['eva_'] = tuple(e); OV['eva'] = (dy, rot)
    # 3 the cat wakes and jumps at the thunder, then watches the medal
    if 270 <= n < 355: OV['cat_awake'] = True; OV['cat_dy'] = 34 * pulse(n, 270, 9)
    # 6 the medal settles like a coin: it rocks faster and smaller before it lies still; the robot leans out to it
    if 332 <= n < 355 and isinstance(st.get('medal'), tuple):
        m = list(st['medal']); t = n - 332; w = .55 * math.exp(-t / 7.) * math.sin(t * t * .09 + t * .5); m[3] += w; m[1] += w * medal_v9.R * .6; st['medal'] = tuple(m)
    if 336 <= n < 355 and st['robot'][0] == 'seat': kw = dict(st['robot'][1]); kw['rot'] = .07 * ease(seg(n, 336, 350)); st['robot'] = ('seat', kw)
    # robot: its antenna glows when it wants something or is delighted (the series' mood gauge)
    r = st.get('robot')
    if r and any(a <= n < b for a, b in ((153, 176), (184, 192), (336, 362), (404, 420), (436, 448))):
        kw = dict(r[-1]); kw['talk'] = .28 + .12 * math.sin(n * .8); st['robot'] = r[:-1] + (kw,)
    # 7 impacts: a squash on its landings, dust where feet land
    OV['rsq'] = .16 * (math.exp(-(n - 183) / 2.) if 183 <= n < 190 else math.exp(-(n - 371) / 2.) if 371 <= n < 378 else math.exp(-(n - 211) / 2.) * .6 if 211 <= n < 217 else 0.)
    OV['dust'] = [(x, y, (n - f) / 9.) for f, x, y in ((124, SC.B_X, MID + 4), (183, A_X, MID + 4), (371, pickup_v9.DROP_X, FRONT + 4), (305, medal_v9.LX, FRONT + 6)) if f <= n < f + 9]
    # 4/5 rain: drops break on the floor round him and on his shoulders; later he shivers, his hair drips, his forced smile twitches
    if n >= 252:
        rr_ = random.Random(n // 3); k = (n % 3) / 3.; h = st.get('hoody_') or {}; hx_ = h.get('x', SC.B_X)
        OV['splash'] = [(hx_ + rr_.uniform(-150, 110), MID + rr_.uniform(-6, 34), k) for _ in range(4)] + [(hx_ + q * 92 * HS + rr_.uniform(-14, 14), MID - 470 * HS + rr_.uniform(-4, 6), k) for q in (-1, 1)]
    if n >= 420 and st.get('hoody_'):
        h = dict(st['hoody_']); h['x'] = h['x'] + 2.5 * math.sin(n * 2.6) * (1 if n < 483 or n >= 492 else 0); hd = dict(h.get('head') or {})
        if n >= 494 and (n - 494) % 7 < 2: hd['blink'] = 1
        h['head'] = hd; st['hoody_'] = h
        OV['drip'] = [(h['x'] + dx, MID - 590 * HS + ((n * 9 + ph) % 120)) for dx, ph in ((-70, 0), (64, 50), (-10, 85))]
    return st

# the card's photo is taken after the lightning: its plate corner is burnt too (built once, before any frame)
OV['scorch'] = 499; _S = cairo.ImageSurface(cairo.FORMAT_RGB24, 8, 8); LP.card_on(cairo.Context(_S)); OV.clear()

def ear_flop(n):
    """The bunny ears bend and spring back when the feet leave them (110: his leap) and when the robot's feet drop in (183)."""
    f = 0.
    for f0, a in ((110, .45), (140, .3), (183, .7), (186, .35), (189, .3)):
        t = n - f0
        if 0 <= t < 14: f += a * math.exp(-t / 3.5) * math.cos(t * .95)
    return f

def picture(n):
    """The frame n as a PIL image (1080x1920)."""
    CV.ARM_MIX.clear(); POP['k'] = pop(n); POP['flash'] = 436 <= n < 438
    if POP['flash']: POP['k'] = max(POP['k'], 1.02)
    num, cam = cam_at(n)
    if cam == 'CARD': OV.clear(); OV.update({'scorch': n} if n >= 510 else {}); SC.ENVS.clear(); ST.CATFX.clear(); SC.EAR['flop'] = 0.; return LP.pil(LP.opening(n) if n < 100 else LP.ending(n))
    SC.EAR['flop'] = 0.; st = state(n); SC.EAR['flop'] += ear_flop(n)
    z, wx, wy = CAM.CAMS[cam]
    if 270 <= n < 286:                                                   # (the cameras' rule: a slight shake only on the thunder) a 3 % punch-in that jitters and dies
        e = math.exp(-(n - 270) / 5.); z2 = z * (1 + .03 * e); mx, my = (W / z - W / z2) / 2, (H / z - H / z2) / 2
        wx, wy = wx + mx * (1 + .9 * math.sin(n * 2.9)), wy + my * (1 + .9 * math.cos(n * 3.7)); z = z2
    if n >= 466: phone_v9.mix_pose(phone_v9.swing(n)); phone_v9.hoody_(n)   # the phone test's globals for this frame (its pose, his arm in-between)
    return CAM.shot(st, (z, wx, wy), bar_at(n))

if __name__ == '__main__':
    if '--sheet' in sys.argv:
        from PIL import ImageDraw, ImageFont
        os.makedirs(os.path.join(HERE, 'motion_test'), exist_ok=True)
        V = os.path.join(HERE, 'cz9_motion_540.mp4')
        for i, (a, b) in enumerate(((0, 270), (270, 540))):
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', V, '-vf', "select='between(n\\,%d\\,%d)',fps=6,scale=180:320,tile=9x6" % (a, b - 1), '-frames:v', '1',
                            os.path.join(HERE, 'motion_test', 'sheet_%d.png' % (i + 1))])
        sys.exit(0)
    out = os.path.join(HERE, 'cz9_motion.mp4'); tmp = out + '.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', '30', '-i', '-', '-c:v', 'libx264',
                          '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', tmp], stdin=subprocess.PIPE)
    for n in range(T.TOTAL):
        p.stdin.write(picture(n).tobytes())
    p.stdin.close(); p.wait(); os.replace(tmp, out)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', out, '-vf', 'scale=540:960', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', os.path.join(HERE, 'cz9_motion_540.mp4')])
    print(subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-show_entries', 'stream=width,height,r_frame_rate,nb_read_frames', '-of', 'csv=p=0', out], capture_output=True, text=True).stdout.strip())
