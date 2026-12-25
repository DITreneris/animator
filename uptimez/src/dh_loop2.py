"""DADDY'S HOME loop 2 in the canon office (plan ../daddys-home/daddys-home-loop2-office-plan-v1.md, step 2): the film's own shots
(dh_anim2/3/6/7/8_v8: their acting and timing) in dh_office2's room, the way dh_loop1 did it: everyone round the throne keeps his
place relative to it, Pam sits behind her desk, the robot at its station, the guard at the machine's right side.
  frame(sid, i, hi) -> (surface, box, cam)      python3 dh_loop2.py OUT [sid ...] -> stills at 1080"""
import os
import sys

import cairo

import dh_loop1 as L                                        # installs the Gemini hands, the faces, the mouths of Mom
import bp_set as bs
import canon_hands  # noqa: F401
import dh_anim2_v8 as A2
import dh_anim3_v8 as A3
import dh_anim6_v8 as A6
import dh_anim7_v8 as A7
import dh_anim8_v8 as A8
import dh_don_faces2 as DF2
import dh_gem_hands2 as GH2
import dh_holds2 as H2
import dh_enter2 as EN
import dh_mom2 as M2
import dh_talk2 as TK2
import dh_move2 as MV2
import dh_fix2 as FX2
import dh_back2 as BK
import dh_act2 as AC
import dh_cut2 as CT
import dh_cam2 as CM
import dh_press2 as PR
import dh_office2 as O2
import dh_cast as dc
import dh_props as dp
import dh_scenes as ds
import hands_ps as hp
import kit
import pt_room as R
from kit import Ctx

GH, DF, MF, MH, E = L.GH, L.DF, L.MF, L.MH, L.E
SETUP = {}
SIDE = {"2.2": 26, "1.2": 8, "1.3b": 8, "1.3b'": 26, "11.2": 26}      # he stands this much right of the throne's middle: his head was over the price
FATHER = {q: -24 for q in ("10.2", "10.4a", "10.4a'", "11.1", "9.5''")}  # Father a step left: his head was over the price too
for _n, _s in {"A": "2.3a 2.3b 2.5 2.5' 10.3 9.4", "W": "2.2 1.2 1.3b 1.3b' 11.2", "V": "4.1 4.1' 4.2 4.3", "R": "9.5 9.5' 10.5a 10.6a 10.6c", "B": "2.1 1.3 8.4a 8.4c", "C": "2.4 3.4", "D": "3.1 3.2", "F": "8.2' 8.2'' 8.2''' 8.3",
               "G": "8.4b 9.1r", "H": "9.1 9.1b 9.2 9.2'", "I": "9.3 9.4'", "N": "11.3", "P": "11.4", "Q": "1.1", "S": "3.5", "K": "10.2 10.4a 10.4a' 11.1 9.5''", "L": "9.6 9.6' 10.4b", "M": "10.5b 10.6b 10.6d"}.items():
    for _q in _s.split():
        SETUP[_q] = _n
MODS = {"1": A2, "2": A2, "3": A3, "4": A3, "8": A6, "9": A7, "10": A8, "11": A8}
DY = -330
TH = O2.DO.THRONE[0]
SOF = 56                                                    # Sofia beside the shredder, not on it (audit, 23 Dec: her feet were over its lid)
OFF = {"2.1": (SOF, DY), "1.3": (SOF, DY), "1.1": (SOF, DY), "3.5": (-196, DY), "8.4a": (SOF - 62, DY), "8.4c": (SOF - 62, DY)}       # sid -> (dx, dy); the rest ride with the throne (452 -> 430)
OFF.update({q: (-13, -342) for q in ("9.1", "9.1b", "9.2", "9.2'")}); OFF.update({q: (146, DY) for q in ("9.6", "9.6'", "10.4b")})
OFF.update({q: (16, -342) for q in ("9.3", "9.4'", "9.5", "9.5'", "10.5a", "10.6a", "10.6c")})
for _n, _c in {"N": ((622, 377, 2.70), "11.3"), "B": ((586, 440, 2.45), "Sofia by the cabinet"), "P": ((522, 382, 3.40), "11.4"), "Q": ((638, 428, 2.10), "1.1"), "S": ((172, 346, 2.45), "3.5"), "R": ((236, 400, 3.00), "the robot close"),
               "V": ((378, 451, 1.95), "4.1-4.3"), "W": (O2.CAMS["E"][0], "Don with his arms out")}.items():
    O2.CAMS[_n] = _c; O2.DO.CAMS[O2.PRE + _n] = _c


