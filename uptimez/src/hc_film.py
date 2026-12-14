"""Happy Compliance v12, stage 7: the rough cut at 540x960, 30 fps, from the scene file (hc_scenes.SHOTS) and the
dynamics plan (happy-compliance-dynamics-v1.md). The four motion strips Tomas approved are used as they are (shot 1:
hc_stage4.motion; 13: censor_motion; 20-20b: throw_motion; 22: bar_out_motion); every other shot is drawn per frame
from its board drawing with the acting in ACT (looks, faces, pose switches, the robot's roll-in, the beam, the tick,
the tree's bars one by one), breathing as in v11 (10 breaths a loop), and lip sync on the ten lines (rules-lipsync:
the Day One shapes from the takes' phonemes over their voiced span, the mouth 2 frames ahead, every shape >= 2
frames). No guides, no app mock in the film.
  KOKORO_DIR=/home/claude/models python3 hc_film.py frames   -> /tmp/hc/film/fNNNN.png, hc_film_timing.json
"""
import json
import math
import os
import shutil
import sys

import cairo
import numpy as np
import soundfile as sf

import hc_scenes as H
import hc_stage2 as S
import hc_stage4 as J
import hc_canon as hc
import hc_room as HR
import speech

FPS = 30
OUT = "/tmp/hc/film"
LEAD = 2                                   # the mouth leads the sound by 2 frames (rules-lipsync 2)
# line -> (shot, take key, who in the scene file, start in seconds from the shot's start)
LINES = {
    2: ("l1", "DON", 0.05), 4: ("l2", "SOFIA", 0.17), 5: ("l3", "PAM", 0.13), 7: ("l4", "DON", 0.15),
    10: ("l5", "ROBOT", 0.15), 14: ("l6", "ROBOT", 0.15), 16: ("l7", "SOFIA", 0.53), 18: ("l8", "PAM", 0.40),
    19: ("l9", "SOFIA", 0.06), 21: ("l10", "ROBOT", 0.15),
}
TEXT = {k: t for k, _, t, _ in __import__("sound_hc_v12").LINES}


def span(shot):
    return int(round(shot["t"][0] * FPS)), int(round(shot["t"][1] * FPS))


# ------------------------------------------------------------------------------------------- lip sync
MAP = {"a": "A", "æ": "A", "ɐ": "A", "ɑ": "A", "ʌ": "A", "ə": "C", "ɚ": "C", "ɛ": "E", "e": "E", "ɪ": "E",
       "i": "E", "ɜ": "E", "o": "O", "ɔ": "O", "u": "U", "ʊ": "U", "w": "U", "ɹ": "U", "p": "M", "b": "M",
       "m": "M", "f": "F", "v": "F"}
VOWELS = set("aæɐɑʌəɚɛeɪiɜoɔuʊ")
SKIP = set("ˈˌ.?!,ː ")


def visemes(key):
    """codes per film frame from the take's start (the Day One method: phonemes over the voiced span, vowels
    longer, M/F kept; on a 15 fps grid so every shape holds 2 frames)"""
    import sound_iwry as si
    a, sr = sf.read(os.path.join("hc_takes", key + ".wav"))
    hop = sr // FPS
    e = np.array([np.sqrt(np.mean(a[j:j + hop] ** 2)) for j in range(0, len(a), hop)])
    on = np.where(e > e.max() * 0.08)[0]
    f0, f1 = int(on[0]), int(on[-1]) + 1
    ph = []
    for ch in si.K.tokenizer.phonemize(TEXT[key], "en-gb" if key in ("l3", "l8") else "en-us"):
        if ch in SKIP:
            continue
        code = MAP.get(ch, "C")
        ph.append([code, 2.2 if ch in VOWELS else (1.4 if code in ("M", "F") else 1.0)])
    tot = sum(w for _, w in ph)
    codes = [""] * (f1 + 2)
    t = f0
    for code, w in ph:                                   # each phoneme its share of the voiced span
        d = (f1 - f0) * w / tot
        for f in range(int(round(t)), int(round(t + d))):
            if 0 <= f < len(codes):
                codes[f] = code
        t += d
    for f in range(f0, f1):                              # quiet gaps inside the line: a small open mouth
        if not codes[f]:
            codes[f] = "C"
    out = []
    for f in range(0, len(codes), 2):                    # the 15 fps grid: the stronger of each pair
        pair = codes[f:f + 2]
        pick = "M" if "M" in pair else ("F" if "F" in pair else pair[0])
        out += [pick, pick]
    # (M/B/P and every shape already hold 2 frames on the 15 fps grid; a forward fill here cascaded into an all-M
    # line on the first run)
    return out[:len(codes)], f0, f1


