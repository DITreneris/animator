"""THE BIG BANG (episode 17): the talking board v1 (process v1.1 P4, 19 Dec; Tomas: "Proceed").

E16's method (rv_talkboard2): one key per shot on the real rigs, cut to the takes; speech.series_look + speech.draw for
every bubble, speech_gate.check on each (nothing written on a fault); the robot's off-frame line (2.3) has no bubble
(as E16's panel 3.3). Source of the shots: src/bb_shots.py (shot plan v2: cameras, marks, cast, the machine's state,
the cord); timing: the-big-bang/bb_timing_v2.json (script v4 with the takes).

Sketch level, tagged "SKETCH · hands not final": the props are drawn as plain shapes at the rigs' hand points (the
cigar, the burning invoice, the offer page, the card, the extinguisher's spray, the shoes and the wad, the flash, the
burst, the smoke). No hand is drawn holding anything: the hands-and-props work is P5/P6 (rule 18).
Temp sound under the voices: the match and the burning paper (1.1b to the stamp in 1.2, nothing else), the machine's whine (3.1 -> stops dead at 7.3), the bang (8.1), a ring after it.

  python3 bb_talkboard.py   ->  ../the-big-bang/bb_talkboard_v1.mp4 (540, not committed) + keys in /tmp/bb_talkboard
"""
import os
import sys
import json
import math
import wave
import subprocess
import numpy as np
import cairo

import kit
import speech
import speech_gate
import pt_room as R
import rv_set_bp as S
import bb_shots as P

EP = P.EP
TIMING = os.path.join(EP, "bb_timing_v3.json")    # v2 board: script v5 (v1 board: script v4, timing v2)
OUT = os.path.join(EP, "bb_talkboard_v2.mp4")
WORK = "/tmp/bb_talkboard"
VOX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bb_voices", "takes")
SR, FPS = 48000, 30          # the takes are 48 kHz (sound_bc.SR); v1 mixed them as 24 kHz: half speed (Tomas: "super lėtai")
TAG = "SKETCH · hands not final"
NAMES = {"Don": "DON", "Father": "FATHER", "Client": "CLIENT", "robot": "ROBOT", "Sofía": "SOFÍA"}
RAD = {"Don": 30.0, "Father": 50 * 0.581672, "Client": 28.0, "robot": 50 * 0.48 * 1.16, "Sofía": 28.0}
WHO = {"CLIENT": "Client", "FATHER": "Father", "DON": "Don", "ROBOT": "robot", "SOFIA": "Sofía"}
OFF_FRAME = {"2.3"}                               # the robot speaks from its station (shot plan v2, closed 19 Dec)
KEY_MOUTHS = {}           # opt-in (21 Dec, P7b.4): line id -> ((x, y), w, h) at 540: on a still key, the speaker's mouth
                         # opens by the take's loudness (bb_shot13's mouth and envelope), frame by frame over the line
PEAK_CAP = [0.89]         # the mix's sample-peak cap; opt-in lower when the true peak (AAC) goes past -1 dBTP
ON_FRAME_LINES = set()   # opt-in (21 Dec, P7b.2): lines in an OFF_FRAME shot whose speaker is in the picture get a bubble


# ---- props as sketches (world coordinates of the shot's camera) ---------------------------------------------------
def _paper(c, x, y, w=16, h=20, ang=0.0, text=None, burning=False):
    c.save(); c.translate(x, y); c.rotate(ang)
    c.set_source_rgb(0.98, 0.97, 0.93); c.rectangle(-w / 2, -h / 2, w, h); c.fill_preserve()
    c.set_source_rgb(0.2, 0.2, 0.2); c.set_line_width(0.8); c.stroke()
    if text:
        c.select_font_face(kit.FONT, 0, 1); c.set_font_size(h * 0.22); c.set_source_rgb(0.75, 0.1, 0.1)
        for i, t in enumerate(text.split("\n")):
            e = c.text_extents(t); c.move_to(-e.width / 2, -h * 0.1 + i * h * 0.28); c.show_text(t)
    if burning:
        for dx, hh, col in ((-w * 0.25, h * 0.7, (1, 0.55, 0.1)), (w * 0.1, h * 0.9, (1, 0.75, 0.15)), (w * 0.3, h * 0.5, (0.95, 0.35, 0.05))):
            c.set_source_rgb(*col); c.move_to(dx - w * 0.18, -h / 2); c.curve_to(dx - w * 0.2, -h / 2 - hh * 0.5,
                                                                                 dx, -h / 2 - hh * 0.6, dx, -h / 2 - hh)
            c.curve_to(dx + w * 0.05, -h / 2 - hh * 0.5, dx + w * 0.2, -h / 2 - hh * 0.4, dx + w * 0.18, -h / 2); c.fill()
    c.restore()


