"""One Star v32, stage 5 board v2 (Tomas 22 Dec 10:17 "darom"): the spoken lines on the board, one per picture.
Rules: docs/rules-bubbles.md (this film's places named per line below); drawer speech.draw with speech.series_look();
check speech_gate.check on the pixels. The speaker is found, not guessed: os32_stop3.HEADS logs every rig's head as it
was drawn (cs_say's way, v15). Lines on a screen, the V.O. and a phone voice get no bubble (v31's plan).

place: side  - beside the face at mouth height (rules row `side`)
       low   - row `side` with the box hung down from the mouth (its top 10 over the tip), so it clears what is held up
               beside the face (Tomas 22 Dec 10:19 / 10:20: the clipboard, the raised hand); the tail stays 15 on the cheek
       over  - Don's bare crown or the robot's antenna (row `overhead`)
"""
import cairo
import numpy as np
from PIL import Image

import kit
import speech
import speech_gate as gate

LINES = {   # board row -> (who, text, place)
    "1.4": ("don", "Approved.", "over"),
    "1.4r": ("robot", "Reply drafted. Human approval required.", "over"),     # grill 22 Dec: the robot's lines in a bubble
    "3.1p": ("robot", "Blueprint generated. Human approval required.", "over"),
    "1.4b-b": ("don", "Stupid human.", "over"),
    "2.1": ("don", "Let's fix this together.", "over"),  # beside him it sat on the robot's face
    "3.1": ("don", "Approved.", "over"),
    "3.3": ("don", "Recovered.", "over"),
    "3.5": ("client", "Is this a joke?", "lowL"),     # Tomas 10:20: down, off his raised hand (the wall on his left)
    "4.1": ("pam", "Wait.", "side"),
    "4.2b": ("pam", "Check your pocket.", "over"),    # Tomas 10:20: over her head, off the Client's face
    "4.4": ("robot", "The result was obtained by a human.", "over"),          # Tomas 22 Dec 17:19: no stutter
    "5.1": ("client", "Your number.", "over"),        # Tomas 10:20: over his head, off Pam's face
    "5.4d": ("don", "Customer success.", "over"),
    "6.3b-b": ("pam", "Some post. Others find.", "over"),  # beside her: 4 rows in a narrow wall; over, as Tomas's 4.2b
    "6.5": ("sofia", "Still one star.", "over"),      # Tomas 10:19: off the clipboard; "low" still covered it, so over her head (SOFIA_MS 6 px down)
}
FAULTS = {}
LOOK = [False]


def _faces(heads):
    big = {}
    for h in heads:
        if h["who"] not in big or h["r"] > big[h["who"]]["r"]:
            big[h["who"]] = h
    return big


PIN_W = {}          # opt-in: the widest row of a pinned box (540)
PIN_AT = {}         # opt-in (23 Dec, 3.1 from below: no room over his crown): {line: (left x, top y) (540)}
PIN_TOP = {}        # opt-in (22 Dec, stage 8, review: 4.4's box covered the Client's hands): {line: top y (540)}


def bubble(name, im, heads):
    """im: the 1080 x 1920 board frame; heads: os32_stop3.HEADS for it. Returns (image, faults)"""
    if name not in LINES:
        return im, None
    if not LOOK[0]:
        speech.series_look(); LOOK[0] = True
    who, text, place = LINES[name]
    big = _faces(heads)
    if who not in big:
        return im, ["no %s in the frame" % who]
    sp = big[who]
    faces = [(h["x"], h["y"], h["r"]) for h in big.values() if h["r"] > 6]
    others = [f for w, h in big.items() if w != who for f in [(h["x"], h["y"], h["r"])] if h["r"] > 6]
    head = (sp["x"], sp["y"], sp["r"])
    above = aim = None
    mono = who == "robot"
    if place == "over":
        if mono:
            sx, sy = sp["screen"] or (sp["x"], sp["y"])
            above = (sx, sy - 1.42 * sp["r"] * 50.0 / 52.0 - 4)
        else:
            above = (sp["x"], sp["y"] - 0.98 * sp["r"])
    W, H = im.size
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    a = np.ndarray((H, s.get_stride() // 4, 4), np.uint8, s.get_data())
    rgba = np.asarray(im.convert("RGBA"))
    a[:, :W, 0], a[:, :W, 1], a[:, :W, 2], a[:, :W, 3] = rgba[..., 2], rgba[..., 1], rgba[..., 0], 255
    s.mark_dirty()
    s.set_device_scale(W / 540.0, W / 540.0)
    c = cairo.Context(s)
    k = kit.Ctx(c, 0)
    keep = speech.TOP_FIRST[0]
    speech.TOP_FIRST[0] = place == "over"
    before = gate.snapshot(s)
    pin = None
    if PIN_AT.get(name) is not None:
        rows, size, font, bw, bh = speech._metrics(k, text, mono, speech.MAX_W[0])
        bw += 8
        x0, y0 = PIN_AT[name]
        pin = (x0, y0, x0 + bw, y0 + bh)
        aim = (x0 + bw + speech.TAIL_MIN + 12, y0 + bh * 0.6)   # the tail points in at his crown
    elif PIN_TOP.get(name) is not None:                # opt-in (22 Dec, stage 8): left of the speaker, its top at y
        hx, hy, r = head
        tx = (sp["screen"][0] if mono and sp.get("screen") else hx) - 0.82 * r
        room = tx - speech.GAP - gate.SAFE[0]
        rows, size, font, bw, bh = speech._metrics(k, text, mono, min(PIN_W.get(name, speech.MAX_W[0]), room - 28))
        bw += 8                                       # slack: rewrapped at the box's width it must keep its rows
        _r, _s, _f, _w, bh = speech._metrics(k, text, mono, max(48, bw - 28))   # the height speech.draw will paint
        pin = (tx - speech.GAP - bw, PIN_TOP[name], tx - speech.GAP, PIN_TOP[name] + bh)
    elif place in ("low", "lowL"):
        hx, hy, r = head
        my = hy + 0.35 * r
        if place == "low":
            rows, size, font, bw, bh = speech._metrics(k, text, mono, speech.MAX_W[0])
            tx = hx + 0.82 * r
            pin = (tx + speech.GAP, my - 10, tx + speech.GAP + bw, my - 10 + bh)
        else:
            tx = hx - 0.82 * r
            room = tx - speech.GAP - gate.SAFE[0]
            rows, size, font, bw, bh = speech._metrics(k, text, mono, min(speech.MAX_W[0], room - 28))
            pin = (tx - speech.GAP - bw, my - 10, tx - speech.GAP, my - 10 + bh)
    try:
        box, tip = speech.draw(k, text, head, above=above, mono=mono, others=others, avoid=[gate.RAIL], pin=pin,
                               aim=aim if PIN_AT.get(name) is not None else None)
    finally:
        speech.TOP_FIRST[0] = keep
    s.flush()
    try:
        fl = gate.check(s, box, tip, faces, above=above, aim=tip if (mono or above) else None, before=before,
                        avoid=[gate.RAIL] if False else (), fill=speech.TINT if mono else None)
    except Exception as e:
        fl = ["check failed: %r" % e]
    b = np.ndarray((H, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :W]
    out = Image.fromarray(np.dstack([b[..., 2], b[..., 1], b[..., 0]]).copy(), "RGB")
    FAULTS[name] = fl
    return out, fl