MOUTHS = {}                                              # film frame -> {who: code}
SPOKEN = {}                                              # film frame -> the shot's line shown (bubble)
TIMING = []
FRAME_FAULTS = []
ENV = {}                                                 # film frame -> {who: the take's loudness 0..1}
HEADS = {}                                               # film frame -> {who: (x, y, r)} as drawn


def plan_lines():
    for sh in H.SHOTS:
        if sh["n"] not in LINES:
            continue
        key, who, st = LINES[sh["n"]]
        n0, n1 = span(sh)
        start = n0 + int(round(st * FPS))
        codes, f0, f1 = visemes(key)
        a_, sr_ = sf.read(os.path.join("hc_takes", key + ".wav"))
        hop = sr_ // FPS
        ev = np.array([np.sqrt(np.mean(a_[j:j + hop] ** 2)) for j in range(0, len(a_), hop)])
        ev = ev / ev.max()
        for j, v in enumerate(ev):                       # the speaker's loudness per frame (the talking bob)
            f = start + j - LEAD
            if n0 <= f < n1:
                ENV.setdefault(f, {})[who] = float(v)
        for i, cd in enumerate(codes):
            f = start + i - LEAD
            if n0 <= f < n1 and cd:
                MOUTHS.setdefault(f, {})[who] = cd
        a, sr = sf.read(os.path.join("hc_takes", key + ".wav"))
        end = start + int(math.ceil(len(a) / sr * FPS))
        for f in range(start - LEAD, min(n1, start + f1 + 3)):       # the bubble: in with the line, out 3 frames after
            SPOKEN[f] = True
        TIMING.append(dict(key=key, shot=sh["n"], who=who, start=start / FPS, end=end / FPS, voiced=(
            (start + f0) / FPS, (start + f1) / FPS), shot_end=n1 / FPS, fits=start + f1 <= n1))


# ------------------------------------------------------------------------------------------- acting
lerp = lambda a, b, u: a + (b - a) * u
ease = lambda u: u * u * (3 - 2 * u)
clamp = lambda u: max(0.0, min(1.0, u))


def fig_set(sh, who, **kw):
    for i, (w, mark, d, jobs, extras) in enumerate(sh["fig"]):
        if w == who:
            d = dict(d)
            extras = kw.pop("extras", extras)
            jobs = kw.pop("jobs", jobs)
            d.update(kw)
            sh["fig"][i] = (w, mark, d, jobs, extras)


