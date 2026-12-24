"""Approved. (E16): the rough cut v1 (21 Dec, stage 8; Tomas "darom" after Act VII v3 and the 2.5 / 5.1 restaging).

Picture: the seven acted acts' frames joined as rendered (Acts I-VII: rv_film4_act1..7, 540x960, 30 fps).
Lines: the 15 picked takes (rv_timing_v5's picks) at the acting sheets' times (each act's SHOTS; 3.3's panel at
PANEL_AT, 5.1's "Yes." at its screen's glow), dry. Bubbles: the series' (speech.draw + speech_gate via
rv_talkboard2.bubble) on the frame where the line starts, held to the line's end + 0.4 s (at least 1.0 s), never past
its shot's cut; a line that runs over a cut gets its bubble again in the next shot. The panel's line has no bubble.
Effects: script v9's sound column, synthesized (da_animatic's synths), at the acting sheets' beats. A room tone made
to loop (its end crossfaded into its start: the seam has no step). Mastered as bp_sound (-15 LUFS, TP <= -1).

  python3 rv_roughcut.py        ->  ../the-review/rv_roughcut_v1.mp4 (540) and rv_roughcut_v1_x2.mp4 (played twice)
"""
import importlib
import json
import os
import shutil
import subprocess
import sys

import numpy as np
import soundfile as sf
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.join(HERE, "..", "the-review")
FPS, SR = 30, 48000
V = "v12b"
AVOID = {}                        # v9: the "Thank you, Dad." avoid (318, 445, 425, 505): no place found, 2 tries; open   # v9 (outside review 2): "Thank you, Dad." off the Client's arm and mug
WORK = "/tmp/rv_roughcut"
ACTS = [(1, "/tmp/rv_act1"), (2, "/tmp/rv_act2"), (3, "/tmp/rv_act3"), (4, "/tmp/rv_act4"), (5, "/tmp/rv_act5"),
        (6, "/tmp/rv_act6_v7"), (7, "/tmp/rv_act7_v3")]
EXTRA_LINES = [("3.3", "3.3", None, "3.3", None), ("5.1", "5.1", 0.30, "5.1", "robot")]   # (shot, key, at, , who)

import da_animatic as DA                                        # noqa: E402  the episode-15 synths
import bp_sound as BS                                           # noqa: E402  room tone and the master


