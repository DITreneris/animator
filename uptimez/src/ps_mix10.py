"""PICK A SIDE v10: the sound of ps_cut10's film. The v9 sounds of a shot that stayed are kept (taken from its own map); the new shots get theirs
here. Rules: no sound for something not seen; a heel is one sound (violation, defiance, defection); the music goes out before he opens his eyes.
  build(path) after the film's install; ps_mix.py stays v9's"""
import numpy as np, soundfile as sf
import of_sound as osd, sound_ob_music as obm, sound_bc_mix as bm_, ps_film as pf, ps_mix as pm, ps_cut10 as C
SR = osd.SR; tone = pm.tone
KEEP = ("1.4", "2.1b", "2.1c", "2.2", "2.3", "2.6", "2.7", "2.9", "2.9b", "3.3", "3.4", "4.1", "4.3", "5.2")


def olds():
    """{shot: [(array, seconds into the shot, gain)]} of the v9 cut"""
    S, D, TM, TA = pf.OLD10; new = ({n: v for n, v in pf.SCENES.items()}, dict(pf.DUR), dict(pf.TIMING), dict(pf.TAKE_AT)); out = {}
    pf.SCENES.update(S); pf.DUR.update(D); pf.TIMING.update(TM); pf.TAKE_AT.update(TA)
    try:
        sc, sh, _ = pm.starts_all(); L = [(a, sc[n] + t, g) for n in (2, 3, 4, 5) for a, t, g in pm.effects(n)] + list(pm.foley_map(sh)); order = sorted(sh.items(), key=lambda q: q[1])
        for a, t, g in L:
            sid = [s for s, v in order if v <= t + 1e-6][-1]; out.setdefault(sid, []).append((a, t - sh[sid], g))
    finally:
        pf.SCENES.update(new[0]); pf.DUR.update(new[1]); pf.TIMING.update(new[2]); pf.TAKE_AT.update(new[3])
    return out


def heel(g=1.0):
    """a stiletto on the floor: the tick, a small wooden body, a short room"""
    t = osd.t_(.16); a = osd.hp(osd.noise(.16), 2) * np.exp(-t * 260) * .9 + np.sin(2 * np.pi * 1850 * t) * np.exp(-t * 95) * .5 + np.sin(2 * np.pi * 420 * t) * np.exp(-t * 48) * .55; return a * g


def slurp():
    t = osd.t_(.34); a = osd.lp(osd.hp(osd.noise(.34), 5), 3) * np.sin(np.pi * t / .34) ** 1.5; return a * (.55 + .45 * np.sin(2 * np.pi * (16 + 26 * t) * t))


def alarm():
    return np.concatenate([tone(880, 880, .11, 10), np.zeros(int(.02 * SR)), tone(660, 660, .13, 10)])