def act(sh, i, n):
    """sh: a copy of the shot; i: the frame in the shot; n: the shot's length. Returns the copy changed for frame i
    (happy-compliance-dynamics-v1.md, per shot)."""
    s = sh["n"]
    if s == 3:                                           # 14 Dec (Tomas): the tree and the room briefly, then a push-in
        sh["view"] = push_view(i)                        # to the women (S2 -> S3, no cut); heads turn to the door 12-18
        sh["blank_labels"] = True                        # (the cabinet's labels: blank as in S3, never cut mid-move)
        lk = (0, 0) if i < 15 else (1, 0)
        fig_set(sh, "SOFIA", look=lk); fig_set(sh, "PAM", look=lk)
    elif s == 4:                                         # Sofía's lids drop 0-4
        fig_set(sh, "SOFIA", face="neutral" if i < 3 else "unimpressed")
    elif s == 5:                                         # Pam echoes; Sofía's eyes slide to Pam 2-6
        fig_set(sh, "SOFIA", face="unimpressed", look=(1, 0) if i < 4 else (1, 0.2))
    elif s == 6:                                         # Don's eyes drop to the baubles 4-10, a slow smirk 12-20
        fig_set(sh, "DON", look=(-1, 0) if i < 6 else (-1, 1), face="neutral" if i < 14 else "smug")
    elif s == 7:                                         # Pam's head turns to him 6-12, lids drop 30-36
        fig_set(sh, "PAM", look=(0, 0) if i < 9 else (1, 0), face="hard" if i < 33 else "over")
        if i in (52, 53):                                # a blink in the hold after his line
            fig_set(sh, "DON", face="squint")
    elif s == 8:                                         # still 0-9, horrified 10-20, furious 24-36, fists 30-36
        if i < 10:
            fig_set(sh, "SOFIA", face="unimpressed"); fig_set(sh, "PAM", face="hard", jobs=None, extras=())
        elif i < 24:
            fig_set(sh, "SOFIA", face="horrified"); fig_set(sh, "PAM", face="peer", jobs=None, extras=())
        elif i < 30:
            fig_set(sh, "PAM", jobs=None, extras=())
    elif s == 9:                                         # the robot rolls in from the right, fast (14 Dec, Tomas: 0-6,
        u = 1 - (1 - clamp(i / 6.0)) ** 2               # ease-out; at 24 frames its badge was cut by the edge for 8),
        fig_set(sh, "ROBOT", dx=lerp(150, 22, u), wobble=(0.05, -0.025, 0.01, 0.0)[min(3, i - 6)] if i >= 6 else 0.0)
        fig_set(sh, "DON", look=(-1, 0) if i < 22 else (1, 0), face="neutral" if i < 22 else "confused")
    elif s == 10:                                        # the beam sweeps Don head to toe twice, 12-36, 36-60
        if 12 <= i < 60:
            ph = ((i - 12) / 24.0) % 1.0
            H.SCAN_U[0] = 0.08 + 0.9 * (0.5 - 0.5 * math.cos(2 * math.pi * ph))
        else:
            H.SCAN_U[0] = 0.08
            if i < 12:
                fig_set(sh, "ROBOT", extras=())
    elif s == 11:                                        # the tick pops 0-4 (0.6 -> 1.1 -> 1.0), Don exhales 6-14
        H.TICK_S[0] = (0.6, 0.85, 1.1, 1.05, 1.0)[min(4, i)]
        fig_set(sh, "DON", face="shock" if i < 6 else "pleased")
    elif s == 12:                                        # the tree barred bar by bar, one every 6 frames
        k = min(8, i // 6)
        sh["censored"] = ORDER[:k]
    elif s == 14:                                        # a small proud tilt 4-10
        fig_set(sh, "ROBOT", head_rot=lerp(0, 0.08, ease(clamp((i - 4) / 6.0))))
    elif s == 15:                                        # the thumbs-up (cut on it); Pam turns to him 4-10
        fig_set(sh, "DON", extras=("thumb",), face="pleased")     # the cut lands on the thumb: switching it on 4
        # was an arm-pose snap the continuity check caught (the razor changes hand between the two poses)
        fig_set(sh, "PAM", look=(0, 0) if i < 7 else (1, 0))
    elif s == 16:                                        # eyes left 0-6, right 8-14, then the line
        fig_set(sh, "SOFIA", look=(-1, 0) if i < 7 else ((1, 0) if i < 15 else (1, 0)))
    elif s == 17:                                        # the handover: her arm out 0-6, Pam's palm under it 7-17,
        H.HANDOVER[0] = "out" if i < 7 else ("palm" if i < 18 else "grip")   # her fingers close 18-
    elif s == 19:                                        # a blink inside the line
        if i in (20, 21):
            H.FACE["SOFIA"] = "closed"
    elif s == 18:                                        # the mask comes down 0-8, the line from 12
        H.MASK[0] = "up" if i < 5 else "down"
    return sh


ORDER = []
PUSH = (8, 20)                                           # shot 3: wide until 8, the push-in 8-20, S3 from 20


def push_view(i):
    """the camera of shot 3's frame i: S2's view, eased (in-out) into S3's, the zoom on a log scale"""
    s2, s3 = H.SETUP["S2"], H.SETUP["S3"]
    (x2, y2), z2 = s2[2], S.ZOOM[s2[1]]
    (x3, y3), z3 = s3[2], S.ZOOM[s3[1]]
    u = ease(clamp((i - PUSH[0]) / float(PUSH[1] - PUSH[0])))
    return lerp(x2, x3, u), lerp(y2, y3, u), math.exp(lerp(math.log(z2), math.log(z3), u))


def tree_order():
    import xmas_set as xs
    import kit
    dummy = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4))
    x0, base = HR.TREE
    pts = xs.tree(kit.Ctx(dummy, 0), x0, base, HR.TREE_S, censored=(), seed=950)
    ORDER[:] = sorted(range(8), key=lambda j: pts[j][1])     # top to bottom


# ------------------------------------------------------------------------------------------- breathing
CLOCK = [0.0]
BREATH_A = 0.010