def sfx():
    """(shot, offset s, buffer, gain): script v9's sound column at the acting sheets' beats"""
    S = DA
    servo = lambda sec, f0, f1, g: g * (S._sweep(f0, f1, sec, sec) * 0.6 + 0.4 * S._lp(S._noise(sec), 30)[:int(sec * SR)])
    chime = lambda: S.seq((0, 0.45 * S._tone(1320, 0.5, 0.25)), (0.14, 0.45 * S._tone(990, 0.6, 0.3)))
    buzz = lambda: 0.35 * np.sign(np.sin(2 * np.pi * 110 * np.arange(int(0.28 * SR)) / SR)) * S._env(int(0.28 * SR), 0.01, 0.2)
    blip = lambda: 0.3 * S._tone(1800, 0.07, 0.03)

    def roll(sec, g):                                         # casters on the floor: a low rumble, rising then fading
        n = int(sec * SR)
        return g * S._lp(S._noise(sec), 18)[:n] * S._env(n, 0.05, sec * 0.5)

    def creak(sec, g):                                        # leather / a chair: a slow, slightly rough sweep
        return g * (S._sweep(190, 140, sec, sec * 0.8) * 0.8 + 0.2 * S._lp(S._noise(sec), 40)[:int(sec * SR)])

    def bed(sec):                                             # a fridge-like hum: 55 Hz + 110 Hz, soft in and out
        n = int(sec * SR)
        tt = np.arange(n) / SR
        env = np.minimum(1.0, np.minimum(tt / 0.4, (sec - tt) / 0.6))   # flat, 0.4 s in and 0.6 s out
        return 0.025 * (np.sin(2 * np.pi * 55 * tt) + 0.5 * np.sin(2 * np.pi * 110 * tt)) * env
    return [
        ("1.1a", 0.05, servo(0.30, 320, 380, 0.25), 1.0),                 # a soft servo (the gripper)
        ("1.1c", 0.45, S.click(1400, 0.015), 0.8),                       # the lever's click
        ("1.1b2", 0.00, S.thud(), 1.0),                                  # the thud
        ("1.4a", 0.10, 0.5 * S.heels(3, 0.36), 1.0),                     # the steps, then the shoes stop
        ("1.4b", 0.10, S.click(1200, 0.02), 1.0),                        # the chair clacks down (v11: on its landing)
        ("1.4b", 0.20, S._sweep(180, 140, 0.4, 0.3) * 0.3, 1.0),         # and rocks
        ("1.7b", 0.05, S.noise_burst(0.06, 2, 0.01), 0.8),               # tag flick
        ("2.1", 0.12, 0.35 * S.noise_burst(0.2, 20, 0.12), 1.0),         # a cushion's puff
        ("2.3", 0.00, servo(0.45, 420, 300, 0.3), 1.0),                  # a servo whine down
        ("2.4", 0.10, blip(), 1.0),                                      # a soft blip
        ("2.5i", 0.27, S.click(2600, 0.01), 0.7),                        # the clip lets go
        ("2.5", 0.08, S.click(3000, 0.008), 0.5),                        # a pin's click
        ("2.6", 0.30, 0.4 * S._sweep(1400, 700, 0.12, 0.08), 1.0),       # a drip
        ("2.6", 0.90, 0.35 * S._tone(440, 0.25, 0.4), 1.0),              # a flat beep: NOTED.
        ("3.2", 0.30, 0.6 * S.thud(160), 1.0),                           # a plastic clunk
        ("3.3", 0.10, chime(), 1.0),                                     # a polite chime
        ("3.4b", 0.08, 0.35 * S.click(900, 0.015), 1.0),                 # v6: the blind finger taps the panel (miss)
        ("3.4b", 0.24, 0.35 * S.click(900, 0.015), 1.0),                 # and again, past it
        ("3.4b", 0.52, S.click(1800, 0.02), 1.0),                        # the button's click (Act III v3: the grope)
        ("3.4b", 0.64, 0.5 * S.beep(), 1.0),                             # a beep; the needle to red at 0.62
        ("3.7a", 0.00, 0.4 * S.noise_burst(0.5, 2, 0.4), 1.0),           # hiss
        ("3.7c", 0.05, 0.5 * S.thud(220), 1.0),                          # a soft catch, no smash
        ("5.2", 0.00, servo(0.55, 280, 380, 0.35), 1.0),                 # v3: it rolls in (a servo, rising)
        ("5.2", 0.55, 0.5 * S.thud(140), 1.0),                           # it brakes: a small clunk
        ("5.2", 0.60, S.pings(3, 1800, 2600, 0.05) * 0.5, 1.0),          # v4: the printer in jerks, as the paper: a twitch,
        ("5.2", 0.64, S.pings(6, 1800, 2600, 0.10) * 0.6, 1.0),          # 25 %,
        ("5.2", 0.78, S.pings(6, 1800, 2600, 0.10) * 0.6, 1.0),          # 65 %,
        ("5.2", 0.88, S.pings(5, 1800, 2600, 0.08) * 0.6, 1.0),          # the floor,
        ("5.2", 0.97, 0.35 * S.noise_burst(0.12, 3, 0.06), 1.0),         # it lands (paper),
        ("5.2", 1.06, S.pings(3, 2200, 2800, 0.04) * 0.7, 1.0),          # and one more, unexpected
        ("5.3", 0.20, 0.5 * S.noise_burst(0.3, 2, 0.15), 1.0),           # a tear
        ("5.6", 0.00, blip(), 1.0), ("5.8", 0.00, blip(), 1.0),          # blips
        ("5.9", 0.08, S._sweep(200, 150, 0.4, 0.3) * 0.35, 1.0),         # the chair creaks now
        ("6.1", 0.15, chime(), 1.0),                                     # the same polite chime as 3.3
        ("6.2", 0.30, buzz(), 1.0),                                      # a soft refusal buzz
        ("6.9", 0.40, servo(0.50, 260, 360, 0.35), 1.0),                 # a long servo whine
        ("6.10a", 0.45, S.noise_burst(0.06, 2, 0.01), 0.8),              # tag flick
        ("6.10b", 0.00, S.click(1200, 0.02), 1.0),                       # chair clack
        ("6.10b", 0.30, 0.4 * S.heels(2, 0.3), 1.0),                     # steps
        ("7.1a", 0.10, 0.35 * S.noise_burst(0.15, 3, 0.08), 1.0),        # paper
        ("7.1b", 0.05, 0.3 * S.noise_burst(0.2, 12, 0.15), 1.0),         # a shoe scrape
        ("7.1b", 0.45, S.click(2200, 0.01), 0.9),                        # a precise click
        ("7.1b", 0.48, S._sweep(160, 120, 0.35, 0.25) * 0.3, 1.0),       # expensive leather creak
        ("7.1b", 0.90, 0.3 * S.noise_burst(0.15, 3, 0.08), 1.0),         # paper
        ("7.2", 0.15, servo(0.70, 300, 340, 0.15), 1.0),                 # a subtle servo
        ("7.2", 1.28, 0.35 * S._tone(4200, 0.04, 0.008), 1.0),           # a dry metal tik (the grip, not the press)
        # v9 (outside review 2, "it sounds like an animatic"): five physical sounds and a bed under the realisation
        ("1.1b1", 0.00, roll(0.55, 0.30), 1.0),                          # the throne's casters roll
        ("1.1c", 0.47, 0.45 * S.thud(320), 1.0),                         # the lever's mechanism (with its click)
        ("7.2", 1.32, 0.35 * S.thud(320), 1.0),                          # the same mechanism as it grips: into the seam
        ("1.4b", 0.11, S.pings(2, 3000, 3600, 0.04) * 0.40, 1.0),        # the folding chair's metal
        ("6.10b", 0.02, S.pings(2, 3000, 3600, 0.04) * 0.40, 1.0),       # and folded again
        ("2.1", 0.02, creak(0.35, 0.28), 1.0),                           # Father has just sat: his chair creaks
        ("5.3", 0.55, 0.22 * S.noise_burst(0.30, 3, 0.18), 1.0),         # the invoice's paper
        ("5.4", 0.10, 0.22 * S.noise_burst(0.30, 3, 0.18), 1.0),         # into the pocket
        ("6.1", 0.05, creak(0.40, 0.30), 1.0),                           # the throne's leather under the robot
        ("6.9", 0.45, creak(0.35, 0.28), 1.0),                           # and as it gets up
        ("6.3a", 0.00, bed(5.70), 1.0),                                  # a low room hum under the silence (6.3a-6.8)
        ("6.5", 0.04, 0.45 * S._tone(3600, 0.035, 0.006), 1.0),          # the finger stops: a dry tick
        ("6.6", 0.30, 0.20 * S._tone(2400, 0.03, 0.006), 1.0),           # his eyes jump to the crown: a softer tick
    ]