RUNWAY = {"1.1a": (os.path.join(EP, "runway", "takes", "rw_light_v1_seedance_4s.mp4"), 0.0, 2.4, None),
          "1.2": (os.path.join(EP, "runway", "takes", "rw_v3_seedance_8s.mp4"), 1.1, 6.9, 4.75)}
DROP = ["1.1b"]   # Tomas 19 Dec: the opening is one action (light the cigar from the bill, lower it, let it go): the light
                  # take (key_0_light -> key_1_start) plays as 1.1, the sketch keys 1.1a/1.1b go; 1.2's take from 1.1 s
# Tomas's Runway take v3 (19 Dec; Seedance 2.6 from runway/v3 key_1 and key_3): 1.0-6.9 s of it is 1.2 (the bill let go
# at 1.25, on the shoe 2.25, the first stamp 4.75, the second 5.75, the puff to 6.9). (clip, in, out, first stamp)
RW_FRAMES = {}
STAMP_AT = [None]
PHASE = ["fire"]
NO_SYNTH = set()       # opt-in (board v3): {"bang", "ring"} when a clip carries its own sound there
PROPS_EXTRA = []       # opt-in (board v3b): callables f(c, sid, heads) drawn after a shot's sketch props
LEN_OVERRIDE = {}      # opt-in (board v3b): a shot's new length; later shots move by the change
CAM_OVERRIDE = {}      # opt-in (board v3b): a tighter camera for a shot, the same set and marks
LINE_AT = {}           # opt-in (board v4): a line's new start in its shot (id -> s)
CLIP_OVERLAY = {}       # opt-in (board v4): sid -> (RGBA png, (x, y) on the 540 frame, on, off) laid on a clip's frames
AVOID = {}              # opt-in (20 Dec): sid -> fn(heads, cam) giving screen rects a bubble keeps off (a held card)
CARD_OWN = {}           # opt-in (20 Dec): a shot whose card the cast draws in the hand (no sketch card)
CUR_SID = [None]
SPLIT_W = {}            # opt-in (V4.5): a split shot's phase lengths as weights (default: even)
CLIP_LINES = {}        # opt-in (board v3b): sid -> (who, text, (x, y) of the head on the 540 frame, on, off) in the clip:
                       # one bubble placed on the window's first frame, its layer laid on every frame of the window
TIMES_OUT = [None]     # opt-in (board v3): write each shot's (start, length) as the board placed it
SOUND_EXTRA = []       # opt-in (board v3): callables f(mix, st, SR) adding a clip's sound or a bed
SPLIT = {"1.2": ["drop", "fire", "out"]}          # 1.2's three keys: the bill falls from his hand, the hem on fire, stamped out (review 19 Dec: show the cause)


def _flame(c, x, y, h):
    for dx, hh, col in ((-4, h, (1, 0.55, 0.1)), (3, h * 1.2, (1, 0.8, 0.2))):
        c.set_source_rgb(*col); c.move_to(x + dx - 5, y); c.curve_to(x + dx - 6, y - hh * 0.5, x + dx, y - hh * 0.7, x + dx, y - hh)
        c.curve_to(x + dx + 2, y - hh * 0.5, x + dx + 6, y - hh * 0.4, x + dx + 5, y); c.fill()


def _cigar(c, x, y, lit=True):
    c.save(); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_source_rgb(0.35, 0.2, 0.1); c.set_line_width(4.0); c.move_to(x, y); c.line_to(x + 14, y + 2); c.stroke()
    if lit:
        c.set_source_rgb(1, 0.45, 0.1); c.arc(x + 15, y + 2, 2.2, 0, 6.3); c.fill()
        c.set_source_rgba(0.6, 0.6, 0.6, 0.6); c.set_line_width(1.2); c.move_to(x + 15, y); c.curve_to(x + 12, y - 10, x + 20, y - 16, x + 15, y - 26); c.stroke()
    c.restore()