def mod(sid):
    return A8 if sid in ("9.6", "9.6'") else MODS[sid.split(".")[0]]


def T0(sid):
    m = mod(sid); return m.T0[sid] if hasattr(m, "T0") else m.sc.T0[sid]


def people(sid):
    m = mod(sid)
    if m is A3:
        return lambda k, b, t, tt, n: A3.SHOTS[sid][1](k, b, t, tt, n)
    return lambda k, b, t, tt, n: m.sc.DRAW[sid](m.sc, k, b, t, tt, n)


BUB = [None]                                                # dh_loop2_say's drawer
DROPPED = {"2.1", "1.1", "1.3"}                             # the seat lies on the floor from the loop's start until Mom thumps the arm (4.1)
IN_DRAWING = {"2.2", "2.3a", "2.3b", "2.5", "2.5'", "1.2", "1.3b", "1.3b'", "10.3", "11.2", "9.4", "9.5''", "4.1", "4.1'", "4.2", "4.3", "8.2'", "8.2''", "8.2'''", "8.3", "8.4b", "9.1r",
              "10.2", "10.4a", "10.4a'", "11.1", "10.5b", "10.6b", "10.6d"}    # the film's own drawing has the throne in it
ROBOT = {"3.1", "3.2", "9.3", "9.4'", "3.5", "9.1", "9.1b", "9.2", "9.2'"}                # its station: 248, 458, drawn first; the shot reads its screen
NO_PAM = {"8.4b", "9.1r", "9.4", "10.3", "11.2", "9.5''", "9.6", "9.6'", "10.4b"}      # from 8.4b on she stands in the line beside Don


def _none(*a, **kw):
    return {"head": (0, 0), "hands": [(0, 0), (0, 0)]}


def _robot(k, box, sid):
    k.c.save(); k.c.translate(16, -342); L.PEOPLE[0] = True
    try:
        box["robot"] = A7.V7.da._rb("idle")(k, box)
    finally:
        L.PEOPLE[0] = False; k.c.restore()


