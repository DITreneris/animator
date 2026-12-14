"""Approved. (episode 16): the talking board v1 (14 Dec, Tomas "darom kombinacija": the talking board first, on the
board v3 frames as SKETCHES, hands not final; then construction sheets (B) or simpler staging (C) only for the shots that
survive it).

Board v3's key frames (rv_board3, script v6, 61.8 s) held for their shot's time (`rv_timing_v2.json`), several keys
splitting their shot evenly; the eight picked takes at their times (dry); every spoken line in the series' bubble
(speech.series_look, speech.draw, speech_gate.check: as episode 15's da_split_bubbles.place). The panel's 3.3 line has no
bubble: its words are its screen. No effects (Tomas: no joke rests on sound). A small SKETCH tag at the top.

  python3 rv_talkboard.py   ->  ../the-review/rv_talkboard_v1.mp4 (540, not committed), the bubble table on stdout;
                                exits 1 on a bubble the speech gate fails (nothing is written then)
"""
import json
import os
import subprocess
import sys
import wave

import cairo
import numpy as np

import rv_board3 as b

b.install()
import rv_layouts as L  # noqa: E402
import rv_scenes as sc  # noqa: E402
import kit  # noqa: E402
import speech  # noqa: E402
import speech_gate  # noqa: E402

EP = L.EP
OUT = os.path.join(EP, "rv_talkboard_v1.mp4")
WORK = "/tmp/rv_talkboard"
TAKES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "rv_voices", "takes")
FPS = 30
SR = 48000

SPEAKER = {"1.2": "don", "1.4": "father", "3.4": "don", "4.2": "father", "4.4": "pam", "5.1": "robot", "5.10": "don"}
NAMES = {"don": "DON", "father": "FATHER", "pam": "PAM", "robot": "ROBOT"}
NO_BUBBLE = {"3.3"}                                             # the panel: its words are on its screen

_CAP = {}
_checks = L.checks


def _cap_checks(sid, cam, texts, heads):
    fx, fy, z = cam
    _CAP["heads"] = {who: ((v[0] - fx) * z + 270, (v[1] - fy) * z + 480, v[2] * z)
                     for who, v in (heads or {}).items() if isinstance(v, tuple) and len(v) == 3}
    return _checks(sid, cam, texts, heads)


L.checks = _cap_checks


def keys_of(sid):
    sp = b.specs(sid)
    return [(sid + ("abcd"[n] if len(sp) > 1 else ""), one) for n, one in enumerate(sp)]


def heads_of(sid, one):
    _CAP.clear()
    if "file" in one:
        return {}
    L.render(sid, one)
    return dict(_CAP.get("heads", {}))


def bubble(src, out, text, who, heads):
    """speech.draw on the frame at src (as da_split_bubbles.place); returns the speech gate's faults."""
    head = heads.get(who)
    if head is None:
        return ["no head for %s in this key" % who]
    hx, hy, r = head
    mono = who == "robot"
    above = (hx, hy - r * 1.05) if who in ("don", "robot") else None
    others = [h for w_, h in heads.items() if w_ != who]
    faults = None
    for top in (False, True):                                   # the drawer's other placement, as episode 15's TOP set
        im = cairo.ImageSurface.create_from_png(src)
        before = speech_gate.snapshot(im)
        k = kit.Ctx(cairo.Context(im), 0)
        speech.ROBOT[0] = mono
        speech.TOP_FIRST[0] = top
        try:
            box, tip = speech.draw(k, text, head, above=above, mono=mono, name=NAMES[who], others=others,
                                   avoid=[speech_gate.RAIL])
        finally:
            speech.ROBOT[0] = False
            speech.TOP_FIRST[0] = False
        faults = speech_gate.check(im, box, tip, others + [head], above=above, before=before, avoid=[speech_gate.RAIL],
                                   fill=speech.TINT if mono else None) if tip is not None else []
        if not faults:
            im.write_to_png(out)
            return []
    return faults


def tag(path):
    from PIL import Image, ImageDraw, ImageFont
    im = Image.open(path).convert("RGB"); d = ImageDraw.Draw(im)
    try:
        f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
    except Exception:
        f = ImageFont.load_default()
    d.text((14, 12), "SKETCH · hands not final", fill=(200, 200, 200), font=f)
    im.save(path)


def main():
    speech.series_look()
    os.makedirs(WORK, exist_ok=True)
    tm = sc.timing()
    meta = json.load(open(os.path.join(TAKES, "takes.json")))
    segs, faults, audio = [], [], []
    for s in tm["shots"]:
        sid, t0, ln = s["shot"], s["start"], s["len"]
        ks = keys_of(sid)
        step = ln / len(ks)
        lines = [(k_, t0 + o, meta[k_]["text"], meta[k_]["len"]) for k_, o in zip(s["takes"], s["take_at"])]
        for k_, p_, txt, dur in lines:
            audio.append((k_, p_, s["picks"][s["takes"].index(k_)]))
        for n, (lab, one) in enumerate(ks):
            a, z = t0 + n * step, t0 + (n + 1) * step
            src = os.path.join(b.CACHE, lab + ".png")
            plain = os.path.join(WORK, lab + ".png")
            from PIL import Image
            Image.open(src).convert("RGB").save(plain); tag(plain)
            cuts = [(a, plain)]
            for k_, p_, txt, dur in lines:
                if sid in NO_BUBBLE or not (a <= p_ < z):
                    continue
                hb = os.path.join(WORK, "%s_%s.png" % (lab, k_))
                f = bubble(plain, hb, txt, SPEAKER[sid], heads_of(sid, one))
                print("  %-5s %-5s %-28s %s" % (lab, SPEAKER[sid], txt, "ok" if not f else f))
                faults += [(lab, x) for x in f]
                on, off = p_, min(z, max(p_ + dur + 0.4, p_ + 1.0))
                cuts = [(a, plain), (on, hb), (off, plain)] if off < z else [(a, plain), (on, hb)]
            for i, (ta, img) in enumerate(cuts):
                tb = cuts[i + 1][0] if i + 1 < len(cuts) else z
                if tb - ta > 1e-3:
                    segs.append((img, tb - ta))
    if faults:
        for lab, f in faults:
            print("FAIL %s %s" % (lab, f))
        return False
    total = tm["total"]
    mix = np.zeros(int(total * SR) + SR, dtype=np.float32)
    for k_, p_, pick in audio:
        w = wave.open(os.path.join(TAKES, "%s_%s.wav" % (k_, pick)))
        x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
        i = int(p_ * SR); mix[i:i + len(x)] += x[:len(mix) - i]
    wav = os.path.join(WORK, "voices.wav")
    with wave.open(wav, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(mix[:int(total * SR)], -1, 1) * 32767).astype(np.int16).tobytes())
    lst = os.path.join(WORK, "list.txt")
    with open(lst, "w") as f:
        acc, frames = 0.0, 0
        for img, dur in segs:                                   # durations rounded to whole frames, drift carried
            acc += dur; n = max(1, round(acc * FPS) - frames); frames += n
            f.write("file '%s'\nduration %.5f\n" % (img, n / FPS))
        f.write("file '%s'\n" % segs[-1][0])
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", wav,
                    "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                    "-c:a", "aac", "-b:a", "160k", "-shortest", OUT], check=True)
    print("wrote", OUT, "| %d segments, %.1f s" % (len(segs), total))
    return True


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
