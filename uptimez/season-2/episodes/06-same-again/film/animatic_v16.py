"""E06 "Same Again" animatic v2 (outside audit, non-conflicting fixes): snips on the damage frame, distinct cut sounds,
locked camera (no push-ins), waist-up framing for the mic/stain/rose beats, passers-by walking behind the glass,
loop over the cut (intact stem in k02 -> SNIP on k01 frame 0), pen and button sounds. 540x960 review."""
import os, sys, subprocess, json
import numpy as np, soundfile as sf, cv2
os.environ.setdefault("KOKORO_DIR", "/home/claude/kokoro")
sys.path.insert(0, "/home/claude/repo/uptimez/src")
import sound_on as so

D = "/home/claude/e06g/"
SR = so.SR
FPS, W, H = 30, 540, 960
F = {i + 1: D + f for i, f in enumerate([
    "e06_k01_snip_v1", "e06_k02_shop_v1", "e06_k03_don_in_v3", "e06_k04_point_v5", "e06_k05_mic_v7",
    "e06_k06_stain_v6", "e06_k07_rose_v4", "e06_k08_sleeve_v4", "e06_k09_knees_v4", "e06_k10_shorts_v4",
    "e06_k11_contract_v7", "e06_k12_sign_v4", "e06_k13_exit_v4", "e06_k14_cardigan_v3", "e06_k15_button_v2", "e06_k11b_wave_v1", "e06_k11c_enter_v1"])}
CUTS = [(0.0, 1), (0.6, 2), (2.6, 3), (4.1, 4), (6.5, 5), (9.8, 6), (11.0, 7), (13.8, 8), (16.6, 9),
        (18.6, 10), (19.8, 11), (20.9, 18), (23.9, 12), (24.8, 13), (27.0, 14), (28.0, 15)]
T = 28.9                                                # the drawings' own clock (k13 ends 27.0, k15 28.0-28.9)
# 2 Jan (his pick A, "too long" -> short): after Don has left k13 (26.9 s) a 0.5 s insert, Don's hand slaps the season's
# FIND sticker on Flora's open door (sticker_find.py, E04 5.1s reused); k13's last 0.1 s goes; then k14 as before.
INS_F, INS_N, SKIP_N = 807, 15, 3                       # insert starts at film frame 807 (26.9 s), 15 frames; 3 old frames dropped
TF = T + (INS_N - SKIP_N) / 30                          # the film's length: 29.3 s
SHIFT = (INS_N - SKIP_N) / 30
WAIST = {4, 5, 6, 7}                                   # composition B
CROP_B = (40, 560, 740)                                # x0, y0, width (9:16)
# 31 Dec (his pick B): k07 becomes two close-ups from the same drawing so each line has wall for its bubble
K07_CU = 12.62
def crop_for(k, t):
    if k == 7: return (15, 628, 640) if t < K07_CU else (468, 671, 580)
    return CROP_B
WIDE_WIN = {2, 3, 4, 5, 6, 7, 8, 9, 10, 11}        # frames whose window shows the street
LINES = [(0.7, "flora", "Nobody buys flowers anymore."), (2.7, "don", "Want to be found?"),
         (4.13, "don", "With FIND, they line up!"), (5.84, "flora", "They droop."),
         (7.2, "don", "Your shop on every phone!"), (9.0, "flora", "They get spots."),
         (11.3, "don", "Customers everywhere!"), (12.8, "flora", "They grow wild."),
         (14.6, "don", "Sign, and they never stop coming."), (16.7, "flora", "Cut the stems, they last longer."),
         (24.9, "don", "Another satisfied customer.")]
rng = np.random.default_rng(6)


def env(n, k):
    return np.exp(-np.arange(n) / SR * k)


def noise(n, lo, hi):
    x = rng.standard_normal(n); X = np.fft.rfft(x); f = np.fft.rfftfreq(n, 1 / SR)
    X[(f < lo) | (f > hi)] = 0
    return np.fft.irfft(X, n)