def frame(sid, i, hi=1, door=None):
    n = int(round(T0(sid) * E.DPS)) + i; tt = n / float(E.DPS); t = i / float(E.DPS)
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 540 * hi, 960 * hi); c = cairo.Context(s); c.scale(hi, hi); k = Ctx(c, 0); box = {}
    GH.SHOT[0] = sid; DF.T[0] = t; TK2.now(sid, t); FX2.now(sid, tt, n); L.SAY.HEADS.clear(); GH._AT.clear(); AC.AT.clear(); M2.face(sid, t); MH.use(sid if not (sid == "4.1" and t < 0.35) else "4.1 rest"); E.NOBUB[0] = True; A3.NOBUB[0] = True; L.T.HOLD[0] = False; dp.TAG_ANG[0] = 0.0
    kit.HAND[0] = hp.hand; hp.reset("relax", "relax"); L.ds.ARM_PHONE[0] = False; name = SETUP[sid]; cam = O2.CAMS[name][0]; dx, dy = OFF.get(sid, (TH - 452 + SIDE.get(sid, 0), DY))
    V8 = A8.V8; m = O2.CAMS["M"][0]; pov = ds.POV8, V8.POV8; ds.POV8 = V8.POV8 = (m[0] - dx, m[1] - dy, m[2])

    def fn(k_):
        k_.c.save(); k_.c.translate(dx, dy); L.PEOPLE[0] = True
        try:
            people(sid)(k_, box, t, tt, n)
            if sid == "8.3" and t >= 1.16:
                DF2.again(k_.c)
            GH2.brow(k_)
            if sid == "8.2'''":
                MH.again(k_)
        finally:
            L.PEOPLE[0] = False; k_.c.restore()

    def without(mod_, who, f):                              # a two-shot of the film in two planes: one of them left out
        def g(k_):
            keep = getattr(mod_, who); setattr(mod_, who, _none)
            try:
                f(k_)
            finally:
                setattr(mod_, who, keep)
        return g

    def patched(f):                                         # the throne back on its mark, Father's step, no filter in this loop
        def g(k_):
            q, fa = SIDE.get(sid, 0), FATHER.get(sid, 0); keep = A2._chair, dp.ceo_chair, dc.father, V8.HDF, dp.wet_filter, dp.coffee_run
            A2._chair = lambda k2, x, *a, **kw: keep[0](k2, x - q, *a, **kw); dp.ceo_chair = lambda k2, x, *a, **kw: keep[1](k2, x - q, *a, **kw)
            dc.father = lambda k2, x, *a, **kw: keep[2](k2, x + fa, *a, **kw); V8.HDF = (V8.HDF[0] + fa,) + tuple(V8.HDF[1:]); dp.wet_filter = dp.coffee_run = _none
            try:
                f(k_)
            finally:
                A2._chair, dp.ceo_chair, dc.father, V8.HDF, dp.wet_filter, dp.coffee_run = keep
        return g
    fn = patched(OVER.get(sid) and (lambda k_: OVER[sid](k_, box, t, tt, n)) or fn); front, behind = [], []
    if sid in ROBOT:
        front.append(lambda k_: _robot(k_, box, sid))
    if sid in ("2.4", "3.4", "1.1"):                        # Pam behind her desk; in the two-shot Sofia stands in front of it
        behind.append(without(ds.scs, "sofia", lambda k_: L._pam_at(lambda *a: people(sid)(*a))(k_, box, t, tt, n, ds.PAM)))
    elif name in ("A", "W", "F") and sid not in NO_PAM:
        behind.append(PAM_HOME)
    if sid == "1.3":                                        # the camera has come in from the two-shot: Pam is still there
        behind.append(PAM_HOME)
    if sid == "1.1":
        front.append(without(ds.pb, "pam", fn))
    elif sid not in ("2.4", "3.4", "3.1", "3.2"):
        front.append(fn)
    if sid in DROPPED:
        front.insert(0, lambda k_: (R.contact(k_, *O2.DO.THRONE[:2], 60), dp.ceo_chair(k_, *O2.DO.THRONE, seat_drop=1.0)))
    try:
        O2.room(k, name, behind=behind, front=front, throne=sid not in IN_DRAWING | DROPPED, t=tt, door=(0.0 if sid == "9.1" else 0.85) if door is None else door)
        if sid in ("3.1", "3.2"):
            box["robot_head"] = box["robot"]["screen"]
        if sid in ("3.1", "3.2", "11.3", "11.4"):           # Don from behind, painted: he lifts his arm to the screen in 3.1 and lets it down in 3.2
            BK.shot(k, sid, i)
        if BUB[0]:
            c.identity_matrix(); c.scale(hi, hi); BUB[0](k, sid, tt, n, "l2_" + name, hi)
    finally:
        kit.HAND[0] = None; ds.POV8, V8.POV8 = pov
    return s, box, (cam[0] - dx, cam[1] - dy, cam[2])


def PAM_HOME(k):
    hp.reset("quiet", "quiet"); ds.pb.pam(k, L.PAM_AT[0], L.PAM_AT[1], L.dl.PS, L.LAP + (0, 75), "neutral", look=(-0.6, 0), glasses="up")