def peel(d, seed=5):
    """packing tape coming off: hundreds of tiny tears a second (stick, slip), faster and brighter as it goes, a snap at its end. Synthesised, not a recording"""
    r = np.random.default_rng(seed); n = int(d * SR); x = np.zeros(n + SR // 20); t = 0.0
    while t < d:
        u = t / d; i = int(t * SR); m = int(SR * r.uniform(.0012, .0035)); q = r.standard_normal(m) * np.exp(-np.arange(m) / (m * .3)); x[i:i + m] += q * r.uniform(.35, 1.0) * (.55 + .45 * u) * (1 if r.random() > .10 else 1.9); t += r.exponential(1 / (190 + 420 * u)) + .0006
    x = osd.hp(x, 2)[:n]; k = osd.t_(d); x = x * np.minimum(1, k / .02) + .16 * osd.hp(osd.noise(d), 3)[:n] * (.4 + .6 * k / d); e = int(.018 * SR); x[-e:] += 2.2 * r.standard_normal(e) * np.exp(-np.arange(e) / (e * .25)); return x / (np.abs(x).max() + 1e-9)


SOFT = 10 ** (-6.5 / 20)                                     # v12: wheels, servo, squeaks, alarms that much down
SHIFT = {"2.9": lambda t, d: t + .40, "4.3": lambda t, d: t - .28 if d < .2 else t}      # a kept sound follows its picture's new time


def rip(d):
    n = osd.t_(d); a = osd.hp(osd.noise(d), 3) * (.62 + .38 * np.sin(2 * np.pi * 34 * n)); return (a + .22 * tone(2100, 1700, d, 1.2)) * np.minimum(1, n / .03) * np.minimum(1, (d - n) / .05)


def squeak(d=.12):
    return tone(1800, 2500, d, 6) * (1 + .3 * np.sin(2 * np.pi * 40 * osd.t_(d)))


def wheel(d):
    n = osd.t_(d); return osd.lp(osd.noise(d), 7) * np.sin(np.pi * n / d) ** .7 * (1 + .5 * np.sin(2 * np.pi * 21 * n))


def new(sh):
    o = []; put = lambda sid, t, a, g: o.append((a, sh[sid] + t, g)); swish = lambda d: osd.hp(osd.noise(d), 3) * np.sin(np.pi * osd.t_(d) / d) ** 2; thud = osd.slam()
    put("1.4", 2.27, wheel(.32), .30)                         # v18: his roll comes in over the floor
    put("2.1T", .10, peel(1.38), .30); put("2.1T", .88, heel(.5), .30); put("2.1T", .92, heel(.4), .25)
    tap = osd.lp(osd.noise(.07), 5) * np.exp(-osd.t_(.07) * 60)
    for q in C.TAPS_13:
        put("1.3", q + .13, tap, .30)
    put("2.5N", .08, swish(.14), .14); put("2.5N", 1.98, slurp(), .42)
    for sid, g in (("2.8K", .62), ("2.9K", .85), ("5.5S", .75)):
        for i, t in enumerate(C.CLICK[sid]):
            put(sid, t, heel(1 + .15 * i), g)
    put("2.10R", 0, wheel(.45), .35 * SOFT); put("2.10R", .38, squeak(), .10 * SOFT)
    put("3.1R", .05, tone(300, 900, .26, 2.5) * (1 + .4 * np.sin(2 * np.pi * 60 * osd.t_(.26))), .14 * SOFT); put("3.1R", .50, thud[:int(.25 * SR)] * .5, .30)
    c = osd.t_(.06); shut = osd.hp(osd.noise(.06), 2) * np.exp(-c * 70); put("3.2P", C.FLASH_P, shut, .75); put("3.2P", C.FLASH_P + .06, shut, .5); put("3.2P", C.FLASH_P, tone(1800, 600, .25, 9) * .5, .14)
    put("3.5L", 0, swish(.26), .20); put("3.5L", C.HEART_L, tone(900, 1500, .10, 22), .15)
    put("4.2D", .37, swish(.32), .09); put("4.4D", .10, swish(.28), .09); put("4.4E", .02, swish(.28), .08); put("4.4E", .95, swish(.24), .24)
    for q in (.10, .30):                                      # v19: his two steps up to the glass, from outside
        put("5.1", q, osd.lp(thud[:int(.12 * SR)], 8) * .5, .22)
    put("5.1", C.SLIDE_51[0], swish(.28), .22); put("5.1", C.SLIDE_51[1], thud[:int(.15 * SR)] * .3, .20)      # v17: the glass slides; no knock, and no phone at an empty door in 3.6
    put("5.3G", .06, alarm(), .20 * SOFT); put("5.3G", 1.50, swish(.30), .14); put("5.3G", 1.90, tone(2100, 2100, .25, 9) + .5 * tone(3150, 3150, .25, 12), .16); put("5.3G", 2.40, tone(520, 1500, .06, 30), .16); put("5.3G", 2.50, bm_.chime([1319, 1568], gap=.08, d=.4), .11)
    put("5.3c", .45, osd.hp(osd.noise(.12), 2) * np.sin(np.pi * osd.t_(.12) / .12), .18)
    put("5.4C", 1.03, alarm(), .26 * SOFT); put("5.4C", 1.08, wheel(.22), .30 * SOFT); put("5.4C", 2.98, thud[:int(.2 * SR)] * .3, .22)
    put("5.6", .18, bm_.buzz_phone(.5), .30 * SOFT); put("5.7A", 0, bm_.buzz_phone(.28), .38 * SOFT); put("5.7A", C.TAP_A, tone(1700, 1700, .05, 40), .22); put("5.7A", C.TAP_A + .07, bm_.chime([1047, 1319, 1760], gap=.07, d=.5), .16)
    b0, b1 = C.E["back"]; r0, r1 = C.E["reel"]; a0, a1 = C.E["away"]; put("6.1E", .35, wheel(1.1), .26 * SOFT); put("6.1E", b0, wheel(b1 - b0), .34 * SOFT)
    put("6.1E", r0, peel(r1 - r0, 9), .46); put("6.1E", a0, wheel(a1 - a0), .30 * SOFT)          # its claw out, his hand out: nothing sounds; the tape; nothing again; then it leaves
    return o


def blinds(sh, total):
    """the opening's bus of ps_mix.opener; the end is the blind's way up alone"""
    import ps_blind_sfx as bs, ps_film_end as fe
    D = dict(pf.DUR); sc = {6: 0}; VL = list(pm.VID_LEN); pm.VID_LEN[:] = []
    s2 = dict(sh); s2["6.2"] = sh["6.2u"] - C.ALIAS["6.2u"][1]; pf.DUR["6.2"] = 1.4
    try:
        L = pm.opener(sc, s2)
    finally:
        pf.DUR.clear(); pf.DUR.update(D); pm.VID_LEN[:] = VL
    return [q for q in L if q[1] < sh["1.4"] or q[1] >= sh["6.2u"] - .03]


def build(path):
    osd.rng = np.random.default_rng(14); pm.VID_LEN[:] = []; sc, sh, total = pm.starts_all(); L = int((total + .05) * SR); voice, efx = np.zeros(L), np.zeros(L); rep = []
    sids = [s for n in (1, 2, 3, 4, 5, 6) for s in pf.SCENES[n]]; on = []
    for sid in sids:
        for tk, at in zip(pf.TIMING[sid]["takes"], pf.TAKE_AT[sid]):
            a, sr = pf._take(tk)
            if sr != SR:
                from scipy.signal import resample_poly
                a = resample_poly(a, SR, sr)
            osd.put(voice, a, sh[sid] + at, 10 ** ((pm.VOICE_RMS - pm.speech_rms(a)) / 20)); on.append((sh[sid] + at, sh[sid] + at + len(a) / SR, tk))
    fx_ = [(a, sh[s] + SHIFT.get(s, lambda t, d: t)(t, len(a) / SR), g * (SOFT if s == "2.9" else 1)) for s, v in olds().items() if s in KEEP for a, t, g in v if t < pf.DUR[s] - .02]
    for a, T, g in fx_ + new(sh):
        d = len(a) / SR; hit = [o for o, _, _ in on if T - .02 <= o < T + d]
        if hit and d < .3:
            T = hit[0] - d - .03
        osd.put(efx, a, T, g)
    ob = np.zeros(L)
    for a, t0, g in blinds(sh, total):
        osd.put(ob, a, t0, g)
    pk = np.abs(ob).max() + 1e-9; ob = np.tanh(pm.OB_DRIVE * ob / pk) / np.tanh(pm.OB_DRIVE); vr = pm.rms_db(voice[np.abs(voice) > 1e-4]); ob *= 10 ** ((vr + pm.OB_OVER - pm.rms_db(ob[int(.4 * SR):int(pf.DUR["1.1"] * SR)])) / 20)
    cl = osd.t_(sc[5] - sc[4]); osd.put(efx, osd.lp(osd.noise(sc[5] - sc[4]), 40) * .5 * np.minimum(1, cl / .15) * np.minimum(1, (sc[5] - sc[4] - cl) / .1), sc[4], .05)
    t_in, out = sh["1.2a"] + pm.CRASH_AT, sh["6.1E"] + 1.85; span = out - t_in; nb = max(8, int(round(span / 2.96))); b0, b1, bar = obm.bed(nb * (span / nb) + 3, nb + 1, "A"); i0 = int(t_in * SR); bm = np.zeros(L); n_ = min(L - i0, len(b0)); bm[i0:i0 + n_] = (b0[:n_] + b1[:n_]) / 2
    env = np.ones(L)

    def off(a, b, d=.12):
        i, j, q = int(max(0, a) * SR), int(min(total + .05, b) * SR), int(d * SR); env[i:j] = 0; p = max(0, i - q); env[p:i] = np.minimum(env[p:i], np.linspace(1, 0, i - p)); env[j:j + q] = np.minimum(env[j:j + q], np.linspace(0, 1, len(env[j:j + q])))
    off(0, t_in, .01); off(sc[4], sc[5], .08); off(out, total + .1, .35); off(sh["2.10R"] + .47, sh["2.10R"] + 1.30); off(sh["2.9K"] + .22, sh["2.9K"] + .80, .06); off(sh["5.5S"] + .22, sh["5.5S"] + 1.25, .10); off(sh["5.4C"] + .95, sh["5.4C"] + 1.25, .04)
    from scipy.ndimage import maximum_filter1d, minimum_filter1d
    va = osd.lp(np.abs(voice), int(.03 * SR)); act = np.clip(va / (np.percentile(va[va > 1e-4], 50) + 1e-9), 0, 1); k = int(.25 * SR); act = maximum_filter1d(act, size=k, origin=-(k // 2) + 1); env = env * (1 - (1 - 10 ** (-pm.DUCK / 20)) * osd.lp(act, int(.08 * SR)))
    bed = bm * env * 10 ** ((vr - pm.BED_UNDER - pm.rms_db(bm[np.abs(bm) > 1e-5])) / 20); room = osd.room(L / SR + .01)[:L] * .012; pre = np.maximum(act, np.roll(act, -int(.12 * SR))); dk = 1 - (1 - 10 ** (-pm.FX_DUCK / 20)) * osd.lp(pre, int(.04 * SR))
    mix = voice + efx * dk + ob + bed + room; x = mix / (np.abs(mix).max() + 1e-9) * .5; g, ceil = 1.0, 10 ** (-4 / 20)
    for _ in range(10):
        y = x * g; need = minimum_filter1d(np.minimum(1.0, ceil / (np.abs(y) + 1e-9)), size=int(.004 * SR) * 2 + 1); need = np.minimum(need, osd.lp(need, int(.05 * SR))); y = y * need; sf.write(path, y.astype(np.float32), SR); I, P = osd.levels(path)
        if abs(I + 15) < .2 and P <= -2:
            break
        g *= 10 ** ((-15 - I) / 20)
    print("mix %.1f LUFS, peak %.1f dB, %.2f s, bar %.2f" % (I, P, total, bar)); return sh, on, total