def blade(f0=3400, k=90, g=1.0):
    n = int(0.09 * SR); t = np.arange(n) / SR; a = np.zeros(n)
    for d in (0.0, 0.03):
        s = int(d * SR); m = n - s
        a[s:] += (noise(m, 2500, 9000) * 0.6 + np.sin(2 * np.pi * f0 * t[:m]) * 0.5) * env(m, k)
    return a / np.abs(a).max() * g


def tap(f0=1800, g=0.5):
    n = int(0.05 * SR); t = np.arange(n) / SR
    a = (np.sin(2 * np.pi * f0 * t) + noise(n, 1500, 6000) * 0.5) * env(n, 140)
    return a / np.abs(a).max() * g


def fabric(dur=0.12, g=0.5):
    n = int(dur * SR); a = noise(n, 600, 5000) * np.minimum(1, np.arange(n) / (0.01 * SR)) * env(n, 18)
    return a / np.abs(a).max() * g


def thump(g=0.35):
    n = int(0.12 * SR); t = np.arange(n) / SR
    a = (np.sin(2 * np.pi * 90 * t) + noise(n, 60, 400) * 0.6) * env(n, 35)
    return a / np.abs(a).max() * g


def bell(g=0.25):
    n = int(0.8 * SR); t = np.arange(n) / SR
    a = sum(np.sin(2 * np.pi * f * t) * w for f, w in ((1568, 1), (2093, .6), (3136, .3))) * env(n, 5)
    return a / np.abs(a).max() * g


def ping(g=0.22):                                             # phone notification: two short sine blips
    out = []
    for f in (1760, 2349):
        n = int(0.07 * SR); t = np.arange(n) / SR; out.append(np.sin(2 * np.pi * f * t) * env(n, 30)); out.append(np.zeros(int(0.03 * SR)))
    a = np.concatenate(out); return a / np.abs(a).max() * g


def pen(dur=0.5, g=0.25):
    n = int(dur * SR); a = noise(n, 2000, 8000)
    am = (np.sin(2 * np.pi * 9 * np.arange(n) / SR) > -0.2).astype(float)
    a *= am * np.hanning(n)
    return a / np.abs(a).max() * g



# his scissors from Runway (31 Dec, sfx/scissors_runway.wav, 17 snips): each snip cut at its own attack
_RW = {}
def rsnip(at, g, dur=0.30):
    """the Runway snip whose attack is at `at` s in the file, placed so its attack lands on the frame; peak = g"""
    if 'x' not in _RW:
        x, sr = sf.read(D + "sfx/scissors_runway.wav"); _RW['x'] = x if sr == SR else np.interp(np.arange(int(len(x) * SR / sr)) * sr / SR, np.arange(len(x)), x)
    x = _RW['x']; i0 = int((at - 0.01) * SR); a = x[i0:i0 + int(dur * SR)].copy()
    n = len(a); fo = int(0.08 * SR); a[-fo:] *= np.linspace(1, 0, fo); a[:int(0.002 * SR)] *= np.linspace(0, 1, int(0.002 * SR))
    return a / (np.abs(a).max() + 1e-9) * g

def slap():
    """E04 e04_sound_v1.slap, as written there: a band of noise with a fast fall and a low body"""
    n = int(.12 * SR); t = np.arange(n) / SR; x = np.random.default_rng(51).standard_normal(n)
    lo = np.convolve(x, np.ones(5) / 5, 'same'); a = (x - lo) * np.exp(-t * 55) + .7 * np.sin(2 * np.pi * 190 * t) * np.exp(-t * 45)
    return a / np.abs(a).max() * 0.45


