"""Vote for Her: Sofia's own frames, from her clip's rig (dj-jay/sofia-bug-in-my-sobriety/film), 1500x1950 with alpha.
  gag  000-139: the fan leaves her, the ponytail falls, she looks to Zoe (drawn once for the 4 s test, the tail added)
  song 000-039: on the studio's television, close: her own song, the mouths on its syllables (wom_vote_robot.N); SONG = the song's second at frame 0
  look 000-059: close, after the vote: Zoe pours for Dad, Sofia sees it (side-eye 304, then CONTEMPT 305, a slow blink)
  talk 000-079: in the wind, "Just a coffee. Like normal people." from voices_vote/lips.json, the line at frame AT
UPTIMEZ=<canon> BUG_WORK=<cache> python3 wom_vote_sofia.py <gag|talk> <out folder>"""
import os, sys, json, math, multiprocessing as mp
HOME_ = os.path.dirname(os.path.abspath(__file__)); WHAT_, OUT_ = sys.argv[1], os.path.abspath(sys.argv[2]); _d = os.path.join(HOME_, "../../../dj-jay/sofia-bug-in-my-sobriety/film"); sys.path.insert(0, _d); os.chdir(_d)
from stills3 import *                                                                          # its names are many: ours end in _
AT = 15; SEQ = json.load(open(HOME_ + "/voices_vote/lips.json"))["sofia_coffee"]; MOUTH_ = {"A": ("open", 8.5, 8, 0, 0, 0), "E": ("open", 9.5, 4.5, 0, 0, 0), "O": ("open", 6, 7, 0, 0, 0), "U": ("open", 4.5, 4.5, 0, 0, 0), "C": ("open", 8, 3.5, 0, 0, 0), "F": ("open", 8, 2.5, 0, 0, 0), "M": ("line", 8, 0, 0, 0, 0)}
import soundfile as _sf
if WHAT_ == "song":
    _s0 = float(os.environ["SONG"]); AT = 0; SEQ = [(a - _s0 - .05, b - _s0 - .05, c) for a, b, c in ((8.41, 8.50, "E"), (8.50, 8.69, "U"), (8.69, 8.87, "A"), (8.87, 8.95, "C"), (8.95, 9.10, "A"), (9.10, 9.19, "M"), (9.19, 9.64, "A"), (9.64, 9.76, "C"), (9.76, 9.95, "E"), (9.95, 10.04, "M"), (10.04, 10.20, "A"), (10.20, 10.27, "C"), (10.27, 10.40, "O"), (10.40, 10.49, "M"), (10.49, 10.55, "U"), (10.55, 10.70, "A"), (10.70, 10.92, "E"), (10.92, 11.01, "C"), (11.01, 11.60, "E"))]
_a, _r = _sf.read(HOME_ + "/voices_vote/sofia_coffee.wav")
def jaw_(f):
    if WHAT_ == "song": return 1.12 + .16 * math.sin(f * .9)
    i = f - AT; w = _a[max(0, int(i / 24 * _r)):max(0, int((i + 1) / 24 * _r))]; return .58 + .85 * min(1., float((w ** 2).mean() ** .5) / .16) if len(w) else 1.                     # the mouth opens with the voice, frame by frame
def ez(u): u = min(1, max(0, u)); return u * u * (3 - 2 * u)
def blow(f): return 1. + .055 * math.sin(f * 1.15) + .03 * math.sin(f * 2.3 + 1), (3 + 1.6 * math.sin(f * 1.15 - .9), -4 + 1.4 * math.sin(f * 1.7))
def wind(f):
    if WHAT_ != "gag" or f < 30: return blow(f)
    u = (f - 30) / 13.
    if u < 1: return 1 - u ** 1.7 * 1.10, (3 - 8 * math.sin(u * math.pi), -4 + 9 * u)
    v = (f - 43) / 24.; return -.10 * math.cos(v * 9) * math.exp(-3.2 * v), (-3 * math.cos(v * 9) * math.exp(-3 * v), 3 * math.exp(-4 * v))
def face(f): return (311, 0.) if f < 27 else (304, -.95 * ez((f - 27) / 4)) if f < 40 else (308, -.95) if f < 62 else (314, -.95)
def one(f):
    w, lag = wind(f)
    if WHAT_ in ("talk", "song"): c_ = next((c for a, b, c in SEQ if a <= (f - AT) / 24 < b), None); l = 0.; P = dict(SF.FACES[311]); m_ = MOUTH_.get(c_); P = dict(P, mouth=(m_[0], m_[1], m_[2] * jaw_(f)) + m_[3:]) if c_ else P; P = dict(P, mouth=MOUTH_["M"]) if WHAT_ == "talk" and not c_ and f >= AT else P; P = dict(P, lids=(.95, .95)) if f in (6, 7, 44, 45) else P
    elif WHAT_ == "look":
        u = ez((f - 9) / 13); l = -1. + 1.12 * u - .12 * ez((f - 24) / 6); A_, B_ = SF.FACES[304], SF.FACES[305]; mix = lambda a, b, t: tuple(mix(x, y, t) if isinstance(x, tuple) else x + (y - x) * t for x, y in zip(a, b))      # the head comes round to us in one go, the eyes first, a brow goes up at the end
        P = dict(A_ if f < 16 else B_); e = ez((f - 7) / 8); P["look"] = (-1.2 * (1 - e), .1); P["lids"] = mix(A_["lids"], (.42, .56), u); P["brows"] = mix(A_["brows"], mix(B_["brows"], ((-30, -29, 6), (-13, -14, 0)), ez((f - 23) / 5)), ez((f - 15) / 6)); P = dict(P, lids=(.95, .95)) if f in (14, 15) else P
        v = max(0, f - 13); w = -.10 + (.30 * math.sin(v * .42) * math.exp(-v / 9.) if v else 0); lag = (-7 * math.sin(v * .42) * math.exp(-v / 9.), 0)
    else:
        n, l = face(f); P = dict(SF.FACES[n]); P = dict(P, lids=(.95, .95) if f in (85, 86) else (.5, .5)) if 84 <= f < 88 else P; P = dict(P, look=(0, .1)) if n == 304 else P
    q = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1500, 1950); k = Ctx(cairo.Context(q), 0); g = (l, -.1 if l == 0 else 0); sofia(k, 620, 1890, 4.6, P, (g, g), "W1_rest", wind=w, lag=lag); q.write_to_png("%s/%03d.png" % (OUT_, f))
if __name__ == "__main__":
    os.makedirs(OUT_, exist_ok=True)
    with mp.get_context("fork").Pool(4) as p: p.map(one, range({"gag": 140, "talk": 80, "song": 40, "look": 60}[WHAT_]))
