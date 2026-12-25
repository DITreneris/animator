"""Follow the Money: the hall's and the street's sounds, all SYNTHESISED (numpy, no recordings):
the Client's steps out of the hall, a city bed under the street and Zoe's shot, his steps to the poster, the handover
(the bag's handle creaks in the hidden hand, a little rustle as it lifts), Cain's heavier steps going away, the bag
set down at the kiosk. Steps and rustle are the series' own (cs_sfx, One Star). Times are from the shot starts
that ftm_insert_v1 passes in, so a change of shot length moves its sounds with it.
Tomas may record real steps, a handle and a bag; then they replace these by the same names."""
import os, sys
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "src"))
import cs_sfx as fx

SR = 48000
GAIN = 0.45          # the whole layer; at 1.0 the transients pulled the mix to -16.8 LUFS after loudnorm
_r = np.random.default_rng(23)


def _lp(x, k):
    return np.convolve(x, np.ones(k) / k, mode="same")


def _put(buf, a, t, g):
    s = max(0, int(round(t * SR))); e = min(len(buf), s + len(a))
    if s < len(buf):
        buf[s:e] += a[:e - s] * g


def steps(n, gap, g0, g1=None, tone=1.0):
    """n steps, gain sliding g0 -> g1 (going away); tone < 1 = heavier (a slower, lower step)."""
    g1 = g0 if g1 is None else g1
    out = np.zeros(int((n * gap + 0.3) * SR))
    for i in range(n):
        a = fx.step()
        if tone != 1.0:
            a = np.interp(np.arange(0, len(a) - 1, tone), np.arange(len(a)), a)
        g = (g0 + (g1 - g0) * i / max(1, n - 1)) * (0.85 + 0.15 * (i % 2))
        _put(out, a, i * gap + _r.uniform(-0.01, 0.01), g)
    return out


def steps_at(times, g0, g1=None, tone=1.0):
    """Steps on given times (s, from 0): the footfalls of a walk cycle (opt-in, Runway walks 25 Dec)."""
    g1 = g0 if g1 is None else g1
    out = np.zeros(int(((max(times) if times else 0) + 0.3) * SR))
    n = len(times)
    for i, t in enumerate(times):
        a = fx.step()
        if tone != 1.0:
            a = np.interp(np.arange(0, len(a) - 1, tone), np.arange(len(a)), a)
        g = (g0 + (g1 - g0) * i / max(1, n - 1)) * (0.85 + 0.15 * (i % 2))
        _put(out, a, t, g)
    return out


def city(dur):
    """A far city: low traffic rumble, a soft hiss, one car passing at the middle (a swell, a slight pitch fall)."""
    n = int(dur * SR); t = np.arange(n) / SR
    brown = np.cumsum(_r.normal(0, 1, n)); brown -= _lp(brown, 4800)
    rumble = _lp(brown, 40); rumble /= np.abs(rumble).max()
    hiss = _r.normal(0, 1, n); hiss = (hiss - _lp(hiss, 6)); hiss /= np.abs(hiss).max()
    tc = dur * 0.45
    swell = np.exp(-((t - tc) / 0.9) ** 2)
    car = _lp(_r.normal(0, 1, n), 12) * swell; car /= np.abs(car).max() + 1e-9
    bed = 0.55 * rumble * (0.85 + 0.15 * np.sin(2 * np.pi * 0.3 * t)) + 0.12 * hiss + 0.45 * car
    fade = np.minimum(1, np.minimum(t / 0.08, (dur - t) / 0.08))
    return bed * fade


def creak(d=0.28):
    """The bag's leather handle taken in a fist: a short creak (a buzzing narrow band that slows) and a grain."""
    n = int(d * SR); t = np.arange(n) / SR
    f = 380 - 160 * t / d
    buzz = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * (0.5 + 0.5 * np.sin(2 * np.pi * 31 * t))
    buzz = _lp(buzz, 5)
    return (0.6 * buzz + 0.4 * fx.rustle(d)[:n]) * np.hanning(n)


def set_down():
    """The bag put on the pavement: a soft heavy thump, the paper inside shifting."""
    n = int(0.25 * SR); t = np.arange(n) / SR
    thump = np.sin(2 * np.pi * 70 * t) * np.exp(-t / 0.035) + 0.4 * _lp(_r.normal(0, 1, n), 20) * np.exp(-t / 0.02)
    return thump + 0.35 * np.concatenate([np.zeros(int(0.04 * SR)), fx.rustle(0.21)])[:n]


def layer(N, starts):
    """starts: {shot file: start time in s} from the insert; returns the effects buffer (mono, 48 kHz)."""
    buf = np.zeros(N)
    S = lambda k: starts[k]
    # the hall: he walks out with the bag (2.0 s shot), steps on the hall floor, close then off
    n_hall = 4 if "hall_leave_len" not in starts else max(2, int((starts["hall_leave_len"] - 0.3) / 0.42) + 1)
    if "hall_steps" in starts:      # the Runway walk: steps on its own footfalls
        _put(buf, steps_at(starts["hall_steps"], 0.30, 0.18), S("hall/hall_1_client_leaves_picked.png"), 1.0)
    else:
        _put(buf, steps(n_hall, 0.42, 0.30, 0.18), S("hall/hall_1_client_leaves_picked.png") + 0.25, 1.0)
    # the street: the city from the first street shot to the end of Zoe's
    t0 = S("work/06a_client_walk_picked.png")
    t1 = starts.get("street_end") or (S("work/05_zoe_photo_picked.png") + 1.2)   # v2 passes where the street ends
    _put(buf, city(t1 - t0), t0, 0.2 * starts.get("city_gain", 1.0))   # v2: x2 (the street measured -31.9 LUFS)
    n_cl = 3 if "client_walk_len" not in starts else max(2, int((starts["client_walk_len"] - 0.2) / 0.45) + 1)
    if "client_steps" in starts:
        _put(buf, steps_at(starts["client_steps"], 0.30, 0.24), t0, 1.0)            # he goes away to the poster
    else:
        _put(buf, steps(n_cl, 0.45, 0.26, 0.30), t0 + 0.15, 1.0)                   # he comes to the poster
    _put(buf, creak(), S("work/03_handle_v2_grip.png") + 0.12, 0.30)              # the hand behind the poster takes it
    _put(buf, fx.rustle(0.35), S("work/03_handle_v2_picked.png") + 0.05, 0.10)    # the bag lifts away
    n_cn = 3 if "cain_walk_len" not in starts else max(2, int((starts["cain_walk_len"] - 0.25) / 0.5) + 1)
    if "cain_steps" in starts:                                                    # his Runway walk's footfalls
        _put(buf, steps_at(starts["cain_steps"], 0.30, 0.14, tone=0.8), S("work/04_walk_picked.jpg"), 1.0)
    else:
        _put(buf, steps(n_cn, 0.5, 0.30, 0.14, tone=0.8), S("work/04_walk_picked.jpg") + 0.1, 1.0)   # Cain goes, heavier
    if "work/04b_kiosk_picked.jpg" in starts:                                     # v1 only (v2 moved the kiosk out)
        _put(buf, set_down(), S("work/04b_kiosk_picked.jpg") + 0.08, 0.28)        # the bag on the pavement
    return buf * GAIN
