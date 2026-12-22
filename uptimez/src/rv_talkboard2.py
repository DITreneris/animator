"""Approved. (episode 16): the talking board v2 (15 Dec): board v4 as stills, cut to script v8's timing and the picked
takes. Method of rv_talkboard (v1): each shot's keys split its time evenly; every spoken line in the series' bubble
(speech.series_look, speech.draw, speech_gate.check: episode 15's way); the panel's line (3.3) has no bubble, its words
are its screen; no effects (no joke rests on sound). Fails (writes nothing) on a bubble the speech gate fails.

  python3 rv_talkboard2.py   ->  ../the-review/rv_talkboard_v2.mp4 (540, not committed); the bubble table on stdout
"""
import json
import os
import subprocess
import sys
import wave

import cairo
import numpy as np
from PIL import Image, ImageDraw, ImageFont

import rv_board4_all as ALL
import rv_board4_act1 as A1
import rv_board4_act6 as A6
import rv_night_bp as N
import rv_set_bp as S
import rv_board4 as B
import kit
import speech
import speech_gate

EP = B.EP
OUT = os.path.join(EP, "rv_talkboard_v2.mp4")
TIMING = [os.path.join(EP, "rv_timing_v4.json")]    # v3 (rv_talkboard3) passes its own
TAG = ["BOARD v4 · stills"]
OUT_ = [OUT]                          # None: no tag (v3: review 3 "a debug watermark")
WORK = "/tmp/rv_talkboard2"
VOX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "rv_voices")
FPS, SR = 30, 48000

KEYS = {"1.1b": ["1.1b1", "1.1b2"], "1.5": ["1.5a", "1.5b"], "1.7": ["1.7h", "1.7a", "1.7b"], "2.6": ["2.6a", "2.6b"],
        "3.7": ["3.7a", "3.7b", "3.7c", "3.7i"], "4.2b": ["4.2b a", "4.2b b"], "4.4": ["4.4a", "4.4b"],
        "7.1a": ["7.1a1", "7.1a2"], "7.1b": ["7.1b0", "7.1b1", "7.1b2"]}
WHO = {"2.5": "sofia", "1.2": "don", "1.4a_don": "don", "1.4a_father": "father", "1.4b_don": "don", "1.4b_father": "father",
       "3.3": None, "3.4": "don", "4.2": "father", "4.2b_don": "don", "4.4": "pam", "5.1": "robot", "5.8b_don": "don",
       "5.10_don": "don", "6.7b_don": "don"}
NAMES = {"don": "DON", "father": "FATHER", "pam": "PAM", "robot": "ROBOT", "sofia": "SOFÍA"}
RAD = {"don": 30.0, "father": 50 * B.F_S, "pam": 28.0, "robot": 50 * 0.48 * 1.16, "sofia": 26.0, "client": 28.0}


def meta():
    m = json.load(open(os.path.join(VOX, "takes7", "takes_v7.json")))
    return m


def wav_of(key, pick):
    for d in ("takes7", "takes"):
        p = os.path.join(VOX, d, "%s_%s.wav" % (key, pick))
        if os.path.exists(p):
            return p
    raise FileNotFoundError(key)


def heads_world(sid):
    sp = A1.SHOTS[sid]()
    if "file" in sp:
        return {}, None
    k = kit.Ctx(cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)), 0)
    cam = sp["cam"]
    k.c.save(); S.R.view(k.c, *cam); S.PROPS_STATE.update(sp["state"])
    try:
        h = dict(sp["draw"](k) or {})
    finally:
        k.c.restore()
    if sp.get("pam_look") or "pam" in sp.get("hands", ""):
        h.setdefault("pam", N.PAM_FACE[:2])
    out = {}
    for who, v in h.items():
        r = RAD.get(who, 28.0)
        out[who] = (270 + (v[0] - cam[0]) * cam[2], 480 + (v[1] - cam[1]) * cam[2], r * cam[2])
    return out, cam


AVOID_NOW = []       # opt-in: extra rects (px) a bubble must not cover in this frame (E16 v9: a hand and its mug)


def bubble(src, out, text, who, heads):
    head = heads.get(who)
    if head is None:
        return ["no head for %s in this key" % who]
    hx, hy, r = head
    mono = who == "robot"
    if who not in ("don", "robot"):                         # rules-bubbles: `side` first; where no wall, `above`
        f = _bubble(src, out, text, who, heads, None)       # (TOP_FIRST, a point of empty wall over the head)
        if not f:
            return []
        return _bubble(src, out, text, who, heads, (hx, hy - r * 1.05), top_only=True) and f
    return _bubble(src, out, text, who, heads, (hx, hy - r * 1.05))


def _bubble(src, out, text, who, heads, above, top_only=False):
    head = heads[who]
    mono = who == "robot"
    others = [h for w_, h in heads.items() if w_ != who]
    faults = None
    for top in ((True,) if top_only else (False, True)):
        im = cairo.ImageSurface.create_from_png(src)
        before = speech_gate.snapshot(im)
        k = kit.Ctx(cairo.Context(im), 0)
        speech.ROBOT[0] = mono; speech.TOP_FIRST[0] = top
        try:
            box, tip = speech.draw(k, text, head, above=above, mono=mono, name=NAMES[who], others=others,
                                   avoid=[speech_gate.RAIL] + list(AVOID_NOW))
        finally:
            speech.ROBOT[0] = False; speech.TOP_FIRST[0] = False
        faults = speech_gate.check(im, box, tip, others + [head], above=above, before=before, avoid=[speech_gate.RAIL] + list(AVOID_NOW),
                                   fill=speech.TINT if mono else None) if tip is not None else []
        if not faults:
            im.write_to_png(out)
            if RECORD[0] is not None:                       # 21 Dec (the 1080 master): the placed bubble's own call, to
                RECORD[0].append(dict(text=text, head=head, above=above, mono=mono, name=NAMES[who],   # draw it again
                                      others=others, avoid=[speech_gate.RAIL] + list(AVOID_NOW), top=top,   # at 2x
                                      box=tuple(box)))
            return []
    return faults


