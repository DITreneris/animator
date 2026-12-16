"""Timing curves in shot coordinates. These are cue examples, not mandatory timing."""
from math import sin, tau
from .core import stage
from .ink import smooth, ramp

# Frame counts at 30 fps. Every view is also addressable on its own.
REEL = [
    ("kiosk", 21), ("bagel_sale", 39), ("cafe_sale", 15),
    ("cafe", 69), ("club_door", 54), ("club_room", 21), ("booth", 42),
    ("club_sale", 15), ("game", 66), ("cell", 36), ("curb", 42),
    ("convertible", 60)
]


def glide(t, lo, hi, push=.16):
    """Finite initial push followed by constant sliding friction."""
    t = ramp(t, lo, hi)
    if t < push:
        return t*t/push
    return 1-(1-t)**2/(1-push)


def cue(view, t):
    """Return control values at normalized time. No incremental state or RNG."""
    s = lambda a, b: smooth(t, a, b)
    if view == "cafe":
        return dict(panel=s(.10,.82), lunch=1)
    if view == "broadcast":
        return dict(fry_height=s(.16,.42)-s(.68,.93))
    if view == "bagel_sale":
        return dict(contract=1, unroll=s(.05,.70))
    if view in ("cafe_sale", "club_sale"):
        return dict(contract=1, unroll=1)
    if view == "club_door":
        return dict(release=s(.05,.62), door=s(.3,.91))
    if view == "booth":
        return dict(interview=1, print_mark=1, lift=s(.12,.53), drop=ramp(t,.65,.82))
    if view == "game":
        return dict(stake=1, play=1, blue=glide(t,.06,.36), purple=glide(t,.50,.84))
    if view == "cell":
        return dict(slide=1-s(.01,.56))
    if view == "curb":
        return dict(leave=ramp(t,.16,.94)**2)
    if view == "convertible":
        return dict(coffee=1, distance=t, steer=.5+.12*sin(t*tau))
    return {}


def sequence(shots=REEL):
    for view, duration in shots:
        for i in range(duration):
            yield view, i/max(1, duration-1)


def frame_at(name, t, project=None, overrides=None):
    return stage(name, project=project, **{**cue(name,t), **(overrides or {})})
