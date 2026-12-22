"""E01 Breaking: speech bubbles on every line (Tomas 21 Dec, after R7/R8: "bubbles show who speaks; subtitles in").
docs/rules-bubbles.md: one drawer (speech.draw, series_look), one check (speech_gate.check). Places used:
  side  - the speaker on screen: the box beside the face, the tail 10-20 px to the cheek at mouth height;
  card  - the speaker off the frame (Ruby over the office, 8a): no tail, the name and the quoted line, in empty wall.
The speaker's face is MEASURED (e01_lips: the mouth found on its source, the eye pair it was found under), carried
through the shot's crop and the camera push, the same as the mouth. The other faces in the frame are measured on the
frame itself (e01_scenes.eyes). The box is placed on the line's first drawing and held (pin); only the tail follows.
On from the first syllable, gone one drawing after the last word.
  used by e01_cut (after the camera move); python3 e01_bubbles.py -> /home/claude/out/e01_bubbles_sheet_v1.png
"""
import os
import sys
import numpy as np
import cv2
import cairo

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "../../../src"))
import e01_lips as L
import e01_scenes as S
import speech
import speech_gate as G
from kit import Ctx

speech.series_look()
# ---- the series rule (proposed 21 Dec, Tomas "padaryk kadrus su tv ir bubles"): is the shot ON AIR? -------------------
# on air  -> the report's captions: the show's strap, one place for the whole film, phrases as spoken, the voice's words
# off air -> comic bubbles (side); no wall beside the face -> a white card at the top with the name (lesson 33)
ON_AIR = {"2a", "3a", "5a", "8b", "8f", "9a", "9b", "9c"}
TV_VOICE = {}                                           # (an off-air shot keeps the comic language: a card)
NAME = {"09a_don": "DON", "09b_father": "DAD", "10b_client": "CLIENT", "11_father": "DAD"}   # Tomas 21 Dec (grill): DON / DAD / CLIENT
SPLIT_SHOTS = {"9a", "9c"}                              # the show above (0-800), the call below: each line in its own picture
STUDIO_CAP_Y = 702                                      # a host line in the split: the studio half's foot (one row)
CARD = {}
# VIDEO (the office, the hall), Tomas 21 Dec "nuleisk burbulus po veidais": rules-bubbles row `below`
BELOW = {"04_sofia", "06b_father", "06_don", "06c_client", "07_don", "07b_client"}
TV_CAPTION = {"08_ruby"}                                # LIVE heard in the office: the show's caption inside the TV picture
# rules-bubbles `strap` (21 Dec, measured): the office line-up wides have no wall for any speaker and no push up to
# x2.4 makes one (with the TV kept, no column, no box in the gap; /tmp/reframe.py): the line in the strap under the faces
OFFICE_STRAP = {}                                       # 21 Dec (Tomas): the strap is live only, never over the video
OFFICE_STRAP_Y = 1080                                   # under the chins, over the chests: clear of faces, hands, the nameplate
CLIENT_HEAD = {"7a": "06c_client", "7b": "07b_client"}  # the Client's lids defeat eyes(): his head from the lips' measure
CAP_Y, CAP_SIZE, CAP_W = 1290, 44, 860
CREAM, RED, INK = (0.99, 0.96, 0.88), (0.80, 0.10, 0.16), (0.10, 0.08, 0.08)


def phrase(text, t0, t1, t):
    """the words said so far, phrase by phrase (HERO v2.2): a phrase ends at a comma or a full stop."""
    words = text.split(" ")
    if t >= t1:
        return text
    parts, cur = [], []
    for w in words:
        cur.append(w)
        if w[-1:] in ",.!?":
            parts.append(cur); cur = []
    if cur:
        parts.append(cur)
    n = sum(len(p) for p in parts); acc = 0; out = []
    for p in parts:
        out += p
        acc += len(p)
        if t < t0 + (t1 - t0) * acc / n:
            break
    return " ".join(out)


def strap(img, text, name, y=CAP_Y, max_w=CAP_W):
    """the show's caption strap (HERO SAVES TWO's `sub`): cream, a red bar, Inter bold 44 (rules-bubbles `strap`, Tomas 21 Dec), at most two rows."""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920); c = cairo.Context(s)
    c.select_font_face("Inter", 0, 1); c.set_font_size(CAP_SIZE)
    full = (name + ": " if name else "") + text
    rows, row = [], ""
    for wd in full.split(" "):
        if row and c.text_extents(row + " " + wd).width > max_w:
            rows.append(row); row = wd
        else:
            row = (row + " " + wd).strip()
    rows.append(row); rows = rows[-2:]
    wmax = max(c.text_extents(r).width for r in rows)
    lh = int(CAP_SIZE * 1.32)
    h = 16 + lh * len(rows)
    c.set_source_rgba(*CREAM, 0.97); c.rectangle(48, y, wmax + 44, h); c.fill()
    c.set_source_rgb(*RED); c.rectangle(48, y, 8, h); c.fill()
    for k, r in enumerate(rows):
        x = 70
        if k == 0 and name:
            e = c.text_extents(name + ":")
            c.set_source_rgb(*RED); c.move_to(x, y + lh); c.show_text(name + ":")
            c.set_source_rgb(*INK); c.move_to(x + e.x_advance + 10, y + lh); c.show_text(r[len(name) + 2:])
        else:
            c.set_source_rgb(*INK); c.move_to(x, y + lh + lh * k); c.show_text(r)
    a = np.ndarray((1920, 1080, 4), np.uint8, s.get_data()).astype(np.float32)
    al = a[..., 3:4] / 255.0
    return np.clip(img * (1 - al) + a[..., :3], 0, 255).astype(np.uint8)