RECORD = [None]      # 21 Dec, opt-in: a list collects each placed bubble's speech.draw call (None = off, as before)


def layer_2x(call, scale=2):
    """the recorded bubble drawn alone on a transparent frame at scale x (same 540 user space, same geometry)"""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540 * scale, 960 * scale)
    s.set_device_scale(scale, scale)
    k = kit.Ctx(cairo.Context(s), 0)
    k540 = kit.Ctx(cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)), 0)
    keep_m = speech._metrics                              # the text measured at 540 (the 2x hinting measures a few px
    speech._metrics = lambda k_, *a, **kw: keep_m(k540, *a, **kw)   # wider and can move the box): the same box as placed
    speech.ROBOT[0] = call["mono"]; speech.TOP_FIRST[0] = call["top"]
    try:
        box, _tip = speech.draw(k, call["text"], call["head"], above=call["above"], mono=call["mono"], name=call["name"],
                                others=call["others"], avoid=call["avoid"])
        assert tuple(box) == call["box"], ("2x bubble box differs", call["text"], box, call["box"])
    finally:
        speech.ROBOT[0] = False; speech.TOP_FIRST[0] = False
        speech._metrics = keep_m
    return s


def tag(path):
    if not TAG[0]:
        return
    im = Image.open(path).convert("RGB"); d = ImageDraw.Draw(im)
    d.text((14, 12), TAG[0], fill=(200, 200, 200), font=ImageFont.truetype("DejaVuSans.ttf", 13))
    im.save(path)


def main():
    speech.series_look()
    os.makedirs(WORK, exist_ok=True)
    A1.SHOTS["6.2"] = A6.SHOTS["6.2"]
    tm = json.load(open(TIMING[0]))
    m = meta()
    segs, faults, audio, table = [], [], [], []
    for s in tm["shots"]:
        sid, t0, ln = s["shot"], s["start"], s["len"]
        keys = KEYS.get(sid, [sid])
        step = ln / len(keys)
        lines = [(k_, t0 + o, m[k_]["text"], m[k_]["len"], pk) for k_, o, pk in zip(s["takes"], s["take_at"], s["picks"])]
        audio += [(k_, p_, pk) for k_, p_, _, _, pk in lines]
        for n, key in enumerate(keys):
            a, z = t0 + n * step, t0 + (n + 1) * step
            plain = os.path.join(WORK, key.replace(" ", "_") + ".png")
            im, f, _ = A6.still(key)
            im.convert("RGB").save(plain); tag(plain)
            cuts = [(a, plain)]
            heads = None
            for k_, p_, txt, dur, pk in lines:
                if WHO[k_] is None or not (a <= p_ < z):
                    continue
                if heads is None:
                    heads, _ = heads_world(key)
                hb = os.path.join(WORK, "%s_%s.png" % (key.replace(" ", "_"), k_))
                fb = bubble(cuts[-1][1] if cuts[-1][1] != plain else plain, hb, txt, WHO[k_], heads)
                table.append((key, WHO[k_], txt, fb))
                faults += [(key, x) for x in fb]
                on, off = p_, min(z, max(p_ + dur + 0.4, p_ + 1.0))
                cuts = [c for c in cuts if c[0] < on] + [(on, hb)] + ([(off, plain)] if off < z else [])
            for i, (ta, img) in enumerate(cuts):
                tb = cuts[i + 1][0] if i + 1 < len(cuts) else z
                if tb - ta > 1e-3:
                    segs.append((img, tb - ta))
            print("key", key, "%.2f-%.2f" % (a, z), flush=True)
    for key, who, txt, fb in table:
        print("  %-7s %-6s %-30s %s" % (key, who, txt, "ok" if not fb else fb))
    if faults:
        for key, f in faults:
            print("FAIL %s %s" % (key, f))
        return False
    total = tm["total"]
    mix = np.zeros(int(total * SR) + SR, dtype=np.float32)
    for k_, p_, pk in audio:
        w = wave.open(wav_of(k_, pk))
        sr = w.getframerate()
        x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
        if w.getnchannels() == 2:
            x = x.reshape(-1, 2).mean(1)
        if sr != SR:
            x = np.interp(np.arange(0, len(x), sr / SR), np.arange(len(x)), x).astype(np.float32)
        i = int(p_ * SR); mix[i:i + len(x)] += x[:max(0, len(mix) - i)]
    wav = os.path.join(WORK, "voices.wav")
    with wave.open(wav, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(mix[:int(total * SR)], -1, 1) * 32767).astype(np.int16).tobytes())
    lst = os.path.join(WORK, "list.txt")
    with open(lst, "w") as f:
        acc, frames = 0.0, 0
        for img, dur in segs:
            acc += dur; n = max(1, round(acc * FPS) - frames); frames += n
            f.write("file '%s'\nduration %.5f\n" % (img, n / FPS))
        f.write("file '%s'\n" % segs[-1][0])
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", wav,
                    "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                    "-c:a", "aac", "-b:a", "160k", "-shortest", OUT_[0]], check=True)
    print("wrote", OUT_[0], "| %d segments, %.1f s" % (len(segs), total))
    return True


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