def _spray(c, x, y, dx):
    c.save()
    for i in range(14):
        a = i / 13.0
        c.set_source_rgba(0.95, 0.97, 1.0, 0.55 - 0.3 * a)
        c.arc(x + dx * (12 + 70 * a), y + 18 * a + math.sin(i * 1.7) * 6, 5 + 14 * a, 0, 6.3); c.fill()
    c.restore()


def _smoke(c, alpha=0.35):
    c.save(); c.set_source_rgba(0.25, 0.24, 0.24, alpha); c.rectangle(-200, -200, 1400, 1000); c.fill(); c.restore()


def _shoes(c, x, f):
    for dx in (-12, 10):
        c.set_source_rgb(0.12, 0.1, 0.1); c.save(); c.translate(x + dx, f - 4); c.scale(12, 5); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()
    c.save(); c.set_source_rgba(0.5, 0.5, 0.5, 0.6); c.set_line_width(1.5)
    for dx in (-12, 10):
        c.move_to(x + dx, f - 10); c.curve_to(x + dx - 4, f - 22, x + dx + 5, f - 30, x + dx, f - 44); c.stroke()
    c.restore()
    c.set_source_rgb(0.25, 0.2, 0.05); c.arc(x + 34, f - 4, 6, 0, 6.3); c.fill()                 # the burnt wad
    c.set_source_rgb(0.75, 0.6, 0.1); c.arc(x + 32, f - 6, 2.5, 0, 6.3); c.fill()


def _burst(c, x, y):
    c.save()
    for r, col in ((90, (1, 0.85, 0.3)), (60, (1, 0.55, 0.1)), (32, (1, 1, 0.85))):
        c.set_source_rgb(*col); c.move_to(x + r, y)
        for i in range(1, 25):
            a = i * math.pi / 12; rr = r * (1.0 if i % 2 else 0.55)
            c.line_to(x + rr * math.cos(a), y + rr * math.sin(a))
        c.close_path(); c.fill()
    c.restore()


def props(sid, heads):
    """per-shot sketch props, in world coords, drawn over the cast. heads: who -> rig dict (head, hands)."""
    def draw(c):
        h = heads
        if sid in ("2.3", "2.4", "5.3", "5.4", "7.1", "7.2") and "Don" in h:
            (lx, ly), (rx, ry) = h["Don"]["hands"]
            _paper(c, (lx + rx) / 2, (ly + ry) / 2 - 6, 26, 32, text="OFFER\nUptimeZ" if sid != "7.1" else "APPROVED")
        if sid == "2.3" and "Client" in h:
            hx, hy = h["Client"]["hands"][1]; _paper(c, hx + 6, hy - 6, 22, 28, 0.2, text="OFFER")
        if sid == "4.1" and "Sofía" in h and not CARD_OWN.get("4.1"):
            hx, hy = h["Sofía"]["hands"][1]
            c.set_source_rgb(0.95, 0.95, 1); c.rectangle(hx - 4, hy - 26, 18, 12); c.fill()
            c.select_font_face(kit.FONT, 0, 1); c.set_font_size(5); c.set_source_rgb(0.1, 0.2, 0.6); c.move_to(hx - 2, hy - 18); c.show_text("HR")
        if sid == "9.1" and "Sofía" in h:
            hx, hy = h["Sofía"]["hands"][1]
            c.set_source_rgb(0.95, 0.95, 1); c.rectangle(hx - 4, hy - 26, 18, 12); c.fill()
            _paper(c, 430, 405, 22, 28, 0.25, text="APPROVED")
        if sid in ("9.3", "9.4") and "Pam" in h:
            hx, hy = h["Pam"]["hands"][1]
            c.set_source_rgb(0.85, 0.1, 0.1); c.rectangle(hx - 6, hy - 22, 12, 30); c.fill()
            _spray(c, hx - 6, hy - 16, -1)
        if sid == "9.2":
            _shoes(c, 780, 500)
        if sid == "8.1":
            _burst(c, 802, 330)
        if MACHINE_STATE[sid] == "destroyed" and sid not in ("8.1", "8.2"):
            _smoke(c, 0.18)
        for f_ in PROPS_EXTRA:
            f_(c, sid, h)
    return draw


MACHINE_STATE = {}


