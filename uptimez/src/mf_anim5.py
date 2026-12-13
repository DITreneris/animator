"""ANIMATION v5 of "Mandatory Fun" (Tomas 11 Dec, his OK/FAIL on the cuffed hands, then "TAIP, VISAME FILME"):
v4 (mf_anim4.py, unchanged) with every person's hands on the canon (mf_canon, mandatory-fun/mf-hand-jobs-v1.md) and the
cuffs as the canon's row cuffed_wrist on the rigs' own wrists (mf_cuffs; mf_sb.CUFF_CANON, mf_yank.CUFF_CANON).
Module protocol for engine_v / engine_hd: PANELS, DURATION, RAW_T, shake (mf_anim4's)."""
import mf_canon
import mf_sb
import mf_yank
import mf_anim4 as _v4

mf_canon.enable()
mf_canon.enable_batch2()
mf_sb.CUFF_CANON[0] = True
mf_yank.CUFF_CANON[0] = True

V = "v5"
RAW_T = 0.0


def _fwd(fn):
    def g(k, t, tl):
        _v4.RAW_T = RAW_T                                      # engine_v sets this module's RAW_T; v4's cameras read theirs
        mf_canon.new_frame()
        return fn(k, t, tl)
    g.__name__ = fn.__name__
    return g


PANELS = [(t0, t1, _fwd(fn)) for t0, t1, fn in _v4.PANELS]
DURATION = _v4.DURATION
NAMES = _v4.NAMES
shake = _v4.shake
for _n in dir(_v4):
    if _n in ("overlay",):
        globals()[_n] = getattr(_v4, _n)


def __getattr__(name):
    return getattr(_v4, name)
