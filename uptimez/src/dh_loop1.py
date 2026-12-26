"""DADDY'S HOME loop 1 in the canon office (plan steps 2-3): the film's own shots (dh_anim*_v8: their acting and timing) in
dh_office's room. Everyone round the throne keeps his place relative to it (the film's throne 452, 808 -> the office's
430, 478); Pam goes to her place behind the desk, the repairman to the machine's right side (Tomas 22 Dec: "taip").
Name badges and the films own room, counter and shredder are not drawn.
  still(sid, i, hi) -> surface: drawing i of shot sid"""
import math
import os
import sys

import cairo

import bp_set as bs
import dh_film_v11 as fv
fv.setup()
import dh_master_v8 as M
import dh_two_loops as T
import dh_anim_v8 as E
import dh_anim1 as V1
import dh_anim1_v8 as A1
import dh_anim3_v8 as A3
import dh_anim4 as V4
import dh_anim4_v8 as A4
import dh_anim5 as V5
import dh_anim5_v8 as A5
import dh_anim6_v8 as A6
import dh_anim8_v8 as A8
import dh_cast as dc
import dh_layout as dl
import dh_mom_faces as MF
import dh_mom_hands as MH
import dh_office as O
import dh_poses as dq
import dh_props as dp
import dh_s4_v8 as S4
import dh_scenes as ds
import hands_ps as hp
import kit
import pt_room as R
import acts_ob as ac
from kit import Ctx

MF.install(); MH.install()
import dh_gem_hands as GH
GH.install()
import dh_gem_grip as GG
GG.install(GH.SHOT)
import dh_gem_father as GF
GF.install()
import dh_gem_tool as GT
GT.install()
import dh_don_faces as DF
DF.install(GH.SHOT)
import dh_loop1_say as SAY
SAY.install()
BUB = [True]
HOLD82 = [True]                                              # 8.2'': the filter in her other hand (False: the hand hangs)
PUSH = {"6.2": 0.035, "7.3b": 0.03}                         # a slow push in while the robot talks (share of the frame over 2 s)
_bob = lambda tt: -0.9 * abs(math.sin(2 * math.pi * 1.7 * tt))  # its nod on the words: the film's jumped 2-3 units every drawing, too much this close
A4.robot_bob = lambda tt, n: _bob(tt) if A4.sc.speaking("6.2", tt) else 0


def _welcome(k, o, t, tt, n):
    """5.3: both arms out low, palms open: the arm at his face's height was where his line goes"""
    dp.ceo_chair(k, A4.S.THR4, A4.CH[1], A4.CH[2]); hp.reset("palm", "palm"); u = min(1.0, t / 0.25)
    d = A4.don_at(k, A4.S.LINE[1][0], A4.S.LINE[1][1], (-18 - 26 * u, -4 + 8 * u, 18 + 14 * u, 4 - 4 * u), "happy", (-1, 0), tt)
    A4.A.mouth(k, d["head"], A4.DS_, A4.sc.loud("5.3", tt)); o["head"] = d["head"]


KEEP_OFF = []                                               # frame rects a line stays off: the invoice, the mug
dp.TAG_FONT[0] = 19
_ash = ac.shredder
PEOPLE = [False]
ac.shredder = lambda *a, **k: None if PEOPLE[0] else _ash(*a, **k)      # the film's own shredder: the room has one
F = 800
DX, DY = -22, -330                                          # the film's floor F = 800 -> the office's planes
SETUP = {}
for name, (cam, sids) in O.CAMS.items():
    for sid in sids.replace("0.2a-0.2c", "0.2a, 0.2a', 0.2b, 0.2c").split(", "):
        SETUP[sid] = name
OFF = {"5.1": (0, DY), "6.2": (16, -342), "7.3b": (16, -342), "6.4": (DX - 12, DY)}
OK_MACHINE = ("0.", "7.2a''", "7.3", "7.4", "7.5", "7.6", "7.7", "7.8", "8.", "SIT")
BEND = -1
RX, RF = 904, 496                                           # the repairman at the machine's right
SCENE = {"0": A1, "7": A5, "8": A6}
OVER = {}                                                   # sid -> callable(k, box, t, tt, n) in the office's own units, front plane
BEHIND = {}
PAM_AT = (694, bs.BACK)