def room_key(sid):
    """the shot plan's room still, cast in colour (not silhouettes), sketch props over them."""
    cam_name, _, cast, _ = P.SH[sid]
    cam = CAM_OVERRIDE.get(sid, P.CAMS[cam_name][0])
    keep, kv2, kst = S.pam, S.PROPS_V2[0], dict(S.PROPS_STATE)
    S.pam = lambda k: None
    needle = {"ok": "green", "amber": "orange", "red": "red", "destroyed": "red", "—": "green"}[MACHINE_STATE[sid]]
    S.PROPS_V2[0] = True; S.PROPS_STATE.update(chair="none", tag="TOMORROW", needle=needle)
    try:
        base = P._still_with_cord(cam, sid)
    finally:
        S.pam, S.PROPS_V2[0] = keep, kv2; S.PROPS_STATE.clear(); S.PROPS_STATE.update(kst)
    import canon_hands
    c = cairo.Context(base); k = kit.Ctx(c, 0)
    heads = {}
    c.save(); R.view(c, *cam)
    if MACHINE_STATE[sid] == "destroyed":
        c.set_source_rgba(0.08, 0.07, 0.07, 0.94); c.rectangle(752, 300, 100, 80); c.fill()
    with canon_hands.people():
        for who, mark, look in sorted(cast, key=lambda w: P.M[w[1]][1]):
            heads[who] = P._cast_fn(who, mark, look)(k) or {}
    props(sid, heads)(c)
    c.restore()
    if sid == "8.2":
        c.set_source_rgba(1, 1, 1, 0.85); c.paint()
    return base, heads, cam


def terrace_key(sid):
    import tr_set
    import canon_hands
    cam_name = P.SH[sid][0]
    cam, _ = tr_set.CAMS[cam_name]
    if sid == "10.2":
        return P._from_png(os.path.join(P.GEM, "t0_smoke16_00.png")), {"Father": {"head": None, "screen": (108, 437)}}, cam
    base = tr_set.still(cam)
    c = cairo.Context(base); k = kit.Ctx(c, 0)
    heads = {}
    c.save(); R.view(c, *cam)
    with canon_hands.people():
        for who, fn in tr_set.CAST.get(cam_name, []) if cam_name != "T1" else [("Father", tr_set.CAST["T1"][0][1])]:
            heads[who] = fn(k) or {}
    fh = heads.get("Father", {})
    if fh.get("hands"):
        (lx, ly), (rx, ry) = fh["hands"]
        hx, hy = fh["head"]
        if sid in ("1.1b", "1.3"):
            _cigar(c, hx + 6, hy + 14, lit=True)
        if sid == "1.1b":
            _paper(c, rx + 4, ry - 22, 18, 22, 0.3, text="$80\nUNPAID", burning=True)
        if sid == "1.2":
            _cigar(c, hx + 6, hy + 14, lit=True)
            ch = heads.get("Client", {})
            if ch.get("hands"):
                cx_ = ch["head"][0]
                if PHASE[0] == "drop":                       # the cause first: the burning bill leaves Father's hand
                    tx, ty = cx_ - 16, 452
                    mx, my = rx + (tx - rx) * 0.55, ry + (ty - ry) * 0.55
                    c.set_source_rgba(0.35, 0.35, 0.35, 0.8); c.set_line_width(1.6); c.set_dash([5, 4])
                    c.move_to(rx + 4, ry + 4); c.curve_to(rx + 30, ry + 30, mx - 10, my - 30, mx, my - 12); c.stroke()
                    c.set_dash([])
                    _paper(c, mx, my, 18, 22, 0.6, text="$80\nUNPAID", burning=True)
                elif PHASE[0] == "fire":                     # the hem catches: flames at his shoe
                    _paper(c, cx_ - 16, 452, 16, 10, 0.1, text=None, burning=True)
                    for dx in (-24, -12):
                        _flame(c, cx_ + dx, 430, 22)
                else:                                         # stamped out: the flat paper, a puff
                    c.set_source_rgb(0.15, 0.13, 0.12); c.rectangle(cx_ - 26, 452, 22, 6); c.fill()
                    c.set_source_rgba(0.6, 0.6, 0.6, 0.7)
                    for i, (dx, dy, rr) in enumerate(((-18, 420, 9), (-10, 404, 12), (-20, 386, 10))):
                        c.arc(cx_ + dx, dy, rr, 0, 6.3); c.fill()
    c.restore()
    return base, heads, cam