def timeline(check=True):
    """shot -> (act, film start, length); the acts' frame folders checked against their SHOTS"""
    out, t, acts = {}, 0.0, []
    for a, d in ACTS:
        m = importlib.import_module("rv_film4_act%d" % a)
        want = sum(int(round(x[1] * FPS)) for x in m.SHOTS)
        n = len([f for f in os.listdir(d) if f.endswith(".png")]) if check else want
        assert n == want, "act %d: %d frames in %s, its SHOTS want %d" % (a, n, d, want)
        f0 = int(round(t * FPS))
        for sid, dur, lines in m.SHOTS:
            out[sid] = (a, t, dur, lines)
            t += dur
        acts.append((a, d, m, f0, n))
    return out, acts


def lines_of(tl):
    import rv_film4_act1 as F
    F._picks()
    meta = json.load(open(os.path.join(HERE, "rv_voices", "takes7", "takes_v7.json")))
    rows = []                                             # (shot, key, film time of the line's start, who, segment start)
    for sid, (a, t0, dur, lines) in tl.items():
        for key, at, who in lines:
            rows.append((sid, key, t0 + at, who))
    for sid, key, at, _, who in EXTRA_LINES:
        a, t0, dur, _ = tl[sid]
        if at is None:
            import rv_film4_act3 as F3
            at = F3.PANEL_AT
        rows.append((sid, key, t0 + at, who))
    return rows, meta, F.PICK