SFX = [  # time, sound
    (-0.01, rsnip(3.523, 0.30)),                          # rose: light organic snip
    (2.10 - 0.01, rsnip(0.483, 0.16)),                          # k02: small snip on "anymore"
    (6.50 - 0.01, rsnip(2.44, 0.42)), (7.10, tap()),            # mic: metal snip, plastic tap
    (9.80 - 0.01, rsnip(3.11, 0.36)), (9.82, fabric(0.10)),     # stain: short fabric cut
    (13.80 - 0.01, rsnip(1.498, 0.36)), (13.82, fabric(0.32, 0.55)), (14.20, thump()),  # sleeve: rip, landing
    (16.90 - 0.01, rsnip(3.936, 0.60)), (17.10 - 0.01, rsnip(4.65, 0.48)),               # leg lift: two empty CHIKs
    (18.60 - 0.01, rsnip(2.44, 0.50)), (18.78 - 0.01, rsnip(2.768, 0.45)), (18.78, thump(0.30)), (18.96, thump(0.28)),     # trousers: heavy snip, two pieces land
    (20.30 - 0.01, rsnip(5.035, 0.30)),                         # contract: blades close on air
    (21.90, ping()), (22.90, bell(0.30)), (24.05, pen(g=0.42)),                                          # signature
    (28.17 + SHIFT, tap(3200, 0.22)), (28.33 + SHIFT, tap(3400, 0.25)),                # Pam's button (after the insert: shifted)
    (INS_F / 30 + 0.20, slap()),                                                     # the FIND sticker lands (E04 e04_sound_v1.slap)
]


import voice_e06 as VE


def audio():
    mix = np.zeros(int(TF * SR) + SR)
    for t0, who, txt in LINES:
        a = np.asarray(so.dry(txt, VE.VOICE[who], VE.speed(t0, who)),
                       dtype=np.float64)
        k = int(t0 * SR); mix[k:k + len(a)] += a[:len(mix) - k]
        print(f"{t0:5.2f}-{t0 + len(a) / SR:5.2f} {who:5s} {txt}")
    for t0, s in SFX:
        k = max(0, int(t0 * SR)); mix[k:k + len(s)] += s[:len(mix) - k]
    mix = mix[:int(TF * SR)]
    import music_e06 as MU                                       # his pick A (31 Dec): tune cut on the CHIKs, strut for the exit
    MU.SR = SR
    mix = MU.mix(mix, TF, D + "sfx/music2.mp3", D + "sfx/music1.mp3")   # music2 = the pizzicato tune, music1 = the bass strut
    sf.write(D + "e06_animatic_v16_raw.wav", mix / np.abs(mix).max() * 0.7, SR)


# ---- passers-by behind the glass (window interior of the shop wide: x 0-350, y 425-886) ----
WX, WY = 0, 425
plate = cv2.imread(D + "window_plate.png")
spr = cv2.imread(D + "walker.png", cv2.IMREAD_UNCHANGED)
_, SY = np.load(D + "walker_xy.npy")


# library NPC walkers (animator uptimez/season-2/characters/npc_walkers/crowd)
# drawings 1-3 only (4 repeats the contact of 1); the body moves only when the drawing changes,
# by the amount that keeps the planted foot on the same spot (no sliding feet)
NPC_SC = 331.0 / 567.0
STEP_FPS = 6.0
DIVIDER = plate[:, 156:176].copy()
FEET = 461
NPC = {}


def _feet(a):
    al = a[..., 3] > 100; ys, xs = np.nonzero(al[al.shape[0] - 6:]); return xs.min(), xs.max()


def npc_set(name, d):
    if (name, d) not in NPC:
        fr = [cv2.resize(cv2.imread(D + f"npc/{name}__walk_{d}_0{i}.png", cv2.IMREAD_UNCHANGED), None,
                         fx=NPC_SC, fy=NPC_SC, interpolation=cv2.INTER_AREA) for i in range(1, 5)]
        f = [_feet(x) for x in fr]
        if d == "R":
            off = [0, f[0][1] - f[1][1], f[0][1] - f[2][1]]; adv = f[0][1] - f[3][0]
        else:
            off = [0, f[0][0] - f[1][0], f[0][0] - f[2][0]]; adv = f[0][0] - f[3][1]
        NPC[(name, d)] = (fr[:3], off, adv)
    return NPC[(name, d)]