def key_image(sid):
    cam_name = P.SH[sid][0]
    if cam_name in ("T0", "T1"):
        return terrace_key(sid)
    if cam_name in ("EXT_W", "CCTV"):
        return P.shot_still(sid), {}, None
    return room_key(sid)


def screen_head(who, heads, cam):
    hd = heads.get(who)
    if not hd:
        return None
    if hd.get("screen") and hd.get("head") is None:
        x, y = hd["screen"]; return (x, y, RAD[who] * 1.95)
    hx, hy = hd["head"]
    return (270 + (hx - cam[0]) * cam[2], 480 + (hy - cam[1]) * cam[2], RAD[who] * cam[2])


def bubble(img, text, who, heads, cam):
    head = screen_head(who, heads, cam)
    if head is None:
        return None, ["no head for %s" % who]
    others = [h for h in (screen_head(w, heads, cam) for w in heads if w != who) if h]
    mono = who == "robot"
    hx, hy, r = head
    tries = ([(None, False), (None, True)] if who not in ("Don", "robot") else []) + [((hx, hy - r * 1.05), True)]
    faults = []
    av = [speech_gate.RAIL] + (AVOID[CUR_SID[0]](heads, cam) if CUR_SID[0] in AVOID else [])
    for above, top in tries:
        im = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
        cc = cairo.Context(im); cc.set_source_surface(img, 0, 0); cc.paint()
        before = speech_gate.snapshot(im)
        k = kit.Ctx(cairo.Context(im), 0)
        speech.ROBOT[0] = mono; speech.TOP_FIRST[0] = top
        try:
            box, tip = speech.draw(k, text, head, above=above, mono=mono, name=NAMES[who], others=others,
                                   avoid=av)
        finally:
            speech.ROBOT[0] = False; speech.TOP_FIRST[0] = False
        faults = speech_gate.check(im, box, tip, others + [head], above=above, before=before, avoid=av,
                                   fill=speech.TINT if mono else None) if tip is not None else []
        if not faults:
            return im, []
    return None, faults


def tag(img):
    c = cairo.Context(img); c.select_font_face(kit.FONT, 0, 0); c.set_font_size(13)
    c.set_source_rgba(0.95, 0.95, 0.95, 0.9); c.rectangle(8, 8, 196, 20); c.fill()
    c.set_source_rgb(0.3, 0.3, 0.3); c.move_to(14, 23); c.show_text(TAG)