def chin_tip(img, mouth, skin, x_off=(-6, 0, 6)):
    """row `below`: the tip measured on this frame: under the drawn mouth, the run of skin down to the chin's
    outline (three columns, the median), the tip 45% down that run. Returns a point in 540 space or None."""
    sk = np.array(skin[::-1]) * 255.0
    mx, my = int(mouth[0] * 2), int(mouth[1] * 2)
    ys, ye = [], []
    for dx in x_off:
        col = img[my:min(my + 160, 1920), min(max(mx + dx, 0), 1079)].astype(np.float32)
        ok = np.linalg.norm(col - sk, axis=1) < 70
        ok = np.convolve(ok.astype(np.float32), np.ones(5) / 5, "same") > 0.5     # stubble dots do not end the run
        i = np.argmax(ok)
        if not ok[i]:
            continue
        j = i + np.argmin(ok[i:]) if not ok[i:].all() else len(ok)
        ys.append(my + i); ye.append(my + j)
    if not ys:
        return None
    a, b = np.median(ys), np.median(ye)
    return (mouth[0], (a + 0.45 * (b - a)) / 2)


def tv_caption(img, text, z=None, pic=(150, 264, 930, 702), size=46):   # 46 (Tomas 21 Dec: bigger), one row at the screen's foot, under the portrait
    """the show's caption (cream, red bar, Inter bold) inside the office TV's picture: live stays on the TV."""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920); c = cairo.Context(s)
    if z:
        sc, cx, cy = z
        c.translate(cx * (1 - sc), cy * (1 - sc)); c.scale(sc, sc)
    c.select_font_face("Inter", 0, 1); c.set_font_size(size)
    max_w = pic[2] - pic[0] - 40
    rows, row = [], ""
    for wd in text.split(" "):
        if row and c.text_extents(row + " " + wd).width > max_w:
            rows.append(row); row = wd
        else:
            row = (row + " " + wd).strip()
    rows.append(row); rows = rows[-2:]
    lh = int(size * 1.3); h = 10 + lh * len(rows)
    wmax = max(c.text_extents(r).width for r in rows)
    x, y = pic[0] + 10, pic[3] - 8 - h
    c.set_source_rgba(*CREAM, 0.97); c.rectangle(x, y, wmax + 30, h); c.fill()
    c.set_source_rgb(*RED); c.rectangle(x, y, 6, h); c.fill()
    c.set_source_rgb(*INK)
    for i, r in enumerate(rows):
        c.move_to(x + 18, y + lh * (i + 1) - 2); c.show_text(r)
    a = np.ndarray((1920, 1080, 4), np.uint8, s.get_data()).astype(np.float32)
    al = a[..., 3:4] / 255.0
    return np.clip(img * (1 - al) + a[..., :3], 0, 255).astype(np.uint8)


TEXT = {l["id"]: l["text"] for l in S.T["lines"]}
STUDIO = [(19, 136, 207, 246), (330, 125, 520, 200)]    # the studio screen box, the clock (540 space)
OFFICE = [(77, 132, 386, 217), (215, 645, 340, 695),     # the office TV picture, the CEO nameplate,
          (238, 576, 302, 640), (405, 600, 445, 640),     # the Client's hands and watch, Father's hands,
          (35, 610, 70, 645), (140, 610, 170, 645)]   # Don's hands (V1, 540; his name tag may sit under his own box)
SPLIT = [(20, 415, 120, 438)]                           # the LIVE CALL badge
AVOID = {"1b": [], "2a": STUDIO, "3a": STUDIO + [(235, 694, 450, 716)], "4a": [(82, 72, 375, 146), (305, 660, 350, 705)],   # lifted: the hall TV picture, Sofía's mug hand
          "5a": STUDIO,
         "6a": OFFICE, "7a": OFFICE, "7b": OFFICE, "8a": OFFICE, "8b": [], "8d": [], "9a": SPLIT, "9b": [],
         "9c": SPLIT}


def zpt(p, z):
    if z is None:
        return p
    sc, cx, cy = z
    return (cx + sc * (p[0] - cx), cy + sc * (p[1] - cy))


def zrect(r, z):
    a, b = zpt((r[0] * 2, r[1] * 2), z), zpt((r[2] * 2, r[3] * 2), z)
    return (a[0] / 2, a[1] / 2, b[0] / 2, b[1] / 2)