# ---- Pam, behind the desk
def _pam_at(fn):
    """a film shot of Pam, moved so her feet are at her canon place"""
    def f(k, box, t, tt, n, src):
        k.c.save(); k.c.translate(PAM_AT[0] - src[0], PAM_AT[1] - src[1]); pam = ds.pb.pam

        def lap(k_, x, f_, s, pose, *a, **kw):              # her idle hands in her lap
            return pam(k_, x, f_, s, LAP + (0, 75) if pose == "stand" else LAP + tuple(pose[2:]), *a, **kw)
        ds.pb.pam = lap
        try:
            fn(k, box, t, tt, n)
        finally:
            ds.pb.pam = pam; k.c.restore()
    return f


BEHIND["5.4"] = lambda k, b, t, tt, n: _pam_at(A4.r_d)(k, b, t, tt, n, S4.PAM)
BEHIND["5.4''"] = lambda k, b, t, tt, n: _pam_at(A4.r_point)(k, b, t, tt, n, S4.PAM)


def _off(c, x0, y0, x1, y1):
    q = [c.user_to_device(x, y) for x in (x0, x1) for y in (y0, y1)]; h = c.get_target().get_width() / 540.0
    KEEP_OFF.append((min(p[0] for p in q) / h, min(p[1] for p in q) / h, max(p[0] for p in q) / h, max(p[1] for p in q) / h))


LAP = (0, 75)                                               # an idle hand is in her lap: hanging, it showed alone under the desk


def _sip(k, box, t, tt, n):
    """7.8: behind the desk only her shoulders show, so the mug is held in front of her, above the desk: up to her lips for
    the sip, then down to her chin's height; the mug in her hand's own place, her fingers over it"""
    pm = ds.pb.pm; sip = t < 0.22; s_ = dl.PS; x, f = PAM_AT
    pose = LAP + ((-48, 214) if sip else (20, 150))      # her elbow on the desk, the forearm up
    hp.reset("quiet", "grab")
    q = ds.pb.pam(k, x, f, s_, pose, "neutral", look=(0.7, 0.3) if not sip else (0, 0.6), glasses="up", mouth=None if sip else A5.sc.code("7.8", tt))
    m, a = max(hp.DRAWN[-2:], key=lambda e: e[0].transform_point(*e[1][1:3])[0]); a = a[1:]; box["head"] = q["head"]; c = k.c; w, d = a[2], a[4]; L = math.hypot(*d); go = 0.1 * w / L
    c.save(); c.set_matrix(m); c.translate(a[0] + d[0] * go, a[1] + d[1] * go); c.rotate(-0.5 if sip else 0.0); c.scale(1.45, 1.45); c.translate(-1, -5); _off(c, -12, -16, 24, 16)
    for col, lw in ((kit.INK, 5), ((0.36, 0.62, 0.80), 2.4)):
        c.set_source_rgb(*col); c.set_line_width(lw); c.new_path(); c.arc(12, 1, 7.5, -1.3, 1.3); c.stroke()
    kit.cut(k, [(-10, -12), (10, -12), (9, 12), (-9, 12)], (0.36, 0.62, 0.80), shadow=False, lw=2)
    kit.ellipse(k, 0, -12, 10, 3.2, (0.42, 0.26, 0.14), 3580, shadow=False, lw=1.6)
    if not sip:
        c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(2.4); c.set_line_cap(1); v = math.sin(tt * 5) * 3
        for ddx in (-4, 4):
            c.move_to(ddx, -18); c.curve_to(ddx + 4 + v, -24, ddx - 4 - v, -30, ddx + 1, -37); c.stroke()
    c.restore(); c.save(); c.set_matrix(m); hp.redraw_at(k, a[0], a[1]); c.restore()


BEHIND["7.8"] = _sip
PAM_LOOK = {"7.1a": (0.9, 0), "7.1c": (0.9, -0.1), "7.4": (0.9, -0.2), "7.6": (0.7, 0.2)}