def _breathing(fn, phase, who=None, breathe=True):
    """v11's breathing (1 % about the feet, 10 breaths a loop) and, while `who` speaks, a talking bob with the
    take's loudness (rules-lipsync 2: a little more jaw on the loud syllables; the face moves with the voice)"""
    def g(k, x, feet, s=1.0, *a, **kw):
        if CLOCK[0] < 0:
            return fn(k, x, feet, s, *a, **kw)
        dur = TOTAL[0] / FPS
        v = BREATH_A * 0.5 * (1 - math.cos(2 * math.pi * CLOCK[0] / (dur / 10) + phase)) if breathe else 0.0
        v += 0.014 * ENV.get(FRAME[0], {}).get(who, 0.0)
        c = k.c
        c.save(); c.translate(x, feet); c.scale(1 - v * 0.3, 1 + v); c.translate(-x, -feet)
        try:
            return fn(k, x, feet, s, *a, **kw)
        finally:
            c.restore()
    return g


TOTAL = [0]
FRAME = [0]


def robot_round_mouth():
    """v11's fix (xmas_anim10): the robot's talking mouth a round O on its screen, not a square (read as a mask)"""
    import inspect
    import santa_robot as sr
    src = inspect.getsource(sr._screen_face_v2)
    old = "            c.rectangle(-6, 15, 14, 3 + 10 * talk); c.fill()"
    if old not in src:
        return
    src = src.replace(old, "            c.save(); c.translate(1, 16 + 5 * talk); c.scale(5.5, 2.5 + 5 * talk)\n"
                           "            c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()")
    ns = dict(sr.__dict__)
    exec(compile(src, "screen_face_v2_hc12", "exec"), ns)
    sr._screen_face_v2 = ns["_screen_face_v2"]


# ------------------------------------------------------------------------------------------- the frames
def generic(sh, i, n, f):
    import canon_hands as ch
    import hands_lr
    s2 = dict(sh)
    s2["fig"] = list(sh.get("fig", []))
    H.SCAN_U[0] = None; H.TICK_S[0] = 1.0; H.MASK[0] = None; H.HANDOVER[0] = None; H.FACE.clear()
    s2 = act(s2, i, n)
    H.MOUTH.clear(); H.MOUTH.update(MOUTHS.get(f, {}))
    if not SPOKEN.get(f):
        s2.pop("line", None)
    elif sh["n"] not in H.PIN:                           # the line's box is placed on the still pose (no breathing,
        c0 = CLOCK[0]; CLOCK[0] = -1                     # no talking bob), then kept while the line is spoken
        H.shot_frame(s2)
        CLOCK[0] = c0
    nf0 = len(H.FAULTS)
    surf = H.shot_frame(s2)
    for x in H.FAULTS[nf0:]:
        if x[1] != "hands" and x[2]:
            FRAME_FAULTS.append((f, str(x[0]), x[1], [str(y) for y in x[2]]))
    H.MOUTH.clear()
    HEADS[f] = {w: [round(v, 1) for v in h] for w, h in H.LAST_HEADS.items()}
    return surf


def shot2(sh, i, n, f):
    """Don's line in the doorway (the joke's last state, F36), his head turned left to the party 0-5"""
    J.MOUTH_CODE[0] = MOUTHS.get(f, {}).get("DON")
    s_ = J.frame(36, [], 1.0, "neutral", (-0.6, 0) if i >= 4 else (0, 0), None, False,
                 pose=J.POSE_SNATCH_FILM, jobs=("handle_grip", "clutch"), save=False)
    J.MOUTH_CODE[0] = None
    fr = H.Frame(sh)
    fr.c.set_source_surface(s_, 0, 0); fr.c.paint()
    if SPOKEN.get(f):
        x, ff = S.MARKS["DON_DOOR"]
        sc = H._scale("DON", ff)
        fr.c.save(); HR.view(fr.c, fr.cx, fr.cy, fr.z)
        hy = ff - S.height("DON", ff) * 0.80
        dxv, dyv = fr.c.user_to_device(x, hy)
        fr.c.restore()
        fr.heads["DON"] = (dxv, dyv, H.HEAD_R["DON"] * sc * fr.z)
        HEADS[f] = {"DON": [round(dxv, 1), round(dyv, 1), round(H.HEAD_R["DON"] * sc * fr.z, 1)]}
        nf0 = len(H.FAULTS)
        H.bubble(fr, sh)
        for x in H.FAULTS[nf0:]:
            if x[2]:
                FRAME_FAULTS.append((f, str(x[0]), x[1], [str(y) for y in x[2]]))
    return fr.s