# kept off every cut (rose 0.0, mic 6.5, stain 9.8, sleeve 13.8, trousers 16.6-18.9, contract 19.8-20.45)
WALKERS = [(0.6, 1, "green_coat_woman"),   # 0.6-2.6 "Nobody buys flowers anymore." while people pass by
           (14.4, 1, "red_coat_woman")]    # 14.4-16.4 "...they never stop coming." while one walks past


def window(t):
    w = plate.copy(); hw = w.shape[1]
    for t0, dd, name in WALKERS:
        u = t - t0
        if u < 0:
            continue
        fr, off, adv = npc_set(name, "R" if dd > 0 else "L")
        n = int(u * STEP_FPS); i = n % 3
        s = fr[i]; sw = s.shape[1]
        start = -sw if dd > 0 else hw
        x = int(start + (n // 3) * adv + off[i])
        if x > hw or x + sw < 0:
            continue
        y = FEET - s.shape[0]
        xs0, xs1 = max(0, x), min(hw, x + sw)
        part = s[:, xs0 - x:xs1 - x]
        y0 = max(0, y); part = part[y0 - y:]
        al = part[..., 3:] / 255.0
        w[y0:y0 + part.shape[0], xs0:xs1] = (part[..., :3] * al + w[y0:y0 + part.shape[0], xs0:xs1] * (1 - al)).astype(np.uint8)
    w[:, 156:176] = DIVIDER
    return w


FG = cv2.imread(D + "e06_k11b_wave_v1.png"); FGM = (cv2.imread(D + "fg_mask.png", 0) > 0)
BUY = [D + f"bv/{i:03d}.png" for i in range(1, 33)]


K11 = cv2.imread(D + "e06_k11_contract_v7.png")
_b1 = cv2.imread(BUY[0]).astype(int)
_m11 = (np.abs(K11.astype(int) - _b1).max(2) > 35).astype(np.uint8); _m11[:895] = 0                   # below the window
_m11 = cv2.morphologyEx(_m11, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
M11 = cv2.dilate(_m11, np.ones((3, 3), np.uint8)).astype(bool) | FGM


def buyer_shot(t):
    # FIND works: phone, ping, he stops and looks at the shop, the door; Don stays scared until the buyer looks, waves when the door opens
    u = t - 20.9
    if u < 1.0:   n = 1 + int(u * 9)                       # walking, eyes on the phone (bv 1-9)
    elif u < 1.15: n = 10                                  # 21.9 ping: he stops
    elif u < 1.75: n = 11                                  # phone down, he looks at the shop
    else:          n = min(20, 12 + int((u - 1.75) * 10.4))  # to the door, door opens ~22.9; stops on the threshold, clear of Don
    # 1 Jan (his word): drawings 14-16 carry the old generated door in front of him (grey glass over him, its edge through
    # his face); de-tinting them failed, so he waits on 13 while our door swings, and steps in on 17
    if 13 < n < 17: n = 13
    if u >= 2.14: n = min(20, 17 + int((u - 2.14) * 10.4))
    im = DR.k18(cv2.imread(BUY[n - 1]), t)                   # one door for the whole film (door.py)
    sh = np.roll(S1.SHADOW11, GD.DX18, axis=1); im[sh] = (im[sh].astype(np.float32) * 0.82).astype(np.uint8)   # his floor shadow
    im = GD.over(im, 18, t)                                  # Don from his Gemini take: trembling, then the grin and the wave
    im = PM.wide(im, 18, t)
    return cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA)


sys.path.insert(0, D)
import buyer_live as BL
from ink import ink as INK
LIVE = {}
POSES = {}


def live(k, t):
    if k not in LIVE:
        LIVE[k] = BL.prep(F[k].split('/')[-1].replace('_v4', '_v3'))
    f = int(round(t * 30))
    if f < 723:                                   # 1 poza (D_01)
        n = 'tarpiniai/D_plate/D_01'
    elif f < 737:                                 # veidas: D_06..D_12, po 2 kadrus
        n = f'tarpiniai/D_plate/D_{6 + (f - 723) // 2:02d}'
    elif k == 12:                                 # B_01..B_08, po 1 kadra, laikom iki kirpimo
        n = f'tarpiniai/B_plate/B_{min(8, 1 + f - 737):02d}'
    else:
        AS = [1, 2, 3, 4, 5, 6, 7, 8, 11, 12, 13, 14, 15]
        a = AS[0] if t < 25.3 else AS[min(len(AS) - 1, 1 + int(round((t - 25.3) * 30)))]
        n = f'tarpiniai/A_plate/A_{a:02d}'
    if n not in POSES:
        POSES[n] = INK(cv2.imread(D + n + ".png"))
    B = POSES[n]
    if k == 13:                                      # the Runway strut: the drawn Don out, the walking Don in
        im = BL.comp(LIVE[k], B, K13W.DON_OLD)
        if t >= 26.6:                                               # Flora grips the scissors (his Gemini drawing, hand area only)
            if 'grip' not in LIVE:
                al = cv2.GaussianBlur(np.load(D + 'gem_k13/flora_grip_mask.npy').astype(np.float32), (7, 7), 0)[..., None]
                LIVE['grip'] = (cv2.imread(D + 'gem_k13/flora_grip_reg.png').astype(np.float32), al)
            gk, al = LIVE['grip']; im = im.copy(); r = im[960:1600, 380:1020].astype(np.float32)
            im[960:1600, 380:1020] = (gk * al + r * (1 - al)).astype(np.uint8)
        im = K13W.over(DR.opened(im), t)                # our door first, the walking Don over it
    else:
        im = AC.apply(BL.comp(LIVE[k], B), k, t)
    if k == 12: im = DR.opened(im)                     # our door, open as the buyer left it
    if k == 13:                                                 # a walker behind the buyer
        pre = im; im = WV2.paste(im.copy(), t, plate, k)
        # 1 Jan: she showed through his white shirt; the buyer (suit closed and filled, shirt and face inside) goes back on top
        if 'bm13' not in LIVE: LIVE['bm13'] = {}
        m = DR.buyer_mask(pre).astype(np.uint8); m[1120:] = 0; m[:, 560:] = 0
        m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((31, 31), np.uint8)); m = DR._solid(m).astype(bool)
        im[m] = pre[m]
    return cv2.resize(LP.apply(PM.wide(im, k, t), k, t), (W, H), interpolation=cv2.INTER_AREA)


import sys as _s; _s.path.insert(0, D + 'agents/window'); import window_v2 as WV2
import rig as RG
import buyer_fix as BF
import door as DR, gdon as GD, gk06 as GK, gk02 as GK2, gk12 as GK12, gk04 as GK4, stage1 as S1, cuts2 as C2, block3 as B3, pam as PM, lips as LP, recover as RC, acting as AC, k13walk as K13W, scissors as SC, life as LF, flora_pick as FP
S1.k11 = lambda t: GD.over(S1.K11_BASE_SH.copy(), 11, t)   # k11: the flinch from the same take

K04_CLIP = True                                          # k04 (A): Flora's head from his first green take
PAM_WIDE = {3, 4, 5, 6, 7, 8, 9, 10, 11}
_PLATE = {}
def clean_plate(im, k):
    # before the stain is cut (9.8 s) the plate is clean, so the red patch on it later is the cut fabric
    if k not in _PLATE:
        f = im.astype(int); box = np.zeros(im.shape[:2], bool); box[1360:1520, 450:820] = True
        wh = ((f.min(2) > 168) & (f.max(2) - f.min(2) < 40) & box).astype(np.uint8)
        wh[1360:1400, 450:560] = 0                                     # Don's shirt, not the plate
        wh = cv2.morphologyEx(wh, cv2.MORPH_CLOSE, np.ones((15, 25), np.uint8))
        n, l, st, _ = cv2.connectedComponentsWithStats(wh)
        cand = [i for i in range(1, n) if st[i, 2] > 1.8 * st[i, 3] and st[i, 4] > 400]
        hull = np.zeros_like(wh)
        if cand:
            i = max(cand, key=lambda j: st[j, 4])
            cv2.fillConvexPoly(hull, cv2.convexHull(cv2.findNonZero((l == i).astype(np.uint8))), 1)
            hull = cv2.erode(hull, np.ones((9, 9), np.uint8))
        red = hull.astype(bool) & (f[..., 2] - f[..., 1] > 20) & (f[..., 2] - f[..., 0] > 20)
        _PLATE[k] = cv2.dilate(red.astype(np.uint8), np.ones((5, 5), np.uint8)) & hull
    m = _PLATE[k].astype(bool)
    if not m.any(): return im
    ring = cv2.dilate(_PLATE[k], np.ones((21, 21), np.uint8)).astype(bool) & ~m & (im.min(2) > 195)
    o = im.copy(); o[m] = np.median(im[ring], 0).astype(np.uint8) if ring.any() else (235, 238, 240); return o
def _frame_img(k, t, cache={}):
    if (k in (8, 9, 10, 11) and 13.8 <= t < 20.9) or (k in (1, 5, 6) and t < 11.0) or (k in (2, 3, 4, 7) and t < 13.8):
        im = (S1 if k >= 8 else C2 if k in (1, 5, 6) else B3).frame(k, t)
        if not SC._C: SC.setup(lambda kk, tt: (S1 if kk >= 8 else C2 if kk in (1, 5, 6) else B3).frame(kk, tt))
        if k == 4: im = C2.k04fix(im)                               # one mic, not two
        im = SC.apply(im, k, t)                                     # the blade shuts on every CHIK
        if k == 1 and t >= 3 / FPS - 1e-6:                          # k01: shut on the CHIK (frames 0-2), then the Gemini open blades
            if 'k01open' not in LIVE:
                al = cv2.GaussianBlur(np.load(D + 'gem_k01/mask.npy').astype(np.float32), (5, 5), 0)[..., None]
                LIVE['k01open'] = (cv2.imread(D + 'gem_k01/k01_open_reg.png').astype(np.float32), al)
            gk, al = LIVE['k01open']
            im = (gk * al + im * (1 - al)).astype(np.uint8)
        im = AC.apply(im, k, t)
        if K04_CLIP and k == 4: im = GK4.frame(im, t)            # k04 (A): only Flora's head from his first green take
        if k in PAM_WIDE: im = PM.wide(im, k, t)
        if k in (3, 4, 5) and t < 9.8: im = clean_plate(im, k)
        if k in WIDE_WIN: im = WV2.paste(im, t, plate, k)            # the street: walkers on one timeline (agents/window)
        if 2 <= k <= 11: im = DR.closed(im)
        im = GK4.lips(im, t) if (K04_CLIP and k == 4) else LP.apply(im, k, t)
        if not LF.BREATH:
            LF.CHIKS[:] = [0.0, 6.5, 9.8, 13.8, 18.6, 18.78]
            LF.plan(CUTS, T, LP.VIS or json.load(open(D + 'e06_visemes.json')), LF.CHIKS)
            if K04_CLIP: LF.BLINKS.pop((4, 'flora'), None)            # k04: her eyes are the take's
        im = LF.apply(im, k, t)                                     # blinks and breathing
        im = RG.apply(im, k, t)                                     # rig v1: the heads nod and sway (rig.py)
        if k in WAIST:
            x0, y0, cw = crop_for(k, t); ch = int(cw * 16 / 9)
            im = im[y0:y0 + ch, x0:x0 + cw]
        return cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA)
    if k == 18:
        return buyer_shot(t)
    if k in (12, 13):
        return live(k, t)
    if k == 14:
        return cv2.resize(PM.glance(t), (W, H), interpolation=cv2.INTER_AREA)
    if k == 15:                                                      # 1 Jan (no cold viewer read the button): from 28.25 she clutches her cardigan shut, eyes on the scissors (Gemini, one picture)
        if t >= 28.25:
            if 'clutch' not in cache: cache['clutch'] = cv2.imread(D + 'e06_k15_clutch_v1.png')
            return cv2.resize(cache['clutch'], (W, H), interpolation=cv2.INTER_AREA)
        return cv2.resize(PM.button(t), (W, H), interpolation=cv2.INTER_AREA)
    if k not in cache:
        cache[k] = cv2.imread(F[k] + ".png")
    im = cache[k]
    if k in PAM_WIDE: im = PM.wide(im, k, t)
    if k in (3, 4, 5) and t < 9.8: im = clean_plate(im, k)
    if k in WIDE_WIN: im = WV2.paste(im.copy(), t, plate, k)
    if 2 <= k <= 11: im = DR.closed(im)
    im = LP.apply(im, k, t)
    if k in WAIST:
        x0, y0, cw = crop_for(k, t); ch = int(cw * 16 / 9)
        im = im[y0:y0 + ch, x0:x0 + cw]
    return cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA)