def voices(rows, meta, pick, total):
    import rv_talkboard2 as T2
    mix = np.zeros(int(total * SR) + SR)
    seen = set()
    for sid, key, t, who in sorted(rows, key=lambda r: r[2]):
        if key in seen or t < tl_start(sid) - 1e-6:
            continue
        seen.add(key)
        x, sr = sf.read(T2.wav_of(key, pick[key]))
        x = np.asarray(x, dtype=np.float64)
        if x.ndim > 1:
            x = x.mean(axis=1)
        if sr != SR:
            x = np.interp(np.arange(0, len(x), sr / SR), np.arange(len(x)), x)
        r = np.linspace(0, 1, BS.FADE); x[:BS.FADE] *= r; x[-BS.FADE:] *= r[::-1]
        i = int(round(t * SR)); mix[i:i + len(x)] += x[:len(mix) - i]
        print("  line %-11s %-6s at %6.2f s (%s)" % (key, who, t, pick[key]))
    return mix[:int(total * SR)]


TL = {}


def tl_start(sid):
    return TL[sid][1]


def effects(total):
    out = np.zeros(int(total * SR) + SR)
    for sid, off, w, g in sfx():
        i = int(round((tl_start(sid) + off) * SR))
        out[i:i + len(w)] += g * w[:len(out) - i]
    return out[:int(total * SR)]


def loop_tone(n):
    """bp_sound's room tone, its last 0.5 s crossfaded into its first: no step at the seam"""
    x = BS.room_tone(n + int(0.5 * SR))
    k = int(0.5 * SR)
    r = np.linspace(0, 1, k)
    head = x[:k] * r + x[n:n + k] * (1 - r)
    y = x[:n].copy(); y[:k] = head
    return y


def heads_at(a, m, sid, t, dur):
    """the speakers' heads in the film's own drawing of this instant (its beats), as rv_talkboard2.heads_world"""
    import contextlib
    import cairo
    import kit
    import rv_board4_act1 as A1
    import rv_night_bp as N
    import rv_set_bp as S
    import rv_talkboard2 as T2
    import rv_film4_act1 as F
    F.SHOTS[:] = m.SHOTS
    sp, ctx = getattr(m, 'beats_w6', m.beats)(sid, t, dur)
    if sp is None:
        sp = A1.SHOTS[sid]()
    import rv_cams
    sp = rv_cams.apply(sid, sp)                           # the camera map, as the film draws it
    if "file" in sp:
        return {}
    k = kit.Ctx(cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)), 0)
    cam = sp["cam"]
    with contextlib.ExitStack() as st:
        for c in ctx:
            st.enter_context(c)
        k.c.save(); S.R.view(k.c, *cam); S.PROPS_STATE.update(sp["state"])
        try:
            h = dict(sp["draw"](k) or {})
        finally:
            k.c.restore()
    if sp.get("pam_look") or "pam" in sp.get("hands", ""):
        h.setdefault("pam", N.PAM_FACE[:2])
    return {w: (270 + (v[0] - cam[0]) * cam[2], 480 + (v[1] - cam[1]) * cam[2], T2.RAD.get(w, 28.0) * cam[2])
            for w, v in h.items()}