def _pam_home(sid):
    def f(k, box, t, tt, n):
        hp.reset("quiet", "quiet"); ds.pb.pam(k, PAM_AT[0], PAM_AT[1], dl.PS, LAP + (0, 75), "neutral", look=PAM_LOOK.get(sid, (-0.6, 0)), glasses="up")
    return f


for s_ in PAM_LOOK:
    BEHIND[s_] = _pam_home(s_)


# ---- the repairman, mirrored to the machine's right: his figure flipped, the words on him not
MX, MB, MS = O.MACHINE


def _arm(tx, ty, x, f):
    """his screen-left arm (the rig's right, flipped) to an office point"""
    return (-6, 3) + dq.ik(dq.co.SH[0], dq.co.BT + 26, -(tx - x) / dl.GS, (ty - f) / dl.GS, dq.co.LN1, dq.co.LN2, BEND)


def _sticker(k, x, f):
    A4.draw_sticker(k, x + 10 * dl.GS, f + (ds.co_BT + 80) * dl.GS, dl.GS)


def r_bang(k, box, t, tt, n):
    i = V5.idx(t); cy = MB + 16 + V5.seq(t, [-60, -20, 4, -2, 0]); cx = 842
    hp.reset("relax", "grab")
    dc.tool_case(k, cx, cy - 22, 0.56)
    q = dc.repairman(k, RX, RF, dl.GS, pose=_arm(cx + 14, cy - 10, RX, RF), case=False, look=(1, 0.2), flip=True); _sticker(k, RX, RF)
    if i in (2, 3):
        ds._lines(k, [(cx + math.cos(a) * 36, cy - 6 + math.sin(a) * 24, cx + math.cos(a) * 54, cy - 6 + math.sin(a) * 40) for a in (-2.6, -2.1, -1.0)])


def r_brush(k, box, t, tt, n):
    hp.reset("relax", "grab"); f = RF
    pose = (-6, 3) + dq.ik(dq.co.SH[0], dq.co.BT + 26, 78, dq.co.BT + 50, dq.co.LN1, dq.co.LN2, BEND)
    import cairo as _c
    scr = Ctx(_c.Context(_c.ImageSurface(_c.FORMAT_ARGB32, 4, 4)), 0)
    hx, hy = dc.repairman(scr, RX, f, dl.GS, pose=pose, case=False, flip=True)["hands"][1]
    hp.reset("relax", "grab")
    dc.repairman(k, RX, f, dl.GS, pose=pose, case=False, look=(0.6, 0.1), flip=True); _sticker(k, RX, f)
    c = k.c; c.save(); c.translate(hx, hy); c.scale(-1, 1); dc.brush(k, 10, -10, 1.15, -0.8); c.restore()
    hp.redraw_at(k, hx, hy)                                 # the brush, then his fingers over it


def r_clear(k, box, t, tt, n):
    bob = -2 if (A5.sc.speaking("7.4", tt) and n % 2) else 0
    hp.reset("relax", "relax")
    dc.repairman(k, RX, RF + bob, dl.GS, look=(0.6, 0), case=False, flip=True); _sticker(k, RX, RF + bob)


def r_inv(k, box, t, tt, n):
    dx = V5.seq(t, [22, 7, -3, 0]); bob = -2 if (A5.sc.speaking("7.6", tt) and n % 2) else 0; x, f = RX + dx, RF + bob; s_ = dl.GS
    pose = (-6, 3) + dq.ik(dq.co.SH[0], dq.co.BT + 26, 130, dq.co.BT + 108, dq.co.LN1, dq.co.LN2, BEND)
    scr = Ctx(cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4)), 0)
    hp.reset("relax", "grab"); hx, hy = dc.repairman(scr, x, f, s_, pose=pose, case=False, flip=True)["hands"][1]
    c = k.c; c.save(); c.translate(hx - 84 * s_, hy - 34 * s_); c.rotate(-0.08); c.scale(1.5 * s_, 1.5 * s_); _off(c, -34, -46, 34, 46)
    kit.rect(k, -32, -44, 64, 88, (0.99, 0.98, 0.94), 3240, lw=2); kit.text(k, "INVOICE", 0, -28, 9, kit.INK); kit.text(k, "$80", 0, 10, 34, (0.80, 0.12, 0.12)); c.restore()
    hp.reset("relax", "grab"); dc.repairman(k, x, f, s_, pose=pose, case=False, look=(1, 0), flip=True); _sticker(k, x, f)