# new framings inside the shot (his pick, 30 Dec): drawn at 1080, cropped, then scaled to the film size
PUNCH = {2: (360, 760, 640), 6: (240, 300, 840), 9: (80, 560, 720), 11: (0, 640, 720), 12: (120, 560, 760)}
# 31 Dec (his yes): framings that leave wall for the bubble on k02, k03, k13
PUNCH.update({2: (170, 385, 860)})   # 1 Jan: the FLOWERS sign out of frame (it was cut by the top edge)
PUNCH.update({9: (80, 640, 720)})   # 2 Jan (his word): camera 80 px lower so Flora's 'Cut the stems' bubble stays above the app's caption line (y 720)
#   # k03 (28,243,900), k13 (7,487,800) wait for his pick
def _frame_punch(k, t):
    global W, H
    if k not in PUNCH: return _frame_img(k, t)
    W0, H0 = W, H; W, H = 1080, 1920
    try: im = _frame_img(k, t)
    finally: W, H = W0, H0
    if k == 6: im = GK.frame(im, t)                       # k06: Flora cuts the stain out, from his green clip
    if k == 12: im = GK12.frame(im, t)                    # k12: Flora signs, Don rocks, from his green clip
    if k == 2:                                            # k02: Flora sighs on her line, from his green clip
        m, ref = GK2.oldmask(im); base = im; im = GK2.frame(base, ref, m, t)
        if 'ref' not in GK2._C: GK2._C['ref'] = GK2.frame(base, ref, m, 0.85 + 15 / 24)   # her lips shut (take frame 15)
        im = GK2.mouth(im, t, GK2._C['ref'])
    x0, y0, w = PUNCH[k]; h = int(w * 16 / 9)
    return cv2.resize(im[y0:y0 + h, x0:x0 + w], (W, H), interpolation=cv2.INTER_AREA)



