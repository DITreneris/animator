"""Don on any TV, singing *Bugs, Baby* word for word: his own mouths (animator bugs-baby/film/lips.py) on the band clip, his bounce put on the song's beat.
  rgba, dy = don(ts, tb)  tb = seconds from a beat of the kick; ts = the second of the song's 28 s cut; 1920x1080 see-through, dy = how far the whole of him has dropped
Needs BUGS_FILM=<bugs-baby/film> with mz/0001-0108.png made from the take don_mirror_sing (the same file as its Don_Mirror_Zoom, md5 e05d7a5c)."""
import os, sys, numpy as np
FILM = os.environ.get("BUGS_FILM", "/tmp/mt/bb/uptimez/season-2/episodes/inserts/bugs-baby/film"); os.environ.setdefault("ANIMATOR", os.path.abspath(FILM + "/../../../../../.."))
import rap, gags, vale_taps
sys.path.insert(0, FILM); import lips; sys.path.remove(FILM)
B = 60 / 94
# one bounce of the clip, from low to low: drawings 31 (low) .. 36 (high) .. 42 (low)
LOW, HIGH = 31, 36
_m, _p = {}, {}


def mouth(ts): return lips.idx(int(np.clip(round(ts * lips.FPS), 0, 703)))


def pose(ts):
    """low exactly on the beat, up in between; drawn on every second picture of 30"""
    p = (ts / B + 1e-4) % 1; f = 31 if p < .16 else 33 if p < .30 else 35 if p < .42 else 36 if p < .72 else 39 if p < .88 else 41
    return f, {31: 16, 33: 9, 35: 2, 36: 0, 39: 5, 41: 12}[f]


def don(ts, tb=None):
    f, dy = pose(ts if tb is None else tb); k = mouth(ts)
    if (f, k) not in _m:
        a = rap._take("rap_band").f[f][..., ::-1].astype(np.float32)
        if f not in _p: _p[f] = lips.lenses(a, (1020, 250, 1290, 560), 38); assert _p[f], "no glasses in %d" % f
        o = lips.relip(a, _p[f], k).clip(0, 255).astype(np.uint8)[..., ::-1]; q = vale_taps.key(o.copy()); x0, x1 = rap.COL["DON"]; q[:, :x0] = 0; q[:, x1:] = 0; _m[f, k] = q
    return _m[f, k], dy