def sound(tm, total):
    mix = np.zeros(int((total + 1) * SR), dtype=np.float32)
    import soundfile as sf
    for s in tm["shots"]:
        for ln in s["lines"]:
            w, sr = sf.read(os.path.join(VOX, "%s_%s.wav" % (ln["id"], ln["take"])))
            assert sr == SR, (ln["id"], sr)       # never mix a take at the wrong rate again
            i = int((s["t"] + ln["at"]) * SR); mix[i:i + len(w)] += w.astype(np.float32)[:max(0, len(mix) - i)]
    st = {s["shot"]: s for s in tm["shots"]}
    # the opening (Tomas, 19 Dec): only the match and the burning paper. A strike + flare at 1.1b; the paper crackles
    # from 1.1b to 1.2's stamp (its second key) and is cut dead there: no whoomp, no stamp, no hiss
    rng = np.random.default_rng(5)
    m0 = int(st["1.1b"]["t"] * SR); nm = int(0.35 * SR); tt = np.arange(nm) / SR
    if "1.1b" in DROP:                                       # the bill is already burning at frame 0: no match
        nm = 0; tt = np.arange(0) / SR
    if nm:
        scr = rng.normal(0, 1, nm) * np.where(tt < 0.06, 0.5, 0.18 * np.exp(-(tt - 0.06) / 0.08))
        scr = np.convolve(scr, [1, -0.9], "same")                 # bright: a match head, not a thud
        mix[m0:m0 + nm] += scr.astype(np.float32) * 0.5
    c0 = int((0.05 if "1.1b" in DROP else st["1.1b"]["t"] + 0.12) * SR)
    c1 = int((STAMP_AT[0] if STAMP_AT[0] is not None else st["1.2"]["t"] + st["1.2"]["len"] * 2 / 3) * SR)   # the stamp
    nc = c1 - c0
    crack = np.zeros(nc)
    for i in rng.integers(0, nc - 200, int(nc / SR * 55)):        # ~55 tiny pops a second
        k = rng.integers(40, 160); crack[i:i + k] += rng.normal(0, 1, k) * np.exp(-np.arange(k) / (k / 4)) * rng.uniform(0.2, 1)
    crack += np.convolve(rng.normal(0, 0.06, nc), np.ones(30) / 30, "same")   # the soft burn under the pops
    mix[c0:c1] += (crack * 0.45).astype(np.float32)
    t0, t1 = st["3.1"]["t"], st["7.3"]["t"]
    n = int((t1 - t0) * SR); tt = np.arange(n) / SR
    f = 180 + 260 * (tt / (t1 - t0)) ** 1.5
    whine = 0.035 * (0.4 + 0.6 * tt / (t1 - t0)) * np.sin(2 * np.pi * np.cumsum(f) / SR)
    mix[int(t0 * SR):int(t0 * SR) + n] += whine.astype(np.float32)
    b0 = int(st["8.1"]["t"] * SR); nb = int(0.9 * SR)
    rng = np.random.default_rng(17)
    bang = rng.normal(0, 1, nb) * np.exp(-np.arange(nb) / (0.18 * SR)) * 0.55
    if "bang" not in NO_SYNTH:
        mix[b0:b0 + nb] += bang.astype(np.float32)
    r0 = int(st["9.1"]["t"] * SR); nr = int(2.0 * SR)
    ring = 0.025 * np.sin(2 * np.pi * 3200 * np.arange(nr) / SR) * np.exp(-np.arange(nr) / (0.9 * SR))
    if "ring" not in NO_SYNTH:
        mix[r0:r0 + nr] += ring.astype(np.float32)
    for f_ in SOUND_EXTRA:
        f_(mix, st, SR)
    peak = np.abs(mix).max()
    if peak > PEAK_CAP[0]:
        mix *= PEAK_CAP[0] / peak
    return mix


