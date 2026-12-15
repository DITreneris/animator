"""Hoody character adapter. Run in its own process with a trusted source checkout.
All points in one untransformed scene plane. Apply the camera after resolving grips.
"""
from pathlib import Path
import math
import os
import sys
import types

HERE = Path(__file__).resolve().parent
def repo():
    choices = ([Path(os.environ["ANIMATOR_ROOT"])] if "ANIMATOR_ROOT" in os.environ else
               [HERE.parent / "animator", HERE.parent, HERE.parent.parent])
    for root in choices:
        if (root / "hoodyz/just-one-line/kp.py").is_file():
            return root.resolve()
    raise FileNotFoundError("Set ANIMATOR_ROOT to your trusted animator checkout.")

ROOT = repo()
sys.path.insert(0, str(ROOT / "hoodyz/just-one-line"))
if "fight" in sys.modules:
    raise RuntimeError("Run the starter in a fresh process. The old fight module replaces posing functions.")
import kp as P
K, A = P.K, P.A
for module, file in [(P, "just-one-line/kp.py"), (K, "perfect-date/kit.py"),
                     (P.C, "perfect-date/chars.py"), (A, "perfect-date/characters/myai.py")]:
    if Path(module.__file__).resolve() != ROOT / "hoodyz" / file:
        raise ImportError("Unexpected drawing module " + str(module.__file__))
W, H, FPS, HS, AS = K.W, K.H, K.FPS, P.HS, P.AS
# These three presets are normally registered by importing the whole fight.
EXTRA = {"dizzy": ("spiral", (None, None), "wobble"),
         "fury": ("open", ("angry", "angry"), "frown"),
         "ouch": ("shut", ("angry", "angry"), "o")}
for key, value in EXTRA.items():
    K.FACES.setdefault(key, value)
EXPRESSIONS = ("smug", "shock", "fury", "ouch", "dizzy", "beaten")

def hoody(c, x, y, expr="calm", *, seated=False, s=HS, gaze=None, blink=False, op=0., **kw):
    """Reuse the original bodies. Override only the head arguments for this call.
    y is ground or seat height. Returns the two shoulders and head. Draw arms separately.
    """
    if expr not in K.FACES:
        raise ValueError(f"Unknown preset {expr!r}. Select a tested face in K.FACES.")
    if not 0 <= op <= 1:
        raise ValueError("Mouth opening must be 0..1")
    def head(*args, **params):
        params.update(blink=blink, op=op)
        if gaze is not None:
            params["gaze"] = gaze
        K.hoodyz_head(*args, **params)
    body = P.hoody_seated if seated else P.hoody_standing
    # Bind a private kit view. The originals and other instances keep their defaults.
    kit = types.SimpleNamespace(hoodie=K.hoodie, hoodyz_head=head)
    draw = types.FunctionType(body.__code__, dict(body.__globals__, K=kit),
                              body.__name__, body.__defaults__, body.__closure__)
    return draw(c, x, y, expr, s=s, **kw)

def arm(c, shoulder, target, *, s=HS, pref=P.DOWN, hand="ball", angle=None):
    """Guard against the old IK shortening a sleeve or stopping short of its prop."""
    if hand not in ("ball","palm","point","grip"):
        raise ValueError("Use one of the source hand silhouettes")
    a, b = 118*s, 112*s
    r = math.dist(shoulder, target)
    low = math.sqrt(a*a+b*b-2*a*b*math.cos(P.AMIN))
    if not low <= r <= a+b-.5:
        raise ValueError(f"Repose Hoody. Distance {r:.2f} outside {low:.2f}..{a+b-.5:.2f}")
    return P.hoody_arm(c, shoulder, target, s, pref=pref, hand=hand, ang=angle)

def robot_reach(x, gy, q, target, *, s=AS, prefer=P.DOWN):
    """Upright robot in an unrotated plane. Solve both bends and verify actual hand.
    For rotation, walking or bob, transform the target to the resting plane first.
    """
    if q not in (-1, 1) or s <= 0:
        raise ValueError("q must be -1 or +1 and scale must be positive")
    tx, ty = P.ai_local(x, gy, s, target)
    dx, dy = q*tx - A.SHOULDER[0], ty - A.SHOULDER[1]
    co = (dx*dx + dy*dy - A.L1**2 - A.L2**2) / (2*A.L1*A.L2)
    if abs(co) > 1+1e-8:
        raise ValueError("Repose MY AI. Target outside arm span")
    candidates = []
    for sign in (-1, 1):
        a2 = sign*math.acos(min(1.,max(-1.,co)))
        a1 = math.atan2(dx,dy)-math.atan2(A.L2*math.sin(a2), A.L1 + A.L2*math.cos(a2))
        a1 = math.degrees(a1) % 360
        if a1 > 360-1e-6:
            a1 = 0.
        pose = (a1, math.degrees(a2))
        actual = A.hand_at(x, gy, s, q, pose)
        if math.dist(actual, target) < .001:
            candidates.append((A.arm_points(q, pose)[1], pose, actual))
    if not candidates:
        raise ValueError("Repose MY AI. Joint limits prevent contact")
    elbow = prefer([item[0] for item in candidates])
    return next((p, h) for e,p,h in candidates if e == elbow)

def center(hand, grip, theta=0., scale=1.):
    """World center from a solved hand and the grip offset in the prop's own space."""
    c,s = math.cos(theta)*scale, math.sin(theta)*scale
    x,y = grip
    return (hand[0]-x*c+y*s, hand[1]-x*s-y*c)

def transfer(giver, receiver, *, tolerance=2.):
    """Pass two (solved hand, local offset) pairs at unit size and zero rotation.
    For other poses use join_centers on the results of center() with angle and scale.
    """
    return join_centers(center(*giver), center(*receiver), tolerance=tolerance)

def join_centers(a,b,*,tolerance=2.):
    error = math.dist(a,b)
    if not math.isfinite(error) or error > tolerance:
        raise ValueError(f"Repose handoff. Grips disagree by {error:.2f} px")
    return tuple((x+y)/2 for x,y in zip(a,b))

class Props:
    """One instance per frame. Resolve and register a prop once, then paint its layers."""
    def __init__(self):
        self.items = {}
    def place(self, name, xy):
        if name in self.items:
            raise ValueError(f"Duplicate prop {name!r} in this frame")
        self.items[name] = xy
        return xy

def levels(wav, fps=FPS):
    """One control value per frame from a clean isolated take. No voice synthesis."""
    import numpy as np
    import soundfile as sf
    samples, sr = sf.read(str(wav), always_2d=True, dtype="float32")
    rms = []
    for i in range(math.ceil(len(samples)*fps/sr)):
        chunk = samples[i*sr//fps:(i+1)*sr//fps]
        rms.append(float(np.sqrt(np.mean(chunk*chunk))))
    if not rms:
        return []
    rms = np.array(rms)
    return np.clip((rms / max(.002,float(np.percentile(rms,95))) - .055) / .945,0,1).tolist()