def r_shadows(k, box, t, tt, n):
    """9.1: the two behind the shut glass, only in the glass: farther away, so smaller"""
    c = k.c; c.save(); c.rectangle(18, 214, 116, 186); c.clip(); c.translate(76, 404); c.scale(0.62, 0.62); c.translate(-125, -806); L.PEOPLE[0] = True
    try:
        people("9.1")(k, box, t, tt, n)
    finally:
        L.PEOPLE[0] = False; c.restore()


def r_proud(k, box, t, tt, n):
    """3.5: his fist up on the door's side: on the other it was over the plant, as if he held it. The elbow low, the forearm up (his library sheet D, cell 10)"""
    up = 1.05 <= t < 1.22; hp.reset("fist", "relax"); c = k.c; c.save(); c.translate(-196, DY); L.PEOPLE[0] = True
    d = A3.V7.don_at(k, A3.S.DON3[0], A3.S.DON3[1], (-40, -128, 8, 0) if up else (-24, -138, 8, 0), "smug", (1, 0), tt, still=True); A3.A.mouth(k, d["head"], A3.V7.DS_, A3.loud("3.5", tt)); L.PEOPLE[0] = False; c.restore()


def r_alone(k, box, t, tt, n):
    """4.3: Mom alone: Sofia has left by the door (Tomas, 23 Dec)"""
    keep = ds.scs.sofia; ds.scs.sofia = _none; c = k.c; c.save(); c.translate(TH - 452, DY); L.PEOPLE[0] = True
    try:
        people("4.3")(k, box, t, tt, n)
    finally:
        ds.scs.sofia = keep; L.PEOPLE[0] = False; c.restore()


OVER = {"9.1": r_shadows, "3.5": r_proud, "4.3": r_alone}
A8.sc.DRAW["10.6d"] = A8.V8.r_pov(-30, 24, "panic", 2, lock_at=0.25)     # 46: his hand left the frame
MH.no_filter()
M2.install()
DF2.install()
GH2.install()
H2.install()
EN.install()
TK2.install()
MV2.install()
FX2.install()
AC.install()
OVER.update({q: H2.in_place(f, OFF[q]) for q, f in H2.OVER.items()}); OVER.update({q: H2.in_place(f, (0, 0)) for q, f in EN.OVER.items()})
A3.V7.scrub = lambda *a, **kw: None                          # her cloth moves; the marks went over her fingers
CT.install()
PR.install(sys.modules[__name__])
CM.install(sys.modules[__name__])
ORDER = ("2.1 2.2 2.3a 2.3b 2.4 2.5 2.5' 1.2 1.1 1.3 1.3b 1.3b' 3.1 3.2 3.4 3.5 4.1 4.1' 4.2 4.3 8.2' 8.2'' 8.2''' 8.3 8.4a 8.4b 8.4c 9.1 9.1r 9.1b 9.2 9.2' 9.3 9.4 9.4' 9.5 9.5' 9.5'' "
         "9.6 9.6' 10.2 10.3 10.4a 10.4a' 10.4b 10.5a 10.5b 10.6a 10.6b 10.6c 10.6d 11.1 11.2 11.3 11.4").split()
AT = {"2.2": 4, "2.3b": 4, "2.5": 5, "1.2": 8, "4.1": 5, "4.1'": 8, "4.2": 6, "4.3": 8, "8.3": 10, "8.4b": 6, "9.2": 5, "9.4": 5, "9.4'": 6, "9.6'": 5, "10.6d": 6, "3.1": 6}

if __name__ == "__main__":
    import cv2
    assert not [b for b in O2.checks()], O2.checks()        # signs whole or out, the screen's place seen by D only: every setup, these too
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); assert sorted(ORDER) == sorted(SETUP), set(ORDER) ^ set(SETUP)
    for sid in sys.argv[2:] or ORDER:
        cv2.imwrite("%s/%s.png" % (out, sid.replace("'", "p")), O2.arr(frame(sid, AT.get(sid, 3), 2)[0])); print(sid, SETUP[sid], {k[1:]: v for k, v in GH.MISSING.items() if k[0] == sid}, flush=True)