def main():
    speech.series_look()
    os.makedirs(WORK, exist_ok=True)
    tm = json.load(open(TIMING))
    for x in tm["shots"]:
        for ln_ in x["lines"]:
            if ln_["id"] in LINE_AT:
                ln_["at"] = LINE_AT[ln_["id"]]
    for sid_, new in LEN_OVERRIDE.items():
        sh_ = next(x for x in tm["shots"] if x["shot"] == sid_)
        d_ = new - sh_["len"]
        for x in tm["shots"]:
            if x["t"] > sh_["t"] + 1e-6:
                x["t"] += d_
        sh_["len"] = new; tm["total"] += d_
    import bb_scenes as b
    b.times()
    P.SCRIPT_CAM.update({s["id"]: s["cam"] for s in b.S})
    order = list(P.SH)
    for sid in order:
        k_ = order.index(sid)
        MACHINE_STATE[sid] = ("ok" if k_ < order.index("3.1i") else "amber" if k_ < order.index("5.5")
                              else "red" if k_ < order.index("8.1") else "destroyed")
        P.MACHINE[sid] = MACHINE_STATE[sid]
    for sid in ("1.1a", "1.1b", "1.2", "1.3", "10.1", "10.2"):
        MACHINE_STATE[sid] = "—"; P.MACHINE[sid] = "—"
    segs, faults, report = [], [], []
    def _take(sid, clip, a_, b_):                            # a Runway take plays as this shot; later shots move by
        sh = next(x for x in tm["shots"] if x["shot"] == sid)    # the change (the timing file is not edited)
        delta = (b_ - a_) - sh["len"]
        for x in tm["shots"]:
            if x["t"] > sh["t"] + 1e-6:
                x["t"] += delta
        sh["len"] = b_ - a_
        tm["total"] += delta
        fr = os.path.join(WORK, "rw_" + sid); os.makedirs(fr, exist_ok=True)
        for f_ in os.listdir(fr):
            os.remove(os.path.join(fr, f_))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(a_), "-t", str(b_ - a_), "-i", clip,
                        "-vf", "fps=%d,scale=540:960" % FPS, os.path.join(fr, "%04d.png")], check=True)
        RW_FRAMES[sid] = sorted(os.path.join(fr, f_) for f_ in os.listdir(fr))
        return sh
    for sid in DROP:                                         # a shot the takes replace: no time, no frames
        sh = next(x for x in tm["shots"] if x["shot"] == sid)
        for x in tm["shots"]:
            if x["t"] > sh["t"] + 1e-6:
                x["t"] -= sh["len"]
        tm["total"] -= sh["len"]; sh["len"] = 0.0
    for sid, (clip, a_, b_, stamp) in RUNWAY.items():
        sh = _take(sid, clip, a_, b_)
        if stamp is not None:
            STAMP_AT[0] = sh["t"] + (stamp - a_)
    for s in tm["shots"]:
        sid, t0, ln = s["shot"], s["t"], s["len"]
        if sid in RW_FRAMES and sid in CLIP_LINES:          # a line said in a clip: its bubble on those frames
            who, text, (hx_, hy_), on_, off_ = CLIP_LINES[sid][:5]
            others_ = CLIP_LINES[sid][5] if len(CLIP_LINES[sid]) > 5 else {}
            fr_ = RW_FRAMES[sid]
            i0, i1 = int(on_ * FPS), min(len(fr_), int(off_ * FPS))
            first = cairo.ImageSurface.create_from_png(fr_[i0])
            hd_ = {who: {"screen": (hx_, hy_), "head": None}}
            hd_.update({w: {"screen": xy, "head": None} for w, xy in others_.items()})
            im_, fb = bubble(first, text, who, hd_, None)
            report.append((sid, who, text, "ok (clip)" if not fb else fb))
            if fb:
                faults += [(sid, x) for x in fb]
            else:
                import numpy as _np
                from PIL import Image as _I
                a0 = _np.asarray(_I.open(fr_[i0]).convert("RGB")).astype(int)
                im_.write_to_png(os.path.join(WORK, "cb_%s.png" % sid))
                b0 = _np.asarray(_I.open(os.path.join(WORK, "cb_%s.png" % sid)).convert("RGB")).astype(int)
                m_ = _np.abs(b0 - a0).max(axis=2) > 6
                for j in range(i0, i1):
                    fj = _np.asarray(_I.open(fr_[j]).convert("RGB")).copy()
                    fj[m_] = b0[m_]
                    _I.fromarray(fj.astype(_np.uint8)).save(fr_[j])
        if sid in RW_FRAMES and sid in CLIP_OVERLAY:
            from PIL import Image as _I
            png_, (ox_, oy_), on_, off_ = CLIP_OVERLAY[sid]
            card_ = _I.open(png_).convert("RGBA")
            for j in range(int(on_ * FPS), min(len(RW_FRAMES[sid]), int(off_ * FPS))):
                fj = _I.open(RW_FRAMES[sid][j]).convert("RGBA"); fj.alpha_composite(card_, (int(ox_), int(oy_)))
                fj.convert("RGB").save(RW_FRAMES[sid][j])
        if sid in RW_FRAMES:                                 # the take's own frames, one per board frame
            for p_ in RW_FRAMES[sid]:
                segs.append((p_, 1.0 / FPS))
            report.append((sid, "-", "(Runway take)", "%d frames, %.2f s" % (len(RW_FRAMES[sid]), ln)))
            continue
        if sid in DROP:
            continue
        phases = SPLIT.get(sid, [None])
        plains = []
        for ph in phases:
            PHASE[0] = ph or "fire"
            CUR_SID[0] = sid
            img, heads, cam = key_image(sid)
            tag(img)
            plains.append(os.path.join(WORK, "%s%s.png" % (sid, "_" + ph if ph else "")))
            img.write_to_png(plains[-1])
        # the shot's phases (its eye keys) split it evenly; a line's bubble is drawn on whichever phase is showing,
        # so a bubble and the keys run together (one phase: exactly the old cut list)
        n_ = len(plains)
        w_ = SPLIT_W.get(sid) if len(SPLIT_W.get(sid, ())) == n_ else [1.0] * n_   # opt-in: uneven keys
        starts = [t0 + ln * sum(w_[:i]) / sum(w_) for i in range(n_)]
        spans = []                                   # (on, off, [bubbled image per phase])
        for line in s["lines"]:
            who = WHO[line["who"]]
            on = t0 + line["at"]; off = min(t0 + ln, on + max(line["len"] + 0.4, 1.0))
            if sid in OFF_FRAME and line["id"] not in ON_FRAME_LINES:
                report.append((sid, who, line["text"], "off frame, no bubble")); continue
            ims, bad = [], []
            for pi, p0 in enumerate(plains):
                im, fb = bubble(cairo.ImageSurface.create_from_png(p0), line["text"], who, heads, cam)
                bad += [x for x in fb if x not in bad]
                hb = os.path.join(WORK, "%s_%s%s.png" % (sid, line["id"], "" if n_ == 1 else "_%d" % pi))
                im.write_to_png(hb); ims.append(hb)
            report.append((sid, who, line["text"], "ok" if not bad else bad))
            if bad:
                faults += [(sid, x) for x in bad]; continue
            spans.append((on, off, ims))
        marks = sorted(set(starts + [a for a, _, _ in spans] + [b for _, b, _ in spans if b < t0 + ln - 1e-3]))
        for i, ta in enumerate(marks):
            tb = marks[i + 1] if i + 1 < len(marks) else t0 + ln
            if tb - ta <= 1e-3:
                continue
            pi = max(j for j, st_ in enumerate(starts) if st_ <= ta + 1e-6)
            img_ = plains[pi]
            for on, off, ims in spans:               # the later line wins where two overlap
                if on <= ta + 1e-6 and ta < off - 1e-6:
                    img_ = ims[pi]
            if segs and segs[-1][0] == img_:
                segs[-1] = (img_, segs[-1][1] + tb - ta)
            else:
                segs.append((img_, tb - ta))
    for r in report:
        print("  %-5s %-7s %-30s %s" % r)
    if faults:
        for f in faults:
            print("FAIL", *f)
        return False
    total = tm["total"]
    if TIMES_OUT[0]:
        d_ = {x["shot"]: (x["t"], x["len"]) for x in tm["shots"]}
        d_["_total"] = (total, 0)
        json.dump(d_, open(TIMES_OUT[0], "w"))
    wav = os.path.join(WORK, "sound.wav")
    mix = sound(tm, total)
    with wave.open(wav, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(mix[:int(total * SR)], -1, 1) * 32767).astype(np.int16).tobytes())
    if KEY_MOUTHS:
        segs = _key_mouths(segs, tm)
    lst = os.path.join(WORK, "list.txt")
    with open(lst, "w") as f:
        acc, frames = 0.0, 0
        for p_, dur in segs:
            acc += dur; n = max(1, round(acc * FPS) - frames); frames += n
            f.write("file '%s'\nduration %.5f\n" % (p_, n / FPS))
        f.write("file '%s'\n" % segs[-1][0])
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", wav,
                    "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                    "-c:a", "aac", "-b:a", "160k", "-shortest", OUT], check=True)
    print("wrote", OUT, "| %d segments, %.1f s" % (len(segs), total))
    return True