def frames(scale=1):
    global OUT
    if scale != 1:                                       # stage 8: the 1080 master, the same drawing at 2x
        OUT = "/tmp/hc/film%d" % (540 * scale)
        H.SCALE[0] = J.SCALE[0] = scale
    sfx = "" if scale == 1 else "_%d" % (540 * scale)
    os.makedirs(OUT, exist_ok=True)
    S._measure(); speech.series_look(); hc.enable(); H._poses()
    S.mock_app = lambda c: None                          # no app mock in the film
    J.GUIDES[0] = False
    robot_round_mouth()
    H.PIN_ON[0] = True; H.PIN.clear()
    if scale != 1:                                       # the master keeps the 540 film's bubble boxes (text hinted at
        P = json.load(open("hc_film_timing.json"))["pins"]   # 1080 is a few px narrower and moved the box: G5)
        H.PIN.update({(int(k) if k.isdigit() else k): (tuple(v[0]), tuple(v[1])) for k, v in P.items()})
    tree_order()
    plan_lines()
    TOTAL[0] = span(H.SHOTS[-1])[1]
    # the approved motion strips, rendered clean (no guides, no mock) into their own folders
    hc.disable(); J.motion(outdir="/tmp/hc/film_joke" + sfx, n_frames=40); hc.enable(); H._poses()
    J.GUIDES[0] = False
    import pam_mf as pm
    import don_xmas as dx0
    bt = -300 * __import__("kit").PEOPLE["DON"]["h"] + 78
    gy = bt + 92                                         # the joke's last state (hc_stage4.motion from F28 on)
    left = pm.ik(-1, -52, bt + 44)
    right = pm.ik(1, J.edge_at(1.0, bt, dx0.HEM, gy) + 2, gy)
    J.POSE_SNATCH_FILM = (left[0], left[1], right[0], right[1])
    H.censor_motion(outdir="/tmp/hc/film_censor" + sfx); hc.enable(); H._poses()
    sh20, sh20b = [s for s in H.SHOTS if s["n"] in (20, "20b")]
    n_throw = span(sh20b)[1] - span(sh20)[0]
    H.throw_motion(outdir="/tmp/hc/film_throw" + sfx, n_frames=n_throw); hc.enable(); H._poses()
    H.bar_out_motion(outdir="/tmp/hc/film_bar_out" + sfx); hc.enable(); H._poses()
    J.GUIDES[0] = False
    import sofia_xmas as sxm                             # breathing, after the strips (their enable/disable would
    import pam_xmas3 as px                               # drop it)
    import don_xmas as dx
    import santa_robot as sr
    sxm.sofia = _breathing(sxm.sofia, 2.1, "SOFIA")
    px.pam = _breathing(px.pam, 4.0, "PAM")
    dx.don = _breathing(dx.don, 0.0, "DON")
    sr.robot = _breathing(sr.robot, 0.0, "ROBOT", breathe=False)
    log = []
    for sh in H.SHOTS:
        n0, n1 = span(sh)
        n = n1 - n0
        for i in range(n):
            f = n0 + i
            FRAME[0] = f
            CLOCK[0] = f / FPS if sh["n"] != 1 else -1
            dst = os.path.join(OUT, "f%04d.png" % f)
            if sh["n"] == 1:
                shutil.copy("/tmp/hc/film_joke" + sfx + "/f%03d.png" % min(i, 39), dst); continue
            if sh["n"] == 13:
                shutil.copy("/tmp/hc/film_censor" + sfx + "/f%03d.png" % min(i, 59), dst); continue
            if sh["n"] in (20, "20b"):
                j = f - span(sh20)[0]
                shutil.copy("/tmp/hc/film_throw" + sfx + "/f%03d.png" % j, dst); continue
            if sh["n"] == 22:
                shutil.copy("/tmp/hc/film_bar_out" + sfx + "/f%03d.png" % min(i, 21), dst); continue
            surf = shot2(sh, i, n, f) if sh["n"] == 2 else generic(sh, i, n, f)
            surf.write_to_png(dst)
        log.append((sh["n"], n0, n1))
        print("shot", sh["n"], n0, n1, flush=True)
    hc.disable()
    json.dump(dict(fps=FPS, frames=TOTAL[0], shots=log, lines=TIMING, heads=HEADS, frame_faults=FRAME_FAULTS,
                   pins={str(k): [[float(x) for x in b], [float(x) for x in tp]] for k, (b, tp) in H.PIN.items()},
                   faults=[(str(a), str(b), [str(x) for x in (c if isinstance(c, list) else [c])])
                           for a, b, c in H.FAULTS if c]),
              open("hc_film_timing%s.json" % sfx, "w"), indent=1)
    print("frames", TOTAL[0])


if __name__ == "__main__":
    if sys.argv[1:] == ["frames"]:
        frames()
    elif sys.argv[1:] == ["master"]:
        frames(2)
