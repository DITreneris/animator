"""DADDY'S HOME loop 2, 4.2: Sofia leaps out of the throne and out of the office's open door (Tomas, 23 Dec: Runway take, then A "through the door").
v2, after an outside audit: Runway's is her flying figure, cut out of the take (frames 47 and 61: her pose is rigid there); the rest is ours, no credits:
the eyes to the door, the squash into the cushion, the push, her hair and legs, the throne's recoil, the wide office, the page and the robot that catches it.
  frames(take) -> list of 1080x1920 BGR at 30 fps          python3 dh_loop2_jump.py TAKE.mp4 OUT_DIR -> the shot between 4.1' and 4.3, silent"""
import math
import os
import subprocess
import sys

import cairo
import cv2
import numpy as np
from scipy.interpolate import PchipInterpolator as Pc

import cs_sfx as fx
import dh_insert2 as N
import dh_loop2 as Q
import dh_office2 as O
import robot_mf as rm
import soundfile as sf
from kit import Ctx

Z = 1.95; TW = 540 / Z; X1 = 378 - 270 / Z                  # camera V's picture is the right half of the wide one
ROBOT_DX = -42                                               # its station, a step left: whole outside camera V's frame
GAIN = np.array([1.004, 1.014, 1.012])                       # the take is a little darker than our room
DOOR = (320, 66, 646, 752); GLASS = 222                      # the open door in the wide picture; left of it the glass leaf


def take(path):
    cap = cv2.VideoCapture(path); T = [None]
    while True:
        ok, a = cap.read()
        if not ok:
            return T
        T.append(a)


def big(a):
    return np.clip(cv2.resize(a, (1080, 1920), interpolation=cv2.INTER_CUBIC) * GAIN, 0, 255).astype(np.uint8)