def _key_mouths(segs, tm):
    """the segments as frames; over each KEY_MOUTHS line, its frame again with the mouth open by the take's loudness"""
    import bb_shot13 as S13
    frames, acc = [], 0.0
    for p_, dur in segs:
        acc += dur
        frames += [p_] * max(0, round(acc * FPS) - len(frames))
    for x in tm["shots"]:
        for ln in x["lines"]:
            if ln["id"] not in KEY_MOUTHS:
                continue
            (mx, my), mw, mh = KEY_MOUTHS[ln["id"]]
            i0 = int(round((x["t"] + ln["at"]) * FPS)); n = int(round((ln["len"] + 0.2) * FPS))
            env = S13.envelope(os.path.join(VOX, "%s_%s.wav" % (ln["id"], ln["take"])), n, 0.0)
            for j in range(n):
                k = i0 + j
                if k >= len(frames) or env[j] <= 0:
                    continue
                im = cairo.ImageSurface.create_from_png(frames[k]); c = cairo.Context(im)
                S13.MOUTH["_k"] = ((mx, my), mw, mh)
                S13.mouth(c, "_k", float(env[j]))
                q = os.path.join(WORK, "km_%s_%03d.png" % (ln["id"], j)); im.write_to_png(q); frames[k] = q
    out = []
    for p_ in frames:
        if out and out[-1][0] == p_:
            out[-1] = (p_, out[-1][1] + 1.0 / FPS)
        else:
            out.append((p_, 1.0 / FPS))
    return out


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
