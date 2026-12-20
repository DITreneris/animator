"""Approved. (E16): the life layer for the animation segments (20 Dec, Tomas: "statiška labai scena"; his picks: the
camera drift, the people's life, the props' life; code first).

  drift(spec, sid, t, dur)   every shot: the camera pushes in ~5 % over its length (a slow ease), a little pan
  alive(t)                   a context: every person breathes (a 1.2 % rise of the body about the feet, each with its
                             own phase), Don blinks (his face shut for one drawing about every 1.7 s, never while his
                             eyes are already shut or in a set face); the Gemini cut-outs are laid inside the rig's
                             matrix, so they breathe with the body
  shake(sid, t)              3.7a: the machine shudders (its shudder lines flicker, the camera trembles 1-2 px)

Nothing here changes a board still: it only wraps the rig functions for one drawing and restores them.
"""
import contextlib
import math

DRIFT = 0.05               # the push over a shot's length
BREATH = 0.012             # the body's rise
PERIOD = 1.7               # s
BLINK_EVERY = 1.7          # s
SHUT = {"squint", "sleep", "asleep"}


SIGN = {}                  # sid -> +1 push in, -1 pull out, 0 none (chosen by the gates, choose_sign)


def drift(spec, sid, t, dur):
    if "cam" not in spec:
        return spec
    g = SIGN.get(sid, 1)
    u = min(1.0, max(0.0, t / max(dur, 1e-6)))
    e = u * u * (3 - 2 * u)
    x, y, z = spec["cam"]
    sp = dict(spec)
    sp["cam"] = (x + g * 3.0 / z * e, y, z * (1 + g * DRIFT * e))
    return sp


def choose_sign(sid, render_end):
    """a push that cuts a person or a sign at the end of the shot becomes a pull; if that cuts too, no drift.
    render_end(): the shot's last drawing with the current SIGN -> its gate faults"""
    for g in (1, -1, 0):
        SIGN[sid] = g
        if g == 0 or not render_end():
            return g


def drift_image(im, t, dur):
    """a locked key frame (K2): the same push on its pixels"""
    from PIL import Image
    u = min(1.0, max(0.0, t / max(dur, 1e-6)))
    e = u * u * (3 - 2 * u)
    f = 1 + DRIFT * e
    w, h = im.size
    cw, ch = w / f, h / f
    x0, y0 = (w - cw) / 2 + 1.5 * e, (h - ch) / 2
    return im.crop((x0, y0, x0 + cw, y0 + ch)).resize((w, h), Image.LANCZOS)


def _breathe(fn, phase, t, who, blink=False):
    def wrapped(k, x, feet, *a, **kw):
        c = k.c
        r = 1 + BREATH * 0.5 * (1 - math.cos(2 * math.pi * (t / PERIOD + phase)))
        c.save(); c.translate(x, feet); c.scale(1.0, r); c.translate(-x, -feet)
        try:
            if blink and who == "don":
                a = list(a)
                if len(a) >= 3 and isinstance(a[2], str) and a[2] not in SHUT:      # (s, pose, face, ...)
                    a[2] = "squint"
                elif "face" in kw and kw["face"] not in SHUT:
                    kw["face"] = "squint"
            return fn(k, x, feet, *a, **kw)
        finally:
            c.restore()
    return wrapped


@contextlib.contextmanager
def alive(t):
    import don_ps as dp
    import dh_cast as dc
    import client_ps as cp
    import pam_mf as pm
    import rv_props as pr
    blink = ((t + 0.8) % BLINK_EVERY) < 1.0 / 15     # never on a cut's first drawing at t 0
    patches = [(dp, "don", 0.0, "don"), (dc, "father", 0.31, "father"), (cp, "client", 0.62, "client"),
               (pm, "pam", 0.17, "pam"), (pr, "sofia_ceo", 0.45, "sofia")]
    keep = []
    for mod, name, ph, who in patches:
        fn = getattr(mod, name, None)
        if fn is None:
            continue
        keep.append((mod, name, fn))
        setattr(mod, name, _breathe(fn, ph, t, who, blink))
    try:
        yield
    finally:
        for mod, name, fn in keep:
            setattr(mod, name, fn)


def shake(spec, sid, t):
    if sid != "3.7a":
        return spec
    import rv_board4_act3 as A3
    sp = dict(spec)
    n = int(t * 15)
    x, y, z = sp["cam"]
    sp["cam"] = (x + ((n % 2) * 2 - 1) * 1.2 / z, y + ((n // 2) % 2 * 2 - 1) * 0.8 / z, z)
    draw = sp["draw"]

    def d(k):
        h = draw(k)
        if n % 2 == 0:
            A3.shudder(k)
        return h
    sp["draw"] = d
    return sp