class Bubbles:
    def __init__(self, lips):
        self.lips = lips
        self.pins = {}
        self.faults = {}
        self.joints = {}

    def speaker(self, lid, z):
        shot, who, tf = L.WHO[lid]
        cx, cy, w, h = self.lips.m[who][:4]
        ex, ey, d = self.lips.m[who][7]
        f, sc = tf
        mouth = zpt(f(cx, cy), z)
        eye = zpt(f(ex, ey), z)
        zs = sc * (z[0] if z else 1.0)
        r = 1.55 * d * zs / 2                                     # the head's radius in 540 space
        head = (eye[0] / 2, eye[1] / 2 + 0.15 * r, r)
        return head, (mouth[0] / 2, mouth[1] / 2)

    def apply(self, img, t, z=None):
        sid = L.shot_at(t)
        on = [l for l in S.T["lines"] if l["start"] <= t < l["end"] + 1 / 15]
        if not on:
            return img
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
        surf.set_device_scale(2, 2)
        k = Ctx(cairo.Context(surf), 0)
        small = cv2.resize(img, (540, 960), interpolation=cv2.INTER_AREA)
        seen = [(x, y + 0.25 * d, 1.5 * d) for x, y, d in S.eyes(small)]
        if sid == "4a":                                             # the HR robot's dome (eyes() does not read it), lifted
            seen.append(zpt((928, 1190), z)[0] / 2 and (zpt((928, 1190), z)[0] / 2, zpt((928, 1190), z)[1] / 2, 62))
        if sid in CLIENT_HEAD:                                      # the gate sees the Client too
            seen.append(self.speaker(CLIENT_HEAD[sid], z)[0])
        avoid = [zrect(r, z) for r in AVOID.get(sid, [])] + [G.RAIL]
        for l in on:
            lid = l["id"]
            if lid in TV_VOICE or sid in ON_AIR or lid in OFFICE_STRAP:
                continue                                            # captions, below
            if lid in CARD:
                if L.WHO.get(lid, ("8a",))[0] == sid:
                    speech.draw(k, TEXT[lid], None, name=CARD[lid])
                continue
            if lid not in L.WHO or L.WHO[lid][0] != sid:
                continue
            head, mouth = self.speaker(lid, z)
            if lid in BELOW:
                others = [f for f in seen if np.hypot(f[0] - head[0], f[1] - head[1]) > head[2] * 0.8]
                before = G.snapshot(surf) if lid not in self.pins else None
                chin = chin_tip(img, mouth, self.lips.m[L.WHO[lid][1]][4])
                box, tip = speech.draw(k, TEXT[lid], head, mouth=mouth, others=others, avoid=avoid,
                                       pin=self.pins.get(lid), below=True, chin=chin)
                if box is None:
                    self.faults[lid] = ["NO PLACE below: reframe"]
                    continue
                if lid not in self.pins:                            # the gate's head is a circle from the eyes; under the
                    self.pins[lid] = box                            # face it reads the chin we measured (aim) as its edge
                    hg = (head[0], head[1], min(head[2], (tip[1] - head[1]) / 0.8)) if chin else head
                    self.faults[lid] = G.check(surf, box, tip, others + [hg], before=before, avoid=avoid,
                                               aim=tip if chin else None)
                    self.joints[lid] = (box, tip)
                continue
            others = [f for f in seen if np.hypot(f[0] - head[0], f[1] - head[1]) > head[2] * 0.8]
            before = G.snapshot(surf) if lid not in self.pins else None
            box, tip = speech.draw(k, TEXT[lid], head, mouth=mouth, others=others, avoid=avoid,
                                   pin=self.pins.get(lid))
            if lid not in self.pins:
                self.pins[lid] = box
                self.faults[lid] = G.check(surf, box, tip, others + [head], before=before, avoid=avoid)
        surf.flush()
        a = np.ndarray((1920, 1080, 4), np.uint8, surf.get_data()).astype(np.float32)
        al = a[..., 3:4] / 255.0
        img = np.clip(img * (1 - al) + a[..., :3], 0, 255).astype(np.uint8)
        tv = [l for l in on if l["id"] in TV_CAPTION]
        if tv:                                                      # LIVE on the office TV: its own caption, in its picture
            l = tv[-1]
            img = tv_caption(img, phrase(TEXT[l["id"]], l["start"], l["end"], t + 1 / 30), z)
        st = [l for l in on if l["id"] in OFFICE_STRAP and sid not in ON_AIR]
        if st:                                                      # one strap at a time: the latest line
            l = st[-1]
            return strap(img, phrase(TEXT[l["id"]], l["start"], l["end"], t + 1 / 30), OFFICE_STRAP[l["id"]],
                         y=OFFICE_STRAP_Y, max_w=900)
        caps = [l for l in on if l["id"] in TV_VOICE or (sid in ON_AIR and L.WHO.get(l["id"], ("",))[0] == sid)]
        if caps:                                                    # one caption at a time: the latest line
            l = caps[-1]
            y = STUDIO_CAP_Y if (sid in SPLIT_SHOTS and l["id"] not in NAME) else CAP_Y   # Ruby: her half
            img = strap(img, phrase(TEXT[l["id"]], l["start"], l["end"], t + 1 / 30),
                        TV_VOICE.get(l["id"], NAME.get(l["id"])), y=y)
        return img