OVER.update({"7.1a": r_bang, "7.1c": r_brush, "7.4": r_clear, "7.6": r_inv})


def _insert(sid):
    """7.2a: the film's brush, touch and pop on the office's machine; the hand from the right, his side"""
    def f(k, box, t, tt, n):
        c = k.c; q = MS / V5.MZ; c.save()
        if sid == "7.2a''":
            c.translate(MX, MB); c.scale(q, q)
        else:
            c.translate(MX, MB); c.scale(-q, q)
        c.translate(-V5.MX, -V5.MY); A5.sc.DRAW[sid](A5.sc, k, box, t, tt, n); c.restore()
    return f


for s_ in ("7.2a", "7.2a'", "7.2a''"):
    OVER[s_] = _insert(s_)


# ---- the frame
def _film_people(sid):
    if sid == "5.3":
        return _welcome
    if sid in A4.T0:
        return lambda k, b, t, tt, n: A4.SHOTS[sid][1](k, b, t, tt, n)
    sc = SCENE[sid[0]].sc
    return lambda k, b, t, tt, n: sc.DRAW[sid](sc, k, b, t, tt, n)


def T0(sid):
    return A4.T0[sid] if sid in A4.T0 else SCENE[sid[0]].sc.T0[sid]


def shredding(k, n):
    """the page going into the office's own ARCHIVE shredder"""
    keep = V4.SHRED_X; k.c.save(); k.c.translate(560 - keep, 420 - (F - 96)); _shred(k, n); k.c.restore()


_shred = V4.shredding
V4.shredding = lambda k, n: _SH.append(n)
_SH = []


def people(sid):
    if sid == "SIT":
        return lambda k, b, t, tt, n: T.r_sit(A1.sc, k, b, t, tt, n)
    return _film_people(sid)


def frame(sid, i, hi=1, setup=None):
    """drawing i of the shot; returns (surface, box, cam in the film's units)"""
    n = i if sid == "SIT" else int(round(T0(sid) * E.DPS)) + i
    tt = n / float(E.DPS); t = i / float(E.DPS)
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 540 * hi, 960 * hi); c = cairo.Context(s); c.scale(hi, hi); k = Ctx(c, 0)
    GH.SHOT[0] = sid; DF.T[0] = t; SAY.HEADS.clear(); del KEEP_OFF[:]; GH._AT.clear(); MF.FACE[0] = MF.SHOTS.get(sid); MH.use(sid); T.HOLD[0] = HOLD82[0]; dp.TAG_ANG[0] = TAG_SWING.get(sid, 0.0); ds.ARM_PHONE[0] = sid[0] != "0"
    T.RUB[0] = (0, 3, -2, 3, -2, 2, 0, 0, 0, 0)[min(9, i)] if sid == "8.2''" else 0.0
    name = setup or SETUP[sid]; dx, dy = OFF.get(sid, (DX, DY)); box = {}; del _SH[:]
    front = []; E.NOBUB[0] = True
    if sid in OVER:
        front.append(lambda k_: OVER[sid](k_, box, t, tt, n))
    elif sid not in BEHIND:
        def fn(k_):
            k_.c.save(); k_.c.translate(dx, dy); PEOPLE[0] = True
            try:
                if sid == "7.3b" and A5.sc.speaking("7.3b", tt):
                    k_.c.translate(0, _bob(tt))
                people(sid)(k_, box, t, tt, 4 if sid == "8.2''" else n & ~1 if sid == "7.3b" else n)
            finally:
                k_.c.restore(); PEOPLE[0] = False
            if _SH:
                shredding(k_, n)
        front.append(fn)
    behind = [lambda k_: BEHIND[sid](k_, box, t, tt, n)] if sid in BEHIND else []
    state = "ok" if any(sid.startswith(p) for p in OK_MACHINE) and sid not in ("7.3b",) or sid == "7.3b" else "broken"
    kit.HAND[0] = hp.hand; hp.reset("relax", "relax")
    try:
        if sid in PUSH:
            z = 1 + PUSH[sid] * t / 2.0; c.translate(270, 480); c.scale(z, z); c.translate(-270, -480)
        O.room(k, name, behind=behind, front=front, machine=state, throne=sid not in PEOPLE_THRONE, t=tt)
        cam = O.CAMS[name][0]; c.identity_matrix(); c.scale(hi, hi)
        if sid in FG:
            FG[sid](k)
        c.identity_matrix(); c.scale(hi, hi); film = (cam[0] - dx, cam[1] - dy, cam[2]); at = lambda p: (270 + (p[0] - film[0]) * film[2], 480 + (p[1] - film[1]) * film[2])
        if BUB[0]:
            SAY.O_NAME[0] = name; ph = at(box["phone"]) if "phone" in box else None
            SAY.draw(k, sid, tt, n, cam, [(ph[0] - 40, ph[1] - 4, ph[0] + 44, ph[1] + 96)] if ph else list(KEEP_OFF))
            if sid == "0.5b" and ph:
                SAY.father(k, sid, tt, phone=ph)
    finally:
        kit.HAND[0] = None
    return s, box, (cam[0] - dx, cam[1] - dy, cam[2])


