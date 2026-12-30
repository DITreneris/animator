"""FtM v7 sounds for the movement added on 27 Dec, all SYNTHESISED like ftm_street_sfx_v1 (no recordings): the
handshake, the bag pushed and gripped, the chair as the Client rises, his steps out of the office, the bills riffled
in Father's hands and set down, the wine rocking in the glass, Father's sip. Tomas may record real ones; then they
replace these by the same names."""
import numpy as np
import ftm_street_sfx_v1 as SX
fx = SX.fx
SR = 48000
_r = np.random.default_rng(71)
_lp = SX._lp


def slap():
    n = int(0.12 * SR); t = np.arange(n) / SR
    crack = (_r.normal(0, 1, n) - _lp(_r.normal(0, 1, n), 8)) * np.exp(-t / 0.012)
    body = np.sin(2 * np.pi * 180 * t) * np.exp(-t / 0.03)
    return 0.7 * crack + 0.5 * body


def push():
    return fx.rustle(0.30) * np.hanning(int(0.30 * SR))[:len(fx.rustle(0.30))] * 1.2


def chair():
    n = int(0.45 * SR); t = np.arange(n) / SR
    f = 210 - 70 * t / 0.45
    buzz = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * (0.5 + 0.5 * np.sin(2 * np.pi * 23 * t))
    return _lp(buzz, 7) * np.hanning(n) * 0.6


def riffle(d):
    out = np.zeros(int((d + 0.1) * SR)); t = 0.0
    while t < d:
        k = int(0.025 * SR); tick = (_r.normal(0, 1, k) - _lp(_r.normal(0, 1, k), 4)) * np.exp(-np.arange(k) / SR / 0.006)
        SX._put(out, tick, t, 0.5 + 0.3 * _r.random()); t += 0.045 + 0.02 * _r.random()
    return out


def tap():
    n = int(0.15 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 110 * t) * np.exp(-t / 0.025) + 0.3 * _lp(_r.normal(0, 1, n), 10) * np.exp(-t / 0.015))


def slosh(d):
    n = int(d * SR); t = np.arange(n) / SR
    s = _lp(_lp(_r.normal(0, 1, n), 30), 30)
    s /= np.abs(s).max() + 1e-9
    env = np.abs(np.sin(2 * np.pi * t / 0.45)) * np.exp(-t / 0.5)
    return s * env * 0.6


def sip():
    n = int(0.35 * SR); t = np.arange(n) / SR
    air = _r.normal(0, 1, n)
    band = _lp(air, 3) - _lp(air, 14)
    return band * np.hanning(n) * (0.6 + 0.4 * np.sin(2 * np.pi * 9 * t)) * 0.7


GAINS = dict(slap=0.55, push=0.45, grab=0.17, chair=0.40, step=0.62, riffle=0.30, tap=0.20, slosh=1.6, sip=0.70)   # 27 Dec: set from the per-effect measure (each ~6 dB over the mix under it)


def layer(N, events):
    buf = np.zeros(N)
    for t, k, a in events:
        snd = {"slap": slap, "push": push, "grab": SX.creak, "chair": chair, "tap": tap, "sip": sip,
               "step": lambda: fx.step()}.get(k)
        if k == "riffle":
            x = riffle(a)
        elif k == "slosh":
            x = slosh(a)
        else:
            x = snd()
        SX._put(buf, x, t, GAINS[k])
    return buf * SX.GAIN