def bubbles(rows, meta, pick, acts, frames):
    """{frame index: [(mask, layer)]}; faults list"""
    import rv_talkboard2 as T2
    import speech
    speech.series_look()
    lay, faults = {}, []
    mods = {a: m for a, d, m, f0, n in acts}
    if MASTER[0]:
        T2.RECORD[0] = []
    for sid, key, t, who in rows:
        if who is None:
            continue
        a, s0, dur, _ = TL[sid]
        on = max(s0, t)
        ln = meta[key]["len"]
        off = min(s0 + dur, max(t + ln + 0.4, t + 1.0))
        nxt = [r[2] for r in rows if r[3] and r[2] > t + 1e-6 and s0 <= r[2] < s0 + dur]
        if nxt:                                           # the next speaker's bubble in this shot takes over (v1: both
            off = min(off, min(nxt))                      # showed together for 0.15 s)
        if off - on < 0.2:
            continue
        i0 = int(round(on * FPS))
        src = frames[i0]
        heads = heads_at(a, mods[a], sid, on - s0, dur)
        out = os.path.join(WORK, "b_%s_%s.png" % (sid.replace(" ", "_"), key))
        T2.AVOID_NOW[:] = AVOID.get(sid, [])               # v9: extra rects a bubble must not cover (a hand, a prop)
        f = T2.bubble(src, out, meta[key]["text"], who, heads)
        if f and who in ("don", "robot"):                 # v2: above failed (a face in the way): beside, as the others
            f = T2._bubble(src, out, meta[key]["text"], who, heads, None)
        if f:
            faults.append((sid, key, f)); continue
        A = np.asarray(Image.open(src).convert("RGB")).astype(np.int16)
        Bb = np.asarray(Image.open(out).convert("RGB")).astype(np.int16)
        mask = (np.abs(A - Bb).max(axis=2) > 0)
        if MASTER[0]:                                     # the 1080 master: the same bubble drawn again at 2x, as RGBA
            L2 = T2.layer_2x(T2.RECORD[0][-1]); L2.flush()
            q = np.ndarray((1920, L2.get_stride() // 4, 4), np.uint8, L2.get_data())[:, :1080, :].copy()
            mask, Bb = q[:, :, 3], q[:, :, [2, 1, 0]]     # premultiplied BGRA -> alpha + premultiplied RGB
        for i in range(i0, int(round(off * FPS))):
            lay.setdefault(i, []).append((mask, Bb.astype(np.uint8)))
        print("  bubble %-7s %-11s %5.2f-%5.2f s" % (sid, key, on, off))
    return lay, faults


def main():
    global TL
    shutil.rmtree(WORK, ignore_errors=True); os.makedirs(WORK)
    TL, acts = timeline()
    frames = []
    for a, d, m, f0, n in acts:
        frames += [os.path.join(d, f) for f in sorted(os.listdir(d)) if f.endswith(".png")]
    total = len(frames) / FPS
    rows, meta, pick = lines_of(TL)
    lay, faults = bubbles(rows, meta, pick, acts, frames)
    if faults:
        for f in faults:
            print("FAIL bubble", f)
        return False
    pic = os.path.join(WORK, "pic")
    os.makedirs(pic)
    if MASTER[0]:                                         # the 1080 master: the picture from the 2x frames
        frames = [os.path.join(MASTER[0] % a, os.path.basename(f)) for (a, d, m, f0, n) in acts
                  for f in sorted(os.listdir(d)) if f.endswith(".png")]
    for i, p in enumerate(frames):
        if i in lay:
            im = np.asarray(Image.open(p).convert("RGB")).copy()
            for mask, layer in lay[i]:
                if MASTER[0]:                             # over: dst * (1 - a) + premultiplied src
                    al = mask[..., None].astype(np.uint16)
                    im = ((im.astype(np.uint16) * (255 - al) + 127) // 255 + layer).clip(0, 255).astype(np.uint8)
                else:
                    im[mask] = layer[mask]
            Image.fromarray(im).save(os.path.join(pic, "f%05d.png" % i))
        else:
            os.symlink(p, os.path.join(pic, "f%05d.png" % i))
    silent = os.path.join(WORK, "picture.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(pic, "f%05d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", silent], check=True)
    n = int(round(total * SR))
    a = voices(rows, meta, pick, total)
    a = a / max(1e-9, np.abs(a).max()) * 0.7 + 0.5 * effects(total) + loop_tone(n) * BS.TONE
    out = os.path.join(EP, "rv_roughcut_%s.mp4" % V) if not MASTER[0] else os.path.join(EP, "rv_master_%s_1080.mp4" % V)
    best = BS.master(None, a, out, picture=silent)
    print("wrote", out, "%.2f s, %d frames | %.1f LUFS, %.1f dBTP" % (total, len(frames), best[0], best[1]))
    if MASTER[0]:
        return True
    x2 = out.replace(".mp4", "_x2.mp4")
    lst = os.path.join(WORK, "x2.txt")
    open(lst, "w").write("file '%s'\nfile '%s'\n" % (out, out))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", x2],
                   check=True)
    print("wrote", x2)
    return True


MASTER = [None]      # 21 Dec, opt-in ("master" on the command line): the picture from rv_master's 2x frames
                     # (/tmp/rv_m2_act%d), the bubbles placed and gated at 540 as before and drawn again at 2x; one file


if __name__ == "__main__":
    if sys.argv[1:] == ["master"]:
        MASTER[0] = "/tmp/rv_m2_act%d"
        WORK = "/tmp/rv_master_work"
    sys.exit(0 if main() else 1)