import bubbles_e06 as BB
import plate_swap as PS
import don_faces_e06 as DFE
import disc_fix as DSC
def _frame_bb(k, t):
    im = PS.fix(_frame_punch(k, t), k, t)
    im = DFE.face(im, k, t, im.shape[1] / 1080)                    # 2 Jan (his pick A): Don's eyes and brows follow the beat (library faces)
    return BB.film(im, k, t)          # the bubbles go on last, on the film-size frame; 2 Jan: the plate becomes a cloth scrap


def video():
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-i", D + "e06_animatic_v16_raw.wav",
                          "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", "48000",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "160k", "-shortest", D + "e06_animatic_v16.mp4"], stdin=subprocess.PIPE)
    for f in range(round(TF * FPS)):
        p.stdin.write(film_frame(f).tobytes())
    p.stdin.close(); p.wait()


def segment(t0=13.8, t1=20.9):
    out = D + "e06_etapas1_v1.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-ss", str(t0), "-t", str(t1 - t0), "-i", D + "e06_animatic_v16_raw.wav",
                          "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", "48000",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "160k", "-shortest", out], stdin=subprocess.PIPE)
    for f in range(int(round(t0 * FPS)), int(round(t1 * FPS))):
        t = f / FPS
        i = max(j for j in range(len(CUTS)) if CUTS[j][0] <= t)
        p.stdin.write(frame_img(CUTS[i][1], t).tobytes())
    p.stdin.close(); p.wait()