def cut(T):
    """her whole, BGRA in the take's px, at her place in frame 47: the front half out of 47, the skirt's end and the legs out of 61 (on bare wall there)"""
    A, B, Zr = T[47], T[61], T[97]; dx, dy, W, H, C = 370, 113, 700, 470, 400
    P = [(35, 240), (180, 240), (230, 275), (345, 285), (330, 160), (420, 60), (520, 35), (610, 45), (700, 95), (840, 165), (960, 206), (1100, 214), (1360, 198), (1440, 235), (1520, 310), (1575, 420), (1440, 395), (1290, 440),
         (1210, 730), (1085, 970), (1000, 905), (878, 806), (830, 762), (745, 683), (605, 572), (560, 545), (540, 530), (525, 555), (505, 548), (480, 508), (415, 502), (400, 478), (385, 478), (335, 493), (312, 492), (306, 582), (180, 578), (70, 565), (85, 480), (50, 450), (45, 330)]
    front = np.zeros(A.shape[:2], np.uint8); cv2.fillPoly(front, [np.array([(int(x / 2.5 + 30), int(y / 2.5 + 20)) for x, y in P], np.int32)], 1)
    m = (((np.abs(A.astype(int) - Zr).max(2) > 30) | (np.indices(front.shape)[1] > 330)).astype(np.uint8)) & front; f = np.zeros_like(m)
    for c in cv2.findContours(cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0]:
        if cv2.contourArea(c) > 900:
            cv2.drawContours(f, [c], -1, 1, -1)
    f &= front; d = (np.abs(B.astype(int) - Zr).max(2) > 24).astype(np.uint8); d[:, 310:] = 0; d[300:] = 0; fb = np.zeros_like(d)
    cv2.drawContours(fb, [max(cv2.findContours(cv2.morphologyEx(d, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=cv2.contourArea)], -1, 1, -1)
    S = np.dstack([A[:H, :W], f[:H, :W] * 255]); xs = np.arange(C, W)
    for y in range(128, H):
        S[y, xs, :3] = B[y - dy, xs - dx]; S[y, xs, 3] = fb[y - dy, xs - dx] * 255
    S[..., 3] = cv2.GaussianBlur(cv2.erode(S[..., 3], np.ones((3, 3), np.uint8)), (0, 0), 0.7)
    out = S.astype(np.float32); out[..., :3] = np.clip(out[..., :3] * GAIN, 0, 255); return out


def surface(alpha=False):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32 if alpha else cairo.FORMAT_RGB24, 1080, 1920); c = cairo.Context(s); c.scale(2, 2); return s, Ctx(c, 0)


def tile(cx):
    s, k = surface(); O.room(k, "V", throne=False, cam=(cx, 451, Z), t=0.4); return O.arr(s)


def robot(look=(0, 0), head=0.0, arm=(-8, 0)):
    """the robot on its own layer in the wide picture's left half; arm: its screen-left one (shoulder, elbow) -> (BGRA, its hand there)"""
    s, k = surface(True); c = k.c; c.translate(270, 480); c.scale(Z, Z); c.translate(-(X1 - TW * 0.5), -451); c.translate(ROBOT_DX + 16, -342); Q.L.PEOPLE[0] = True; RB = Q.A7.V7.da.RB
    try:
        o = rm.robot(k, RB[0], RB[1], RB[2], (0, 0, 0, arm, (8, 0)), "eager", look, 1, head_dx=head, head_rot=head * 0.006)
    finally:
        Q.L.PEOPLE[0] = False
    s.flush(); a = np.ndarray((1920, 1080, 4), np.uint8, s.get_data()).astype(np.float32).copy(); hx, hy = o["hands"][0]
    return a, c.user_to_device(hx, hy)


def over(im, L):
    a = L[..., 3:] / 255; h, w = L.shape[:2]; im[:h, :w] = np.clip(L[..., :3] + im[:h, :w] * (1 - a), 0, 255).astype(np.uint8)


def seat(i, look=(-1, 0), squash=1.0, fat=1.0, up=0.0, rock=0.0, tag=0.0, gone=False, face="horrified"):
    """the throne shot in our own drawing: her squash into the cushion (the seat goes down with her), the throne's recoil about its foot"""
    A3, ds, dp = Q.A3, Q.ds, Q.dp; keep = A3.throned, ds.scs.sofia, ds._clip, ds._lines, dp.ceo_chair, dp.CROWN_ROT[0]; none = lambda *a, **k: None

    def chair(k, x, feet, s_=1.0, *a, **kw):
        k.c.save(); k.c.translate(x, feet); k.c.rotate(math.radians(rock)); k.c.translate(-x, -feet); dp.TAG_ANG[0] = tag; dp.CROWN_ROT[0] = math.radians(-rock * 0.6); kw["seat_drop"] = max(0.0, 1 - squash) * 2.1
        try:
            return keep[4](k, x, feet, s_, *a, **kw)
        finally:
            k.c.restore(); dp.CROWN_ROT[0] = keep[5]

    def sits(k, x, floor, cs, f_, l_, clip=True):
        if gone:
            return None
        with A3.A.About(k.c, x, floor, fat, squash, -up):
            return keep[0](k, x, floor, cs, face, look, clip)
    A3.throned = sits; dp.ceo_chair = chair; ds._clip = keep[2] if not gone else none; ds._lines = none
    if gone:
        ds.scs.sofia = Q._none
    bub, code = Q.BUB[0], A3.code; Q.BUB[0] = None if i / 12 > LINE_END else bub; A3.code = lambda q, _t: code(q, -9.0)      # her mouth shut
    try:
        return O.arr(Q.frame("4.2", i if gone else min(i, 2), 2)[0])
    finally:
        Q.BUB[0] = bub; A3.code = code
        A3.throned, ds.scs.sofia, ds._clip, ds._lines, dp.ceo_chair = keep[:5]


def alive(S, t):
    """her hair rolls behind her, its end last; the legs kick a little later"""
    H, W = S.shape[:2]; Y, X = np.mgrid[0:H, 0:W].astype(np.float32); up = 1 / (1 + np.exp((Y - 238) / 9)); h = np.clip((X - 345) / 340, 0, 1) ** 1.2
    d = up * h * 24 * np.sin(2 * np.pi * (t / 11 - X / 460)) + (1 - up) * np.clip((X - 505) / 170, 0, 1) * 13 * np.sin(2 * np.pi * (t / 9 - 0.3))
    return cv2.remap(S, X, Y + d.astype(np.float32), cv2.INTER_CUBIC)


def put(im, S, cx, cy, s, ang=0.0, stretch=1.0, door=False):
    """her middle at (cx, cy) in the wide picture, the head's end up by ang degrees, longer along her body by stretch; S premultiplied"""
    a = math.radians(ang); c_, s_ = math.cos(a), math.sin(a); R = np.array([[c_, -s_], [s_, c_]]) @ np.diag([s * stretch, s / math.sqrt(stretch)]); m = np.array([380.0, 255.0]); t = np.array([cx, cy]) - R @ m
    q = cv2.GaussianBlur(S, (0, 0), 0.35 / s) if s < 1 else S
    L = cv2.warpAffine(q, np.float32(np.column_stack([R, t])), (im.shape[1], 1100), flags=cv2.INTER_CUBIC); L = np.clip(L, 0, 255)
    if door:                                                 # she is outside: seen in the opening, paler behind the glass leaf
        v = np.zeros((1100, im.shape[1], 1), np.float32); v[DOOR[1]:DOOR[3], DOOR[0]:DOOR[2]] = 1; v[DOOR[1]:DOOR[3], GLASS:DOOR[0]] = 0.4; L = L * v
    over(im, L)


def sheet(im, x, y, ang, turn):
    """one page of her clipboard, tumbling: turn is its flip about its long side"""
    c_, s_ = math.cos(ang), math.sin(ang); f = math.cos(turn); w, h = 36 * (abs(f) * 0.92 + 0.08), 46
    at = lambda u, v: (x + u * w * c_ - v * h * s_, y + u * w * s_ + v * h * c_)
    I = (np.array([at(-1, -1), at(1, -1 + 0.10 * math.sin(turn)), at(1, 1 + 0.10 * math.sin(turn)), at(-1, 1)]) * 16).astype(np.int32)
    cv2.fillPoly(im, [I], (243, 249, 252) if f > 0 else (222, 230, 234), cv2.LINE_AA, 4); cv2.polylines(im, [I], True, (20, 26, 38), 6, cv2.LINE_AA, 4)
    if f > 0.3:
        for v in (-0.45, -0.05, 0.35):
            cv2.line(im, tuple(int(q * 16) for q in at(-0.6, v)), tuple(int(q * 16) for q in at(0.6, v)), (150, 150, 150), 4, cv2.LINE_AA, 4)


def dashes(im, x, y, a):
    """two or three lines of speed behind her shoes"""
    for dy, l in ((-70, 120), (0, 190), (62, 100)):
        cv2.line(im, (int((x) * 16), int((y + dy) * 16)), (int((x + l * a) * 16), int((y + dy + 0.16 * l * a) * 16)), (20, 26, 38), 7, cv2.LINE_AA, 4)


LINE_END = -1                                                # Mom's words are over before it (7b: they stay on the wipe's camera)
# ---- the clock, drawings at 30 a second
EYES, DOWN, LOW, OFF_ = 8, 15, 18, 25                        # she freezes at us; her eyes go to the door; down; held; off
CATCH, END = 37, 50                                          # drawings after the leap: the robot has the page; the shot ends
KX = Pc([0, 3, 8, 12, 16, 25], [1770, 1590, 1190, 830, 505, 440]); KY = Pc([0, 3, 8, 12, 16, 25], [500, 322, 262, 270, 318, 345]); KC = Pc([0, 2, 8, 12, 17, 22], [1080, 1080, 655, 330, 85, 60])
KA = Pc([0, 2, 5, 10, 16, 25], [52, 24, 8, -2, -6, -3]); KS = Pc([0, 2, 5, 9], [1.26, 1.18, 1.06, 1.0])


def frames(path):
    T = take(path); C = cut(T); C[..., :3] *= C[..., 3:] / 255; C = cv2.copyMakeBorder(C, 40, 40, 40, 40, cv2.BORDER_CONSTANT); left = tile(X1 - TW * 0.5); out = []; d = lambda j: int(j * 12 / 30 + 1e-6)
    for j in range(OFF_):
        if j < EYES:
            f = seat(d(j), look=(0, 0))
        elif j < DOWN:
            f = seat(d(j), look=(-1, -0.1))
        else:
            q = (0.93, 0.84, 0.76, 0.74)[min(3, (j - DOWN) // 1)] if j < LOW + 1 else 0.74 + 0.012 * ((j // 2) % 2)            # held low, trembling
            f = seat(d(j), look=(-1, -0.1), squash=q, fat=1 + (1 - q) * 0.42)
        out.append(f)
    arm0, arm1 = (-8, 0), (-128, -28); _, hand = robot((0, 0), 0, arm1); hold = (hand[0] - 6, hand[1] - 40)
    PX = Pc([9, 15, 21, 28, CATCH], [900, 700, 960, 700, hold[0]]); PY = Pc([9, 15, 21, 28, CATCH], [250, 215, 330, 430, hold[1]])
    for j in range(END):
        k = OFF_ + j; damp = math.exp(-j / 9.0); base = seat(d(k), gone=True, rock=8.0 * damp * math.cos(j * 0.62), tag=0.75 * math.exp(-j / 16.0) * math.sin(j * 0.55 + 0.6)) if j < 20 else base
        w = np.hstack([left, base]); x, y = float(KX(min(j, 25))), float(KY(min(j, 25))); s = 1 / (1 / 1.5 + 0.0185 * max(0, j - 8) ** 2)
        page = j >= 9
        if page:
            px, py = float(PX(min(j, CATCH))), float(PY(min(j, CATCH)))
        if j < 9:
            look = (max(-1, min(1, (x - 948) / 500)), -0.7)
        elif j < CATCH:
            look = (max(-1, min(1, (px - 948) / 190)), max(-0.9, min(0.5, (py - 560) / 260)))
        else:
            look = (-0.9, -0.3) if j < CATCH + 4 else (0, 0)
        u = ease((j - CATCH + 7) / 6); a = tuple(p + (q - p) * u for p, q in zip(arm0, arm1)); R, hd = robot(look, 13 * look[0], a)
        if page:
            if j < CATCH:
                r = (j - 9) / 30; sheet(w, px, py, 0.55 * math.cos(r * 7.5) * (1 - u) - 0.12 * u, r * 11.2 * (1 - 0.0) if u < 0.6 else 4 * math.pi)
            else:
                sheet(w, hold[0], hold[1] + (5 if j == CATCH else 0), -0.12, 0)
        over(w, R)
        if j < 26:
            if 2 <= j <= 6:
                dashes(w, x + 520, y + 60, 1 - 0.12 * abs(j - 3))
            put(w, alive(C, j + 3), x, y, s, float(KA(min(j, 25))), float(KS(min(j, 9))), door=s < 0.56)
        cam = int(round(float(KC(min(j, 22))))); out.append(w[:, cam:cam + 1080].copy())
    return out


def ease(u):
    u = min(1.0, max(0.0, u)); return u * u * (3 - 2 * u)


SR = 24000


def boing():
    t = np.arange(int(0.42 * SR)) / SR; f = 150 + 260 * np.minimum(1, t / 0.10) + 60 * np.sin(2 * np.pi * 17 * t) * np.exp(-t / 0.16); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.minimum(1, t / 0.004) * np.exp(-t / 0.13)


def effects(put_, t0):
    """a draft: the springs going down, boing, whoosh, the paper, the robot's grip. No door sound: the door stands open and she touches nothing"""
    put_(fx.sweep(300, 170, 0.16), t0 + DOWN / 30, 0.16); put_(boing(), t0 + OFF_ / 30, 0.42); put_(fx.whoosh(0.62), t0 + (OFF_ + 1) / 30, 0.9)
    put_(fx.rustle(0.45), t0 + (OFF_ + 12) / 30, 0.35); put_(fx.rustle(0.35), t0 + (OFF_ + 24) / 30, 0.28); put_(fx.tap(420), t0 + (OFF_ + CATCH) / 30, 0.35)


if __name__ == "__main__":
    P, D = sys.argv[1], sys.argv[2]; os.makedirs(D, exist_ok=True); G = frames(P); print(len(G), "drawings", round(len(G) / 30, 2), "s"); A3 = Q.A3; V7 = A3.V7
    ours = lambda sid, a, b: [q for i in range(a, b) for q in [O.arr(Q.frame(sid, i, 2)[0])] * (3 if i % 2 else 2)]
    a0 = ours("4.1'", 6, 15); chairlook = [O.arr(Q.frame("4.3", 0, 2)[0])] * 14; F = a0 + G + chairlook + ours("4.3", 1, 14); m = np.zeros(int(len(F) / 30 * V7.SR)); SR = V7.SR
    fx.SR = SR

    def add(w, t, g):
        w = np.asarray(w, float); i = int(t * SR)
        if i < 0:
            w, i = w[-i:], 0
        n = min(len(w), len(m) - i); m[i:i + n] += g * w[:n]
    add(V7.WAV["4.1"], V7.AT["4.1"] - (A3.T0["4.1'"] + 6 / 12), 0.9); t1 = (len(a0) + len(G) + len(chairlook)) / 30; add(V7.WAV["4.3"], t1 + max(0.0, V7.AT["4.3"] - A3.T0["4.3"] - 1 / 12), 0.9); effects(add, len(a0) / 30)
    print("the line ends", round(V7.AT["4.1"] + len(V7.WAV["4.1"]) / SR - A3.T0["4.2"], 2), "s after 4.2 starts"); sf.write(D + "/jump.wav", m / max(1.0, abs(m).max() / 0.85), SR)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-", "-i", D + "/jump.wav", "-vf", "scale=540:960:flags=area,format=yuv420p", "-c:v", "libx264", "-crf", "16", "-c:a", "aac", "-b:a", "160k", D + "/jump.mp4"], stdin=subprocess.PIPE)
    for f in F:
        p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait(); H = []
    for i in [2, 10, 15, 17, 22, 25, 26, 27, 28, 30, 32, 34, 36, 38, 40, 41, 43, 46, 49, 52, 55, 58, 61, 63, 66, 74]:
        q = cv2.resize(G[i][:1300], (300, 361), interpolation=cv2.INTER_AREA); cv2.putText(q, "%d" % i, (5, 354), 0, 0.8, (0, 0, 255), 2); H.append(q)
    H.append(cv2.resize(chairlook[0][:1300], (300, 361))); H.append(cv2.resize(F[-8][:1300], (300, 361))); cv2.imwrite(D + "/strip.png", np.vstack([np.hstack(H[r:r + 7]) for r in range(0, 28, 7)]))