TAG_SWING = {"SIT": 0.42, "0.2a": 0.42, "0.2a'": 0.42, "7.1a'": 0.42}   # his head or arm is where the card hangs: it swings clear, the price whole
FG = {"5.1": lambda k: S4.a_fg(k, None), "6.2": lambda k: S4.f_fg(k, None), "6.4": lambda k: S4.h_fg(k, None)}
PEOPLE_THRONE = {"SIT", "0.2a", "0.2a'", "0.2b", "0.2c", "0.4", "0.5b", "0.6", "0.7b", "5.2", "5.3", "6.1", "6.1'", "6.1''", "6.3", "7.1a'", "7.3", "7.5", "7.7",
                 "8.2", "8.2'", "8.2''", "8.2'''"}            # their drawing has the throne in it
SHOTS = ["0.2a", "0.2a'", "0.2b", "0.2c", "0.4", "0.5b", "0.6", "0.7b", "5.1", "5.2", "5.3", "5.4", "5.4''", "6.1", "6.1'", "6.1''", "6.2", "6.3", "6.4",
         "7.1a", "7.1a'", "7.1c", "7.2a", "7.2a'", "7.2a''", "7.2b", "7.3", "7.3b", "7.4", "7.5", "7.6", "7.7", "7.8", "8.2", "8.2'", "8.2''", "8.2'''", "SIT"]
AT = {"0.2b": 4, "0.2c": 3, "0.4": 6, "0.5b": 16, "0.6": 6, "0.7b": 5, "5.1": 12, "5.3": 10, "5.4''": 8, "6.1'": 6, "6.1''": 5, "6.2": 6, "6.3": 8, "6.4": 4,
      "7.1a": 3, "7.1a'": 2, "7.1c": 3, "7.2a": 4, "7.2a'": 1, "7.2a''": 1, "7.2b": 2, "7.3": 6, "7.5": 6, "7.6": 8, "7.7": 4, "7.8": 8, "8.2": 3, "8.2'": 4, "8.2''": 4, "8.2'''": 2, "SIT": 6, "5.2": 3}

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); only = sys.argv[2:]
    for sid in only or SHOTS:
        s, b, cam = frame(sid, AT.get(sid, 2), 2)
        s.write_to_png("%s/%s.png" % (out, sid.replace("'", "p"))); print(sid, SETUP[sid], {k[1:]: v for k, v in GH.MISSING.items() if k[0] == sid}, flush=True)