# 1 Jan (his pick A): the loop's join (Pam's button -> CHIK -> the rose) was the film's biggest step (L1 68.9 vs 63.3).
# The last 4 drawings of k15 push in on her button hand, so the cut lands on a nearer picture. Nothing else changes.
SEAM_PUSH = (28.77, (400, 540), 0.0)   # 1 Jan: made L1 worse (71.2 vs 68.9), off; camera static      # from t, centre at 540, extra zoom reached on the last drawing
ROSE_IN_T = 10.6      # 2 Jan (his word, cold test 0/3 saw the rose go in): Flora tucks the counter rose into the hole
_RI = {}
def _key(nm, w, h):
    if (nm, w, h) not in _RI: _RI[(nm, w, h)] = cv2.resize(cv2.imread(D + nm), (w, h), interpolation=cv2.INTER_AREA)
    return _RI[(nm, w, h)].copy()

def frame_img(k, t):
    im = _frame_bb(k, t)
    if k == 6 and t >= 10.4:   # his Gemini keys: rose off the counter (10.4), Don's hand comes down (10.5), rose in the hole (10.6)
        nm = 'e06_k06_rose_in_v3.png' if t >= ROSE_IN_T else ('e06_k06_mid_b_v3.png' if t >= 10.5 else 'e06_k06_mid_a_v3.png')   # 2 Jan: keys with the Gemini cut hole
        return PS.fix(_key(nm, im.shape[1], im.shape[0]), 6, t)
    t0, (cx, cy), z = SEAM_PUSH
    if k != 15 or t < t0 - 1e-6: return im
    u = min(1.0, (t - t0 + 1.0 / FPS) / (T - t0)); u = u * u
    s = 1 + z * u; h, w = im.shape[:2]; f = w / 540.0
    M = np.float32([[s, 0, (1 - s) * cx * f], [0, s, (1 - s) * cy * f]])
    return cv2.warpAffine(im, M, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)


import sticker_find as SF
def film_frame(f):
    """film frame f: the old drawings before the insert, the insert, then the old drawings from k14 on"""
    if INS_F <= f < INS_F + INS_N:
        im = SF.insert((f - INS_F) / FPS)
        return im if W == 1080 else cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA)
    t = (f if f < INS_F else f - INS_N + SKIP_N) / FPS
    i = max(j for j in range(len(CUTS)) if CUTS[j][0] <= t)
    return frame_img(CUTS[i][1], t)


if __name__ == "__main__":
    _miss, _wrong = BB.coverage(LINES)                             # gate B0: no line without a bubble (or his dated word)
    if _miss or _wrong:
        print("GATE B0 FAIL: lines without a bubble", _miss, "text differs", _wrong); sys.exit(2)
    print("GATE B0 OK:", len(LINES), "lines,", len(BB.FILM), "bubbles,", len(BB.NO_BUBBLE), "without by his word")
    if "segment" in sys.argv:
        audio(); segment(); sys.exit()
    if "stills" in sys.argv:
        for t, k in [(1.5, 2), (5.0, 4), (7.5, 5), (10.2, 6), (11.5, 7), (15.0, 8)]:
            cv2.imwrite(D + f"v2_still_{k:02d}.jpg", frame_img(k, t))
    else:
        audio(); video()
        print('plate misses', len(PS.MISS), PS.MISS[:60])
