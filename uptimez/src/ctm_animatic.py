"""Coming to the Meeting: the animatic of the whole film (v2, 15 Dec; Tomas: "pradžioj padarom ir žiūrėsim, kur
daugiausiai pauzių ir neaišku").

Board v6.1's checked stills (ctm_scenes writes them to /tmp/ctm_scenes), cut at ctm_timing.json's times; a shot with
lines shows its plain still until the first line starts, then the still with its bubbles; the picked takes laid at
their times, dry. The shot id small in the top-left corner, so a pause can be named. 540 x 960, 30 fps.

  python3 ctm_scenes.py all      (the stills)
  python3 ctm_animatic.py        -> ../coming-to-the-meeting/animatic/ctm_animatic_v2.mp4 (not committed)
                                    ../series/ctm_animatic_v2_strip.png (one frame a second)
"""
import math
import json
import os
import numpy as np
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ST = "/tmp/ctm_scenes"
VOX = os.path.join(HERE, "ctm_voices")
OUT = os.path.join(HERE, "..", "coming-to-the-meeting", "animatic")
FPS = 30
W, H = 540, 960
TAG = ImageFont.truetype("DejaVuSans.ttf", 15)


PUNCH = {}                                              # v18: sid -> (s into the shot, zoom, anchor): a cut-in
SHOT_T0 = {}                                            # sid -> its start (filled by main)


NOCARD43D = {}                                          # Don's card (navy vest)
NOCARD43 = {}                                           # v43b: sid -> (x0, y0, x1, y1): Pam's name card painted out


def nocard(im, box, cloth="purple"):
    """Pam's PAM card (white with a green top), its clip and its green lanyard: found by colour inside box, the card's
    bounding box and the lanyard inpainted from her cardigan around them"""
    import cv2
    a = np.asarray(im).copy(); x0, y0, x1, y1 = box
    sub = a[y0:y1, x0:x1].astype(int); r, g, b = sub[..., 0], sub[..., 1], sub[..., 2]
    white = (r > 200) & (g > 200) & (b > 200)
    green = (g > 140) & (r < 140) & (b < 170) & (g > r + 40)
    n_, lab, st, _ = cv2.connectedComponentsWithStats(white.astype(np.uint8))
    m = np.zeros(white.shape, np.uint8)
    for k in range(1, n_):
        bx, by, bw, bh, ar = st[k]
        if 40 <= ar <= 2500 and green[max(0, by - 14):by + bh, max(0, bx - 4):bx + bw + 4].sum() > 8:
            m[max(0, by - 14):by + bh + 10, max(0, bx - 5):bx + bw + 5] = 1     # the card, its header, the clip
    if not m.any():
        return im
    purple = ((b > r + 30) & (b > g + 50) & (r > g + 15)) if cloth == "purple" else \
        ((b > r + 25) & (b > g + 10) & (sub.sum(2) < 330))                 # Don's navy vest
    grey = (np.abs(r - g) < 28) & (np.abs(g - b) < 34) & (sub.mean(2) > 70)
    ys, xs = np.where(m > 0)
    ex = np.zeros_like(m); ex[max(0, ys.min() - 18):ys.max() + 22, max(0, xs.min() - 8):xs.max() + 8] = 1
    m |= ex & (grey | white | green).astype(np.uint8)                 # its clip and the pen/keys hanging under it
    m |= cv2.dilate(green.astype(np.uint8), np.ones((3, 3), np.uint8))
    m = cv2.dilate(m, np.ones((3, 3), np.uint8))
    ring = cv2.dilate(m, np.ones((15, 15), np.uint8)) & purple.astype(np.uint8) & (m == 0)
    col = np.median(sub[ring > 0], axis=0) if ring.sum() > 20 else np.array([110, 60, 170])
    out = a[y0:y1, x0:x1].astype(np.float32)
    f = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 0.8)[..., None]
    a[y0:y1, x0:x1] = np.clip(out * (1 - f) + col * f, 0, 255).astype(np.uint8)    # her flat cardigan colour
    return Image.fromarray(a)


ONE44 = [False]     # v44: one music and a room tone
LIFE50 = [False]    # v50 (1 Jan 2027, fix process step 2): breath and nods on the held paintings (ctm_life50)
SHOT_LINES = {}     # sid -> the shot's lines, for ctm_life50's nods
SOUND49 = [False]   # v49: 1.3 back (Father into the lift), its steps (ctm_sound.EVENTS49, DROP49, DUCK49)
SOUND48 = [False]   # v48: rec97's slam on the hit, rec96 her press on the glass (ctm_sound.EVENTS48)
SOUND47 = [False]   # v47: the door from Tomas's own recordings (ctm_sound.EVENTS47)
SOUND46 = [False]   # v46: the v45 effects louder, the music ducked under them (ctm_sound.EVENTS46, DUCK46)
SOUND45 = [False]   # v45: the lost effects back (ctm_sound.EVENTS45, DROP45)
REMUX45 = os.environ.get("CTM_REMUX")   # v45 opt-in: a sound-only change: reuse this mp4's picture, render no frames
SHIFT44 = {}        # v44: sid -> px left (the right button rail): the frame moved, its right edge columns continued
NOLANY44 = {}       # v44: sid -> box: Pam's green lanyard inpainted
NOSIGN44 = {}       # v44: sid -> raw box: the UPTIMEZ plate the zoom cuts at the right edge, painted out (wall)
LIGHT44 = {}        # v44: sid -> (t0, t1): a light band sliding down the lift's walls (it climbs)


EDGECOL50 = {}                  # v50 (1 Jan): sid -> the column whose copy fills the shifted edge (2.3b: the Client's sleeve runs
#                                 off the clip's edge; its last column, reworked by ctm_act50.key23b, was black or half faded)
EDGE50 = {}                     # v50 (1 Jan): sid -> the act clip's edge strip (ctm_act50.EDGE), laid where SHIFT44 repeated
_edge = {}                      # the last column


def edge50(sid, t_in):
    import cv2
    if sid not in _edge:
        cap = cv2.VideoCapture(EDGE50[sid]); fr = []
        while True:
            ok, im_ = cap.read()
            if not ok:
                break
            fr.append(im_[..., ::-1])                                 # RGB, as the PIL frame
        _edge[sid] = fr
    fr = _edge[sid]
    return fr[min(len(fr) - 1, max(0, int(round(t_in * 30))))] if fr else None


def post44(im, sid, t_in):
    import cv2
    a = np.asarray(im).copy()
    if sid in NOLANY44:
        x0, y0, x1, y1 = NOLANY44[sid]; sub = a[y0:y1, x0:x1].astype(int)
        gm = ((sub[..., 1] > 120) & (sub[..., 1] > sub[..., 0] + 40) & (sub[..., 1] > sub[..., 2] + 10)).astype(np.uint8)
        gm = cv2.dilate(gm, np.ones((3, 3), np.uint8)) * 255
        a[y0:y1, x0:x1] = cv2.inpaint(np.ascontiguousarray(a[y0:y1, x0:x1]), gm, 3, cv2.INPAINT_TELEA)
    if sid in NOSIGN44:                                                # the UPTIMEZ plate (raw frame, before the zoom)
        x0, y0, x1, y1 = NOSIGN44[sid]; sub = a[y0:y1, x0:x1].astype(int)
        y = ((sub[..., 0] > 190) & (sub[..., 1] > 160) & (sub[..., 2] < 170) & (sub[..., 0] - sub[..., 2] > 60)).astype(np.uint8)
        if y.sum() > 200:
            ys, xs = np.where(y > 0)
            bx0, bx1, by0, by1 = x0 + xs.min() - 4, x0 + xs.max() + 5, y0 + ys.min() - 4, y0 + ys.max() + 5
            mk = np.zeros(a.shape[:2], np.uint8); mk[by0:by1, bx0:min(W, bx1)] = 255
            a = cv2.inpaint(np.ascontiguousarray(a), mk, 9, cv2.INPAINT_TELEA)    # the wall's own gradient
    if sid in SHIFT44:
        d = SHIFT44[sid]
        if sid in EDGECOL50:                                          # repeat a clean column, not the clip's last one:
            x0c, x1c, y0c, y1c = EDGECOL50[sid]                       # per frame, the rightmost column where the
            for xc in range(x1c, x0c - 1, -1):                        # sleeve is whole (not faded at the clip's edge)
                col = a[y0c:y1c, xc].astype(int)                      # and only its outlines are dark (a button
                ol = (col[:, 1] > col[:, 2] + 15) & (col[:, 1] < 140)  # repeated made a black bar; RGB here)
                if ol.sum() >= 55 and (col.sum(1) < 150).sum() <= 6 and col[ol].max(1).mean() <= 110:
                    a[:, xc + 1:] = a[:, xc:xc + 1]
                    break
        M = np.float32([[1, 0, -d], [0, 1, 0]])
        a = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        if sid in EDGE50:                                             # the rig's own strip past the edge, not a repeat
            e = edge50(sid, t_in)
            if e is not None:
                a[:, W - d:] = e[:, :d]
    if sid in LIGHT44:
        t0, t1 = LIGHT44[sid]
        if t0 <= t_in <= t1:
            u = (t_in - t0) / (t1 - t0); yc = -120 + u * (H + 240)
            yy = np.arange(H, dtype=np.float32)[:, None]
            band = np.exp(-((yy - yc) / 70.0) ** 2) * 0.16
            side = np.zeros((1, W), np.float32); side[0, :95] = 1; side[0, W - 85:] = 1
            side = cv2.GaussianBlur(side, (0, 0), 6)
            g = (1 + band * side)[..., None]
            a = np.clip(a.astype(np.float32) * g + 255 * band[..., None] * side[..., None] * 0.08, 0, 255).astype(np.uint8)
    return Image.fromarray(a)


def frame(png, sid, t_film):
    im = Image.open(png).convert("RGB").resize((W, H), Image.LANCZOS)
    if sid in NOSIGN44 or sid in NOLANY44 or sid in SHIFT44 or sid in LIGHT44:
        im = post44(im, sid, t_film - SHOT_T0.get(sid, 0.0))
    if sid in NOCARD43:
        im = nocard(im, NOCARD43[sid])
    if sid in NOCARD43D:
        im = nocard(im, NOCARD43D[sid], "navy")
    if sid in PUNCH and sid in SHOT_T0 and t_film - SHOT_T0[sid] >= PUNCH[sid][0] - 1e-6:
        import cv2
        _, z, (ax, ay) = PUNCH[sid][:3]
        if len(PUNCH[sid]) > 3:                                        # v22: a push over this many seconds
            u = min(1.0, (t_film - SHOT_T0[sid] - PUNCH[sid][0]) / PUNCH[sid][3]); u = u * u * (3 - 2 * u)
            z = 1.0 + (z - 1.0) * u
        M = np.float32([[z, 0, ax - ax * z], [0, z, ay - ay * z]])
        im = Image.fromarray(cv2.warpAffine(np.asarray(im), M, (W, H), flags=cv2.INTER_LINEAR))
    if LIFE50[0] and sid in SHOT_T0:                                   # v50: life on the held paintings
        import ctm_life50
        t0 = SHOT_T0[sid]

        def zoom_at(s_in, sid=sid):
            if sid not in PUNCH or s_in < PUNCH[sid][0] - 1e-6:
                return 1.0, 270.0, 480.0
            _, z_, (ax_, ay_) = PUNCH[sid][:3]
            if len(PUNCH[sid]) > 3:
                u_ = min(1.0, (s_in - PUNCH[sid][0]) / PUNCH[sid][3]); u_ = u_ * u_ * (3 - 2 * u_)
                z_ = 1.0 + (z_ - 1.0) * u_
            return z_, float(ax_), float(ay_)
        lines = [dict(l, rel=l["start"] - t0) for l in SHOT_LINES.get(sid, [])]
        im = Image.fromarray(ctm_life50.apply(np.asarray(im), sid, t_film - t0, lines, VOX, zoom_at))
    d = ImageDraw.Draw(im)
    lab = "%s  %05.2f" % (sid, t_film)
    d.rectangle((6, 6, 12 + d.textlength(lab, font=TAG), 28), fill=(0, 0, 0))
    d.text((9, 8), lab, fill=(230, 230, 230), font=TAG)
    return im


# v3 (16 Dec, ledger 120): the locked motion tests in place of the stills; opt-in (`python3 ctm_animatic.py v3`), the
# default still writes v2 as before. Each test starts on its first shot and covers the shots listed (frame counts
# checked against ctm_timing.json). A shot with lines gets its bubble lifted off the board's talk still (talk minus
# plain), unless the test already carries it.
MOTION = {"0.1": ("ctm_motion_0_1_wipe_v3", ["0.1"]), "1.3": ("ctm_motion_1_3_step", ["1.3"]), "1.1pre": ("ctm_motion_1_1_door_v3", ["1.1pre", "1.1"]),
          "1.4a": ("ctm_motion_1_4_lift_watch", ["1.4a", "1.4b"]), "1.5": ("ctm_motion_1_5_press_v2", ["1.5"]),
          "1.6": ("ctm_motion_1_6_out_v2", ["1.6"]), "1.7": ("ctm_motion_1_7_mark", ["1.7"]),
          "3.1a": ("ctm_motion_3_1_door_v4", ["3.1a", "3.1b"]), "3.4b": ("ctm_motion_3_4b_nod", ["3.4b"]),
          "3.5": ("ctm_motion_3_5_wipe", ["3.5"]), "3.6b": ("ctm_motion_3_6b_wipe", ["3.6b"]),
          "2.1a": ("ctm_motion_2_1a_snap", ["2.1a"]), "2.1": ("ctm_motion_2_1_walk", ["2.1"]),
          "2.2": ("ctm_motion_2_2_step", ["2.2"]), "2.3b": ("ctm_motion_2_3b_back", ["2.3b"]),
          "2.4": ("ctm_motion_2_4_jam_v2", ["2.4"]), "2.4b": ("ctm_motion_2_4b_lines", ["2.4b"]),
          "2.5": ("ctm_motion_2_5_mark", ["2.5"])}
VER = ["v2"]
# v4 (16 Dec, ledgers 121-123): the rhythm grill's camera turns, laid on here
INSERT_AFTER = {"2.4": ("2.4c", 0.6)}                  # the elbow insert, a shot of its own
DUTCH = {"1.4b": (8.0, (270, 403))}                    # degrees, the pivot
PUSH = {"2.5": (1.0, 1.6, 1.3, (265, 400), 300)}       # from s, to s, zoom, the head, where the head sits on screen (y)


def v4_timeline(tm):
    """the timing with the insert(s) in: every shot after one moves on, and its lines with it"""
    shots, shift = [], 0.0
    for s in tm["shots"]:
        s = dict(s); s["start"] = round(s["start"] + shift, 4)
        s["lines"] = [dict(l, start=round(l["start"] + shift, 4)) for l in s["lines"]]
        shots.append(s)
        sid = s.get("id") or s["shot"]
        if sid in INSERT_AFTER:
            iid, ln = INSERT_AFTER[sid]
            shots.append({"shot": iid, "start": round(s["start"] + s["len"], 4), "len": ln, "lines": []})
            shift += ln
    return dict(tm, shots=shots, total=round(tm["total"] + shift, 4))


# v5 (16 Dec, ledger 129): the outside audit's four P0 joins, opt-in (`python3 ctm_animatic.py v5`); v4 is as it was
RETIME5 = {"3.1a": 1.0}                                # the forehead on the glass held, then the door moves (K2 back)
MOTION5 = {"3.1a": ("ctm_motion_3_1_door_v5", ["3.1a", "3.1b"]), "3.6": ("ctm_motion_3_6_stool", ["3.6"])}
SPLIT5 = {"2.4": (17, "2.4c", 0.6, 6, "2.4r")}         # frames of 2.4 before the insert (its K1), the insert, the
#                                                        insert's own frames on K1 before her elbow (K2), the rest's id
JOLT5 = {"1.1pre": (0.93, [(7, 0), (-4, 0), (2, 0)])}  # the leaf meets her: three frames of the whole frame, px


# the canon lockup in frame (ledger 131): 3.2's still at the raised camera; 0.1's test moved down with that camera, the
# wall above it (and the lockup) from the raised still, blended over plain wall (rows 180-300; the camera 100 units up: the lockup under the title bar, screen y 96-165)
STILL5 = {}                                            # 3.2 at the raised camera (132) out again (134): the throne base cut
LOGO5 = {}                                             # 0.1 was here (ledger 132); out again (133): the frame was spoiled
# 0.1 (ledger 133, Tomas): close on Pam's rag on Don's dome, then out to the shot's own frame, then "Mm… approved."
ZOOM5 = {"0.1": (2.0, (165, 440), 0.25, 0.55)}         # zoom, its centre, held until s, out by s
LINE_AT5 = {"0.1_don": 0.55}                           # the line after the zoom-out (was 0.4); the bubble on the full frame
_TOP = {}


def v5_timeline(tm):
    shots, t = [], 0.0
    for s in tm["shots"]:
        s = dict(s); sid = s["shot"]
        ln = RETIME5.get(sid, s["len"])
        d = t - s["start"]
        s["lines"] = [dict(l, start=round(l["start"] + d, 4)) for l in s["lines"]]
        s["lines"] = [dict(l, at=LINE_AT5[l["key"]], start=round(t + LINE_AT5[l["key"]], 4)) if l["key"] in LINE_AT5 else l
                      for l in s["lines"]]
        if sid in SPLIT5:
            n0, iid, iln, _, rid = SPLIT5[sid]
            a = n0 / FPS
            shots.append(dict(s, start=round(t, 4), len=a)); t += a
            shots.append({"shot": iid, "start": round(t, 4), "len": iln, "lines": []}); t += iln
            shots.append({"shot": rid, "start": round(t, 4), "len": round(ln - a, 4), "lines": []}); t += ln - a
        else:
            shots.append(dict(s, start=round(t, 4), len=ln)); t += ln
    return dict(tm, shots=shots, total=round(t, 4))


# v6 (16 Dec, ledgers 134-138): v5 plus lines v5 (six new lines, three new shots: 1.5b, 2.2b, K1a), Tomas's paints
# (J1's contact, 3.6 the stool carried in and climbed), 0.1's frame 0 held 0.4 s. Opt-in: `python3 ctm_animatic.py v6`
STL = os.path.join(HERE, "..", "coming-to-the-meeting", "stills")
LEN6 = {"0.1": 2.15, "3.6": 2.0, "3.6b": 1.5, "2.5": 3.0}
INS6 = [("1.5", "1.5b", 2.5), ("2.2", "2.2b", 2.4), ("2.5", "K1a", 2.3)]      # after, new shot, length
LINES6 = {"1.5b": [("1.5_sofia", 0.3)], "3.6": [("3.6_guard", 0.1)], "3.6b": [("3.6b_pam", 0.35)],
          "2.2b": [("2.2_client", 0.15), ("2.2_sofia", 1.1)], "2.5": [("2.5_sofia", 0.1), ("2.5_client", 1.2)],
          "K1a": [("K1_don", 0.2)]}
LINE_AT6 = {"0.1_don": 0.7}
MOTION6 = {"1.1pre": ("ctm_motion_1_1_door_v5", ["1.1pre", "1.1"]), "3.6": ("ctm_motion_3_6_stool_v3", ["3.6"])}
PAD6 = {"0.1": 5}                                       # frames of the test's first frame before it (frame 0 held)
STILLS6 = {s: (os.path.join(STL, "ctm_%s_plain.png" % s), os.path.join(STL, "ctm_%s_talk.png" % s))
           for s in ("1.5b", "2.2b", "K1a", "2.5", "3.6", "3.6b")}
BUBOFF6 = {"3.6": 1.0, "2.5": 2.3}                      # the bubble off before Pam comes in / before the push
ZOOM6 = {"0.1": (2.0, (165, 440), 0.4, 0.7)}
PUSH6 = {"2.5": (2.35, 2.9, 1.3, (265, 400), 300)}      # the approved push, after the lines (no bubble zoomed)


# v7 (16 Dec, ledger 140; Tomas: "mes neišmetam to, ką padarėme, tvarkom ir integruojame"): v6, nothing taken out;
# each bubble on its own line (TALK7), Sofía's take cut at the leaf's hit, 1.5b's display on 6, the holds trimmed
# (both audits), the climb's uneven holds. Opt-in: `python3 ctm_animatic.py v7` (v6's tables, then these)
OUTNAME = [None]
TALK7 = {"2.2b": os.path.join(STL, "ctm_2.2b_talk1.png"), "2.5": os.path.join(STL, "ctm_2.5_talk1.png"),
         "2.4b": os.path.join(STL, "ctm_2.4b_talk1.png")}         # before the shot's second line: the first bubble only
CUT7 = {"1.1_sofia": 0.86}                                         # s of the take: its start (2.25) to the hit (3.12)
LEN7 = {"K1": 1.0, "1.5": 1.5, "1.7": 1.5, "3.3": 1.0, "3.4a": 0.8, "3.5": 1.3, "3.6": 2.2}


def v7_setup():
    LEN6.update(LEN7)
    MOTION6["3.6"] = ("ctm_motion_3_6_stool_v4", ["3.6"])
    BUBOFF6["3.6"] = 0.85
    OUTNAME[0] = "v7"


# v8 (16 Dec, ledger 144): v7 plus 2.2c, Sofía's back into the lift first (Tomas's Gemini keys, ledgers 142-143)
def v8_setup():
    v7_setup()
    INS6.append(("2.2", "2.2c", 0.93))                   # after 2.2b (the same "after", so it follows it)
    MOTION6["2.2c"] = ("ctm_motion_2_2c_enter_v2", ["2.2c"])
    OUTNAME[0] = "v8"


# v9 (16 Dec, ledger 147): v8 plus 1.3, Father into the lift (ledger 146)
def v9_setup():
    v8_setup()
    MOTION6["1.3"] = ("ctm_motion_1_3_enter", ["1.3"])
    OUTNAME[0] = "v9"


# v10 (16 Dec, ledger 150): v9 plus lines v6 (grill, ledger 148): FATHER 1.7 "Check his office.", two reframes for
# a wall beside the face (ledger 149): 3.2b DON "Mm… boom.", 3.3b PAM "Coffee?"
def v10_setup():
    v9_setup()
    LEN6["1.7"] = 2.1                                    # he settles on the mark at 0.5 s; the take is 1.51 s
    INS6.extend([("3.2", "3.2b", 1.6), ("3.3", "3.3b", 1.0)])
    LINES6.update({"1.7": [("1.7_father", 0.5)], "3.2b": [("3.2_don", 0.1)], "3.3b": [("3.3_pam", 0.15)]})
    STILLS6.update({s: (os.path.join(STL, "ctm_%s_plain.png" % s), os.path.join(STL, "ctm_%s_talk.png" % s))
                    for s in ("1.7", "3.2b", "3.3b")})
    OUTNAME[0] = "v10"


TAKE11 = {}                                             # key -> take letter, over takes*.json's pick (v11 on)
DROP12 = set()
UNBUB14 = set()                                         # shots whose motion test carries a bubble to take off (v14)                                          # shots whose v1 lines are moved elsewhere (v12)


# v11 (16 Dec, ledger 151; Tomas: "you choose"): v10 with Pam's "Coffee?" take D (C's onset cut 20 ms)
def v11_setup():
    v10_setup()
    TAKE11["3.3_pam"] = "D"
    OUTNAME[0] = "v11"


# v12 (16 Dec, ledger 153; grill: "After you." into the car, Sofía behind the glass, Don's m… m… m…, pauses):
#   2.3c (blocking v3's two-shot in the car at a wider camera, B3w) after 2.3b takes "After you." / "I know." (takes.json's
#   2.3c takes); 2.4b's jam at the doors plays without words. Sofía 1.1: the whole take, low-passed and 10 dB down from
#   the hit (take M, no atrim). Don 3.2b: three hums and "boom" (take E). Pauses: Sofía's takes P ("Charming." +0.4 s,
#   "Professionally," +0.3 s); each answer 0.5 s after the line before it.
def v12_setup():
    v11_setup()
    TAKE11.update({"1.1_sofia": "M", "1.5_sofia": "P", "2.2_sofia": "P", "3.2_don": "E"})
    DROP12.add("2.4b")
    INS6.append(("2.3b", "2.3c", 2.4))
    LINES6.update({"2.3c": [("2.3c_client", 0.2), ("2.3c_sofia", 1.5)],
                   "2.2b": [("2.2_client", 0.15), ("2.2_sofia", 1.44)],
                   "2.5": [("2.5_sofia", 0.1), ("2.5_client", 1.58)]})
    LEN6.update({"2.2b": 3.2, "1.5b": 2.9, "3.2b": 2.6, "2.5": 3.3})
    INS6[:] = [(a, n, LEN6.get(n, ln)) for a, n, ln in INS6]
    BUBOFF6["2.5"] = 2.6
    PUSH6["2.5"] = (2.65, 3.2) + PUSH6["2.5"][2:]
    STILLS6["2.3c"] = (os.path.join(STL, "ctm_2.3c_plain.png"), os.path.join(STL, "ctm_2.3c_talk.png"))
    TALK7["2.3c"] = os.path.join(STL, "ctm_2.3c_talk1.png")
    OUTNAME[0] = "v12"


# v13 (16 Dec, ledger 154): v12 plus 1.1c, Tomas's Gemini video: closer, Sofía peels off the glass and buzzes the
# intercom at the open door; the light goes green (ctm_motion.buzz11c)
def v13_setup():
    v12_setup()
    INS6.append(("1.1", "1.1c", 3.4))
    MOTION6["1.1c"] = ("ctm_motion_1_1c_buzz", ["1.1c"])
    OUTNAME[0] = "v13"


# v14 (16 Dec, ledger 155): v13 with 1.1c shorter and Sofía's "Hi, I'm on the list." moved into it, said whole into
# the intercom after the green light (clean take A); 1.1pre's line goes (she is hit in silence)
def v14_setup():
    v13_setup()
    MOTION6["1.1c"] = ("ctm_motion_1_1c_buzz_v2", ["1.1c"])
    INS6[:] = [(a, n, 2.65 if n == "1.1c" else ln) for a, n, ln in INS6]
    DROP12.add("1.1pre"); UNBUB14.add("1.1pre")
    TAKE11["1.1_sofia"] = "A"
    LINES6["1.1c"] = [("1.1_sofia", 1.3)]
    STILLS6["1.1c"] = (os.path.join(STL, "ctm_1.1c_plain.png"), os.path.join(STL, "ctm_1.1c_talk.png"))
    OUTNAME[0] = "v14"


# v15 (16 Dec, ledger 156): v14 with Tomas's own recordings for Don asleep (ctm_voices/tomas/rec88, rec89; pitched
# down 2.6 semitones to Don's 96 Hz, formants kept, levels matched): 0.1 "Mmm… approved." (take T, rec 88's first),
# 3.2b "M… m… boom." (rec 89: two hums and the boom, 0.3 s apart; the bubble re-placed)
def v15_setup():
    v14_setup()
    TAKE11.update({"0.1_don": "T", "3.2_don": "T"})
    LINE_AT6["0.1_don"] = 0.75                         # after 0.1's zoom-out (0.4-0.7 s): the bubble is not zoomed
    LEN6.update({"0.1": 3.45, "3.2b": 3.2})
    INS6[:] = [(a, n, LEN6.get(n, ln)) for a, n, ln in INS6]
    STILLS6["3.2b"] = (STILLS6["3.2b"][0], os.path.join(STL, "ctm_3.2b_talk2.png"))
    OUTNAME[0] = "v15"


# v16 (16 Dec, ledger 157; Tomas: "blogai, nepermontuojam viso, pradžioj suderinam garsus"): v14's cut exactly (no
# shot or line moved), only Don's two sleep lines in Tomas's own voice, unpitched (rubberband's -2.6 st made them
# unintelligible): 0.1 take R (rec 90 take 1, the gap closed: 1.9 s, its tail runs 0.45 s over 1.1pre's silence),
# 3.2b take R (rec 91: one hum split in two, 0.25 s apart, then the boom; 2.55 s); 3.2b's bubble "M… m… boom."
def v16_setup():
    v14_setup()
    TAKE11.update({"0.1_don": "R", "3.2_don": "R"})
    STILLS6["3.2b"] = (STILLS6["3.2b"][0], os.path.join(STL, "ctm_3.2b_talk2.png"))
    OUTNAME[0] = "v16"


# v17 (16 Dec, ledger 158): v16 plus K1a "Move tomorrow to Friday." in Tomas's voice (rec 92 take 2, 3/3 heard), so
# Don is one voice asleep and awake; the cut unchanged
def v17_setup():
    v16_setup()
    TAKE11["K1_don"] = "R"
    OUTNAME[0] = "v17"


# v18 (16 Dec, ledgers 159-160; the animatic-phase grill): v17 plus FATHER 1.7 "Check for bombs." (B), Sofía waiting
# 0.6 s after 3.2b (1.5b's plain still, "1.5w"), trims (1.2 1.2->1.0, 1.3 by its v2 test 1.5->1.2, 2.1a 1.2->0.8, 2.1
# 1.5->1.1), three cut-ins on the dry lines (PUNCH), and the sound pass: ctm_sound.py's effects and the mystery cue
# (SFX18, a second track under the voices)
SFX18 = [None]


def v18_setup():
    v17_setup()
    LINES6["1.7"] = [("1.7_father_b", 0.5)]
    STILLS6["1.7"] = (STILLS6["1.7"][0], os.path.join(STL, "ctm_1.7_talk_b.png"))
    INS6.append(("3.2", "1.5w", 0.6))
    STILLS6["1.5w"] = (os.path.join(STL, "ctm_1.5b_plain.png"), os.path.join(STL, "ctm_1.5b_plain.png"))
    LEN6.update({"1.2": 1.0, "1.3": 1.2, "2.1a": 0.8, "2.1": 1.1})
    MOTION6["1.3"] = ("ctm_motion_1_3_enter_v2", ["1.3"])
    PUNCH.update({"1.4b": (0.5, 1.12, (520, 530)), "1.5b": (1.3, 1.15, (360, 530)), "3.6b": (0.35, 1.15, (40, 200))})
    SFX18[0] = os.path.join(OUT, "ctm_sound_v18.wav")
    OUTNAME[0] = "v18"


# v19 (17 Dec, ledgers 161-165): the grill's polish. Mouths and blinks on every dialogue still (ctm_lips, Tomas
# "Tinka" on the 2.2b strip), and the trims picked after pushback: 3.2 and 3.3 to 0.5 s, 2.4r and K1 to 0.4 s.
LIPS19 = [False]


def v19_setup():
    v18_setup()
    LEN6.update({"3.2": 0.5, "3.3": 0.5, "2.4r": 0.4, "K1": 0.4})
    LIPS19[0] = True
    SFX18[0] = os.path.join(OUT, "ctm_sound_v19.wav")
    OUTNAME[0] = "v19"


# v20 (17 Dec, ledger 167): 2.5 pick A. Father stands by the bench (ctm_2.5f_*); after Sofía's line the camera
# pushes in on the Client until Father and Sofía are out, and "Is he awake?" goes on the pushed still (rendered at 3x).
OVER20 = {}                     # sid -> (new plain, old plain): what differs is laid over the motion test (Father)
_OVER = {}
PUSH20 = {}                     # sid -> (from s, to s, window x0 y0 x1 y1 at 540, pushed plain, pushed talk)


def v20_setup():
    v19_setup()
    STILLS6["2.5"] = (os.path.join(STL, "ctm_2.5f_plain.png"), os.path.join(STL, "ctm_2.5f_talk.png"))
    TALK7["2.5"] = os.path.join(STL, "ctm_2.5f_talk1.png")
    OVER20["2.5"] = (os.path.join(STL, "ctm_2.5f_plain.png"), os.path.join(STL, "ctm_2.5_plain.png"))
    PUSH20["2.5"] = (1.12, 1.52, (125, 216, 365, 643), os.path.join(STL, "ctm_2.5p_plain.png"),
                     os.path.join(STL, "ctm_2.5p_talk.png"))
    SFX18[0] = os.path.join(OUT, "ctm_sound_v20.wav")
    OUTNAME[0] = "v20"


def v21_setup():
    """v21 (17 Dec, ledger 170): v20 with the mouths followed on the motion-test shots (ctm_lips.TRACK)"""
    v20_setup()
    SFX18[0] = os.path.join(OUT, "ctm_sound_v21.wav")
    OUTNAME[0] = "v21"


# v22 (17 Dec, ledgers 173-175): the G4 grill's picks. Sofía names the Client as the compact snaps (2.1a, now 1.6 s:
# the snap was cut at 0.8); "Meanwhile, downstairs" on top; an insert of the guard's ear on the coffee machine after
# "Coffee?" (3.3c); the forehead print darker and a push to it on "Clear." (3.6); the machine's light goes red and it
# smokes after "Not anymore." (3.6c).
CARD22 = {}                     # sid -> (from s, to s, text)
GEN22 = {}                      # sid -> fn(t_in) -> HxWx3 uint8: a shot drawn per frame
PRINT22 = {}                    # sid -> box: the forehead print made darker in a motion test


def v22_setup():
    v21_setup()
    LINES6["2.1a"] = [("2.1a_sofia", 0.35)]
    LEN6["2.1a"] = 1.6
    STILLS6["2.1a"] = (os.path.join(STL, "ctm_2.1a_plain.png"), os.path.join(STL, "ctm_2.1a_talk.png"))
    CARD22["2.1a"] = (0.0, 1.1, "Meanwhile, downstairs")
    INS6.append(("3.3", "3.3c", 0.8))                                 # after 3.3b (the same "after")
    STILLS6["3.3c"] = (os.path.join(STL, "ctm_3.3c_plain.png"), os.path.join(STL, "ctm_3.3c_plain.png"))
    PUNCH["3.3c"] = (0.0, 1.08, (300, 330), 0.8)                     # a slow push on the ear at the machine
    PRINT22.update({"3.6": (222, 228, 292, 322), "3.6b": (222, 222, 302, 310)})
    PUNCH["3.6"] = (0.0, 1.3, (262, 285), 0.6)
    INS6.append(("3.6b", "3.6c", 0.9))
    STILLS6["3.6c"] = (os.path.join(STL, "ctm_3.6c_base.png"), os.path.join(STL, "ctm_3.6c_base.png"))
    GEN22["3.6c"] = smoke22
    SFX18[0] = os.path.join(OUT, "ctm_sound_v22.wav")
    OUTNAME[0] = "v22"


def card22(arr, text):
    """narration at the top, under the bar (y 96): the bubbles' white box and ink, no tail"""
    import cairo, kit, speech
    h, w, _ = arr.shape
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h)
    buf = np.ndarray((h, w, 4), np.uint8, surf.get_data())
    buf[..., 0] = arr[..., 2]; buf[..., 1] = arr[..., 1]; buf[..., 2] = arr[..., 0]; surf.mark_dirty()
    c = cairo.Context(surf)
    c.select_font_face(kit.FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(34)
    tw = c.text_extents(text).x_advance
    bw, bh = tw + 40, 56
    x0, y0 = (w - bw) / 2, 100
    r = 10
    c.new_sub_path(); c.arc(x0 + bw - r, y0 + r, r, -math.pi / 2, 0); c.arc(x0 + bw - r, y0 + bh - r, r, 0, math.pi / 2)
    c.arc(x0 + r, y0 + bh - r, r, math.pi / 2, math.pi); c.arc(x0 + r, y0 + r, r, math.pi, 1.5 * math.pi); c.close_path()
    c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(0.13, 0.1, 0.09); c.set_line_width(3); c.stroke()
    c.move_to(x0 + 20, y0 + 39); c.show_text(text)
    surf.flush()
    out = np.empty_like(arr); out[..., 0] = buf[..., 2]; out[..., 1] = buf[..., 1]; out[..., 2] = buf[..., 0]
    return out


_BG22 = {}


def print22(arr, box, gain=2.4):
    """the forehead print on the glass, its difference from the glass around it made `gain` times stronger"""
    import cv2
    x0, y0, x1, y1 = box
    a = arr.astype(np.float32)
    if box not in _BG22:                                              # the glass's own colour, taken once (later frames
        ring = np.concatenate([a[y0 - 6:y0, x0:x1].reshape(-1, 3), a[y1:y1 + 6, x0:x1].reshape(-1, 3)])  # have a guard
        _BG22[box] = np.median(ring, axis=0)                          # in the ring and turned the print black)
    bg = _BG22[box]
    m = np.zeros(arr.shape[:2], np.float32)
    cv2.ellipse(m, ((x0 + x1) // 2, (y0 + y1) // 2), ((x1 - x0) // 2, (y1 - y0) // 2), 0, 0, 360, 1.0, -1)
    m = cv2.GaussianBlur(m, (0, 0), 4)[..., None]
    reg = bg + (a - bg) * gain
    return np.clip(a * (1 - m) + reg * m, 0, 255).astype(np.uint8)


SMOKE22 = {"light": (352, 486), "top": (378, 436), "k": 1.0}   # v38: moved with the machine-alone frame


def smoke22(t_in):
    """3.6c: the machine after the guards' visit: its green light turns red, then dark smoke puffs out of the top"""
    import cairo
    base = np.asarray(Image.open(STILLS6["3.6c"][0]).convert("RGB").resize((W, H), Image.LANCZOS))
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    buf = np.ndarray((H, W, 4), np.uint8, surf.get_data())
    buf[..., 0] = base[..., 2]; buf[..., 1] = base[..., 1]; buf[..., 2] = base[..., 0]; surf.mark_dirty()
    c = cairo.Context(surf)
    if t_in >= 0.12:                                                  # the light: red, with a glow
        lx, ly = SMOKE22["light"]; tx, ty = SMOKE22["top"]; kk = SMOKE22["k"]
        g = cairo.RadialGradient(lx, ly, 2 * kk, lx, ly, 26 * kk)
        g.add_color_stop_rgba(0, 1, 0.25, 0.2, 0.75); g.add_color_stop_rgba(1, 1, 0.1, 0.1, 0)
        c.set_source(g); c.arc(lx, ly, 26 * kk, 0, 2 * math.pi); c.fill()
        c.set_source_rgb(0.9, 0.12, 0.1); c.arc(lx, ly, 9 * kk, 0, 2 * math.pi); c.fill()
    u = max(0.0, (t_in - 0.3) / 0.6)
    if u > 0:                                                         # dark smoke out of the top: soft lumps, rising, growing
        for k, (dx, dt) in enumerate(((0, 0.0), (-18, 0.15), (16, 0.3), (-4, 0.45))):
            v = max(0.0, min(1.0, (u - dt) / (1 - dt))) if u > dt else 0.0
            if v <= 0:
                continue
            tx, ty = SMOKE22["top"]; kk = SMOKE22["k"]
            x, y, r = tx + (dx + 8 * v) * kk, ty - 100 * v * kk, (12 + 24 * v) * kk
            for ox, oy, rr in ((0, 0, 1.0), (-0.55, 0.25, 0.7), (0.55, 0.2, 0.75), (0.1, -0.45, 0.7)):
                cx_, cy_, R = x + ox * r, y + oy * r, rr * r
                g = cairo.RadialGradient(cx_, cy_, R * 0.2, cx_, cy_, R)
                a = 0.85 - 0.35 * v
                g.add_color_stop_rgba(0, 0.2, 0.19, 0.21, a); g.add_color_stop_rgba(0.7, 0.26, 0.25, 0.27, a * 0.8)
                g.add_color_stop_rgba(1, 0.3, 0.3, 0.32, 0)
                c.set_source(g); c.arc(cx_, cy_, R, 0, 2 * math.pi); c.fill()
    surf.flush()
    out = np.empty_like(base); out[..., 0] = buf[..., 2]; out[..., 1] = buf[..., 1]; out[..., 2] = buf[..., 0]
    return out


# v23 (17 Dec, ledger 176): Tomas: "the cut makes it two films". The same shots intercut: the office and Sofía's
# way up with the Client cross-cut, and both lines meet at Father in 2.5. 1.5w and the "Meanwhile" card go.
ORDER23 = []
SPANS23 = []


def v23_setup():
    v22_setup()
    INS6[:] = [x for x in INS6 if x[1] != "1.5w"]
    CARD22.clear()
    ORDER23[:] = ["0.1", "1.1pre", "1.1", "1.1c", "1.2", "1.3", "1.4a", "1.4b", "1.5", "1.5b", "1.6", "1.7",
                  "3.1a", "3.1b", "3.2", "3.2b",
                  "2.1a", "2.1", "2.2", "2.2b", "2.2c",
                  "3.3", "3.3b", "3.3c",
                  "2.3b", "2.3c",
                  "3.4a", "3.4b", "3.5", "3.6", "3.6b", "3.6c",
                  "2.4", "2.4c", "2.4r", "2.4b", "2.5", "K1a", "K1"]
    SPANS23[:] = [("mystery", "1.2", "3.2b"), ("vibes", "2.1a", "2.2c"), ("mystery", "3.3", "3.3c"),
                  ("lounge", "2.3b", "2.3c"), ("mystery", "3.4a", "3.6c")]
    SFX18[0] = os.path.join(OUT, "ctm_sound_v23.wav")
    OUTNAME[0] = "v23"


def v24_setup():
    """v24 (17 Dec, ledger 178): two of my additions taken back (Tomas "taip darom"): 2.5 as in v19 (no Father, no
    push: "He's expecting you." had a third person to belong to) and the 3.3c insert (it repeated 3.3b and read as
    sniffing)"""
    v23_setup()
    STILLS6["2.5"] = (os.path.join(STL, "ctm_2.5_plain.png"), os.path.join(STL, "ctm_2.5_talk.png"))
    TALK7["2.5"] = os.path.join(STL, "ctm_2.5_talk1.png")
    PUSH20.pop("2.5", None); OVER20.pop("2.5", None)
    INS6[:] = [x for x in INS6 if x[1] != "3.3c"]
    ORDER23.remove("3.3c")
    SPANS23[:] = [(c, a, "3.3b" if b == "3.3c" else b) for c, a, b in SPANS23]
    SFX18[0] = os.path.join(OUT, "ctm_sound_v24.wav")
    OUTNAME[0] = "v24"


def v25_setup():
    """v25 (17 Dec, ledger 181): 3.4a is the plant, from Tomas's Gemini video (ctm_motion.plant34a, 1.77 s)"""
    v24_setup()
    MOTION6["3.4a"] = ("ctm_motion_3_4a_plant", ["3.4a"])
    LEN6["3.4a"] = 1.77
    SFX18[0] = os.path.join(OUT, "ctm_sound_v25.wav")
    OUTNAME[0] = "v25"


def v26_setup():
    """v26 (17 Dec, ledger 184): Tomas "išmetam, ko nereikia": the still shots with no line and no beat go (1.2 the
    three standing, 3.2 before "boom", 2.1 the wide walk, 3.3 the office before "Coffee?", 3.4b the nod after the
    plant, 2.4 / 2.4c / 2.4r the arrival and the elbow); 3.5 Pam's wipe 1.3 -> 0.6 s"""
    v25_setup()
    for k in ("1.2", "3.2", "2.1", "3.3", "3.4b", "2.4", "2.4c", "2.4r"):
        ORDER23.remove(k)
    LEN6["3.5"] = 0.6
    SPANS23[:] = [("mystery", "1.3", "3.2b"), ("vibes", "2.1a", "2.2c"), ("mystery", "3.3b", "3.3b"),
                  ("lounge", "2.3b", "2.3c"), ("mystery", "3.4a", "3.6c")]
    DROP26[:] = ["1.2", "3.2", "2.1", "3.3", "3.4b", "2.4", "2.4c", "2.4r"]
    SFX18[0] = os.path.join(OUT, "ctm_sound_v26.wav")
    OUTNAME[0] = "v26"


DROP26 = []


ARM27 = {}                      # sid -> (aligned paint, mask, from s): a painted arm laid over a test from then on
_ARM27 = {}


def v27_setup():
    """v27 (17 Dec, ledger 187): 2.5, Sofía's open palm toward the door on "He's expecting you." (Tomas's Gemini paint
    from her library's palm pose; her arm and side cut against the plain frame)"""
    v26_setup()
    G = os.path.join(HERE, "..", "coming-to-the-meeting", "gemini", "received_17dec", "palm")
    ARM27["2.5"] = (os.path.join(G, "palm_2_5_aligned.png"), os.path.join(G, "palm_2_5_mask.png"), 0.1)
    SFX18[0] = os.path.join(OUT, "ctm_sound_v27.wav")
    OUTNAME[0] = "v27"


NOMO28 = []
UPTO = [float(os.environ.get("CTM_UPTO", "0") or 0)]          # seconds: render only the shots that start before
UNBUB32 = set()                                          # v32: strip the test's own bubble even with a line on


def v28_setup():
    """v28 (17 Dec, ledger 198): 2.5 on the 6th floor's new set (Tomas "tvarkom, A"): the still with the Client one
    step toward the door, Sofía's palm from the new Gemini paint, both lines placed again; the old motion and arm cut out"""
    v27_setup()
    import ctm_lips
    ARM27.pop("2.5", None)
    MOTION6["2.5"] = ("ctm_motion_2_5_n", ["2.5"])                 # the new still held, so the push and the bubble-off run
    STILLS6["2.5"] = (os.path.join(STL, "ctm_2.5n_palm540.png"), os.path.join(STL, "ctm_2.5n_talk.png"))
    TALK7["2.5"] = os.path.join(STL, "ctm_2.5n_talk1.png")
    ctm_lips.FACES["2.5"] = dict(ctm_lips.FACES["2.5"])
    ctm_lips.FACES["2.5"]["client"] = dict(mouth=(408, 459), w=10, erase=(31, 9), lip=None,
                                          eyes=[(386, 421, 9, 8), (419, 419, 9, 8)])
    PUSH6["2.5"] = PUSH6["2.5"][:3] + ((403, 440),) + PUSH6["2.5"][4:]
    SFX18[0] = os.path.join(OUT, "ctm_sound_v28.wav")
    OUTNAME[0] = "v28"


def v29_setup():
    """v29 (17 Dec, ledger 199-200): "Mm... approved." from Tomas's new recording 93, take 2, whole (v16's take R was
    his recording 90 spliced, the gap closed: that splice read as a bad recording); 3.2's boom stays his take R"""
    v28_setup()
    TAKE11["0.1_don"] = "H2"
    SFX18[0] = os.path.join(OUT, "ctm_sound_v29.wav")
    OUTNAME[0] = "v29"


def v30_setup():
    """v30 (17 Dec, ledger 201): the 6th floor's new set in 1.6 (the walk out re-rendered), 1.7 (both guards beside
    Father, his point at the glass door from 0.4 s, Tomas's Gemini paint) and 2.4b (the two paints' faces and arm only)"""
    v29_setup()
    MOTION6["1.6"] = ("ctm_motion_1_6_out_s6", ["1.6"])
    MOTION6["1.7"] = ("ctm_motion_1_7_s6", ["1.7"])
    STILLS6["1.7"] = (os.path.join(STL, "ctm_1.7p_plain540.png"), os.path.join(STL, "ctm_1.7n_talk.png"))
    MOTION6["2.4b"] = ("ctm_motion_2_4b_lines_s6", ["2.4b"])      # kept for the record; the shot itself is cut:
    DROP26.append("2.4b"); ORDER23.remove("2.4b")                    # Tomas: the elbow scene was agreed out
    SFX18[0] = os.path.join(OUT, "ctm_sound_v30.wav")
    OUTNAME[0] = "v30"


def v31_setup():
    """v31 (17 Dec, ledger 202, Tomas's notes on v29): "Charming…" (1.5b) straight after "See you soon." and before
    the press (1.5); the wide 2.2 out; K1a reframed (cam 445, Don 127 px left, the frame balanced)"""
    v30_setup()
    import ctm_lips
    i = ORDER23.index("1.5"); ORDER23.remove("1.5b"); ORDER23.insert(i, "1.5b")
    DROP26.append("2.2"); ORDER23.remove("2.2")
    STILLS6["1.5b"] = (os.path.join(STL, "ctm_1.5b2_plain.png"), os.path.join(STL, "ctm_1.5b2_talk.png"))  # display on 2:
                                                                     # the lift has just left, 1.5 then counts 3-5
    STILLS6["K1a"] = (os.path.join(STL, "ctm_K1an_plain.png"), os.path.join(STL, "ctm_K1an_talk.png"))
    TAKE11["0.1_don"] = "H2s"            # Tomas: "approved" ran to 0:04 over Sofía; his hum held 0.45 s, not 1.16 s
    LINE_AT6["0.1_don"] = 0.45; LEN6["0.1"] = 3.3   # the whole line inside 0.1 (ends 3.2 s)
    ZOOM6["0.1"] = ZOOM6["0.1"][:2] + (0.2, 0.42)   # the zoom-out done before the bubble
    MOTION6["1.4a"] = ("ctm_motion_1_4_lift_watch_m1", ["1.4a", "1.4b"])   # Sofía on her 1.3 mark (no jump)
    SPANS23[0] = ("mystery", "0.1", SPANS23[0][2])   # Tomas: silence 0:03-0:07; the music from the first frame
    f = dict(ctm_lips.FACES["K1a"]["don"]); f["mouth"] = (f["mouth"][0] - 127, f["mouth"][1])
    ctm_lips.FACES["K1a"] = {"don": f}
    SFX18[0] = os.path.join(OUT, "ctm_sound_v31.wav")
    OUTNAME[0] = "v31"


def v32_setup():
    """v32 (17 Dec, ledger 204, Tomas "B"): the door in its order: Sofía at the intercom says "Hi, I'm on the list."
    with the door shut (the door test's first frame held 1.6 s), then the guard opens it and Father comes; 1.1c out"""
    v31_setup()
    import ctm_lips
    HOLD = 1.6
    PAD6["1.1pre"] = round(HOLD * FPS)
    LEN6["1.1pre"] = 1.0 + HOLD
    LINES6["1.1pre"] = [("1.1_sofia", 0.15)]
    LINES6.pop("1.1c", None); ORDER23.remove("1.1c"); DROP26.append("1.1c")
    STILLS6["1.1pre"] = (os.path.join(STL, "ctm_1.1pre_hold_plain.png"), os.path.join(STL, "ctm_1.1pre_hold_talk.png"))
    BUBOFF6["1.1pre"] = HOLD - 0.05; UNBUB32.add("1.1pre")
    JOLT5["1.1pre"] = (JOLT5["1.1pre"][0] + HOLD, JOLT5["1.1pre"][1])
    ctm_lips.FACES["1.1pre"] = {"sofia": dict(mouth=(350, 522), w=5, erase=(9, 5), lip=ctm_lips.RED,
                                               eyes=[(342, 504, 6, 5), (362, 504, 6, 5)], blink=False)}
    SFX18[0] = os.path.join(OUT, "ctm_sound_v32.wav")
    OUTNAME[0] = "v32"


def v33_setup():
    """v33 (17 Dec, ledger 205, Tomas "B": "I don't see her go in anywhere"): 1.1 is now the way in: Father walks
    through the held door, Sofía comes out from behind the leaf and follows him (ctm_motion.enter11, 2.6 s)"""
    v32_setup()
    MOTION6["1.1pre"] = (MOTION6["1.1pre"][0], ["1.1pre"])
    MOTION6["1.1"] = ("ctm_motion_1_1_enter", ["1.1"])
    LEN6["1.1"] = 2.6
    SFX18[0] = os.path.join(OUT, "ctm_sound_v33.wav")
    OUTNAME[0] = "v33"


def v34_setup():
    """v34 (17 Dec, ledger 206, Tomas "B"): no walk into the building from the street (the rig walks only toward the
    lens); the cut on Father's step at the held door (1.1), then 1.2n: the lobby from inside (A1), Father and Sofía
    come in through the open leaf toward the lens (ctm_motion.inside12, 2.3 s); v33's walk-away shot not used"""
    v32_setup()
    INS6.append(("1.1", "1.2n", 2.3))
    ORDER23.insert(ORDER23.index("1.1") + 1, "1.2n")
    MOTION6["1.2n"] = ("ctm_motion_1_2_inside", ["1.2n"])
    SFX18[0] = os.path.join(OUT, "ctm_sound_v34.wav")
    OUTNAME[0] = "v34"


def v35_setup():
    """v35 (17 Dec, ledger 207, Tomas's ground-floor order): they come in from the threshold at a closer camera
    (A1n) and Father, stopped, says "My men go in first." there (not in 1.4a); "See you soon." in the lift; Sofía only
    "Charming." (his cut); her press; then 2.1a "The Client. Of course." straight after, on the ground floor (no
    "Meanwhile" card); Don's "Mm… boom." is his rec 91 take whole (W), not v16's three-piece splice"""
    v34_setup()
    MOTION6["1.2n"] = ("ctm_motion_1_2_inside_c", ["1.2n"])          # A1t: a long lens, the two fill the frame
    INS6[:] = [(a, n, 3.9 if n == "1.2n" else ln) for a, n, ln in INS6]
    LINES6["1.2n"] = [("1.3_father", 1.35)]
    import ctm_lips
    STILLS6["1.2n"] = (os.path.join(STL, "ctm_1.2nc_plain.png"), os.path.join(STL, "ctm_1.2nc_talk.png"))
    ctm_lips.FACES["1.2n"] = {"father": dict(mouth=(302, 396), w=13, erase=(22, 8), lip=None,
                                             eyes=[(274, 350, 14, 9), (330, 350, 14, 9)], blink=False)}
    DROP12.add("1.4a")
    TAKE11["1.5_sofia"] = "Pc"
    STILLS6["1.5b"] = (os.path.join(STL, "ctm_1.5b3_plain.png"), os.path.join(STL, "ctm_1.5b3_talk.png"))
    ORDER23.remove("2.1a"); ORDER23.insert(ORDER23.index("1.5") + 1, "2.1a")
    CARD22.pop("2.1a", None)
    SPANS23[:] = [(c, "2.2b" if a == "2.1a" else a, b) for c, a, b in SPANS23]
    TAKE11["3.2_don"] = "W"
    SFX18[0] = os.path.join(OUT, "ctm_sound_v35.wav")
    OUTNAME[0] = "v35"


def v36_setup():
    """v36 (17 Dec, ledger 210, Tomas: the opening too wide; the Client must come up to her): 1.1pre and 1.1 framed
    in (PUNCH from 0 s); 2.1a the Client walks from the door to her shoulder (ctm_motion.client21a, 2.2 s)"""
    v35_setup()
    PUNCH["1.1pre"] = (0.0, 1.3, (215, 560))                     # her whole line stays in the frame
    PUNCH["1.1"] = (0.0, 1.25, (220, 600))
    MOTION6["2.1a"] = ("ctm_motion_2_1a_client", ["2.1a"])
    LEN6["2.1a"] = 2.2
    LINES6["2.1a"] = [("2.1a_sofia", 0.6)]
    MOTION6["1.4a"] = ("ctm_motion_1_4_lift_watch_m2", ["1.4a", "1.4b"])   # Tomas: 0:12 too long: 1.4a 2.4 -> 0.5 s
    LEN6["1.4a"] = 0.5
    SFX18[0] = os.path.join(OUT, "ctm_sound_v36.wav")
    OUTNAME[0] = "v36"


def v37_setup():
    """v37 (17 Dec, ledger 212, Tomas: the guards' hands in 3.1 read as lumps): 3.1a/3.1b with the film's Gemini clasp
    laid over the old disc hands of both guards, frame by frame (ctm_motion.clasp31)"""
    v36_setup()
    MOTION6["3.1a"] = ("ctm_motion_3_1_door_v6", ["3.1a", "3.1b"])
    import ctm_lips                                  # 3.2b (Tomas: the props out; the review: Don left, the guard apart)
    STILLS6["3.2b"] = (os.path.join(STL, "ctm_3.2bn_plain.png"), os.path.join(STL, "ctm_3.2bn_talk.png"))
    ctm_lips.FACES["3.2b"] = {"don": dict(ctm_lips.FACES["3.2b"]["don"], mouth=(169, 552), w=10, erase=(16, 10))}
    SFX18[0] = os.path.join(OUT, "ctm_sound_v37.wav")
    OUTNAME[0] = "v37"


def v38_setup():
    """v38 (17 Dec, ledger 216, Tomas's pick from the grill, finally): 3.6c the machine alone, no Pam (office
    reframe 3.6c at (826, 300, 3.2)); its light and smoke moved and scaled with it"""
    v37_setup()
    STILLS6["3.6c"] = (os.path.join(STL, "ctm_3.6cm_plain.png"), os.path.join(STL, "ctm_3.6cm_plain.png"))
    SMOKE22.update({"light": (111, 368), "top": (180, 296), "k": 1.7})
    SFX18[0] = os.path.join(OUT, "ctm_sound_v38.wav")
    OUTNAME[0] = "v38"


def v39_setup():
    """v39 (17 Dec, ledger 217, Tomas: no name card on Don anywhere; "DON, FOUNDER" under the portrait): 3.2b and K1a
    re-rendered with his badge off (CTM_NOBADGE); the portrait's badge painted out and its brass plate lettered
    (bld_rooms.PORTRAIT_CARD) in 1.7 and 2.5, their Gemini paints laid again over the new renders. 0.1 waits for a
    Gemini paint (its plate is a paint; two tries at painting the badge out by code failed)"""
    v38_setup()
    import ctm_lips
    STILLS6["3.2b"] = (os.path.join(STL, "ctm_3.2bnb_plain.png"), os.path.join(STL, "ctm_3.2bnb_talk.png"))
    STILLS6["K1a"] = (os.path.join(STL, "ctm_K1anb_plain.png"), os.path.join(STL, "ctm_K1anb_talk.png"))
    MOTION6["1.7"] = ("ctm_motion_1_7_s6c", ["1.7"])
    STILLS6["1.7"] = (os.path.join(STL, "ctm_1.7pc_plain540.png"), os.path.join(STL, "ctm_1.7nc_talk.png"))
    MOTION6["2.5"] = ("ctm_motion_2_5_nc", ["2.5"])
    STILLS6["2.5"] = (os.path.join(STL, "ctm_2.5nc_palm540.png"), os.path.join(STL, "ctm_2.5nc_talk.png"))
    TALK7["2.5"] = os.path.join(STL, "ctm_2.5nc_talk1.png")
    SFX18[0] = os.path.join(OUT, "ctm_sound_v39.wav")
    OUTNAME[0] = "v39"


def v40_setup():
    """v40 (17 Dec, ledger 218, Tomas: old lips left on Sofía's and Don's faces, the Client too): measured at 4x on the
    plain frames. 2.1a: the oval too small for her full lips and off-centre (a red crescent left): (373, 610), 22x12.
    0.1: Don's tilted mouth's ends left as two dots: inpainted along his tilt (ctm_lips "inpaint", the oval turned by
    ang). 2.5 the Client: the flat skin oval showed as a lighter patch on his shaded chin and his smirk's curl stayed:
    inpainted, centred on the smirk"""
    v39_setup()
    import ctm_lips as L
    L.FACES["2.1a"]["sofia"] = dict(L.FACES["2.1a"]["sofia"], mouth=(373, 610), erase=(22, 12), w=13)
    L.FACES["0.1"]["don"] = dict(L.FACES["0.1"]["don"], inpaint=True, erase=(24, 11))
    L.FACES["2.5"]["client"] = dict(L.FACES["2.5"]["client"], mouth=(408, 457), erase=(27, 13), inpaint=True)
    L.FACES["K1a"]["don"] = dict(L.FACES["K1a"]["don"], inpaint=True, erase=(26, 12))
    L.FACES["3.2b"]["don"] = dict(L.FACES["3.2b"]["don"], inpaint=True, erase=(22, 11))
    SFX18[0] = os.path.join(OUT, "ctm_sound_v40.wav")
    OUTNAME[0] = "v40"


def v41_setup():
    """v41 (17 Dec, ledgers 219-221, the cuts audit): 1.2n both guards come in first and go out past the lens, then
    Father and Sofía (ctm_motion IN_12C, 4.6 s, his line as he stops); 2.1a at the lift where 1.5 left her, the whole
    lobby behind her, the Client walks from the street door to her shoulder (client21b, 2.9 s); 3.5 out (the guards
    vanished in it)"""
    v40_setup()
    MOTION6["1.2n"] = ("ctm_motion_1_2_inside_d", ["1.2n"])
    INS6[:] = [(a, n, 4.6 if n == "1.2n" else ln) for a, n, ln in INS6]
    LINES6["1.2n"] = [("1.3_father", 2.1)]
    MOTION6["2.1a"] = ("ctm_motion_2_1a_lift", ["2.1a"])
    LEN6["2.1a"] = 2.9
    LINES6["2.1a"] = [("2.1a_sofia", 1.55)]
    DROP26.append("3.5"); ORDER23.remove("3.5")
    SFX18[0] = os.path.join(OUT, "ctm_sound_v41.wav")
    OUTNAME[0] = "v41"


def v42_setup():
    """v42 (17 Dec, ledger 222, the animation list): 1.3 out (they came in and he spoke in 1.2n); 1.5b 1.3 s, the
    lift's display steps 2 -> 3 as it climbs with Father; 3.1 re-timed (the four keys held 6/10/12/12 frames: the
    first 0.6 s of nothing gone); 3.2b the guard bows over the sleeping Don and straightens (bld_office.GUARD32_LEAN);
    2.3c the lift's jolt as it starts; K1a he breathes and the REVIEW TOMORROW tag sways"""
    v41_setup()
    DROP26.append("1.3"); ORDER23.remove("1.3")
    MOTION6["1.5b"] = ("ctm_motion_1_5b_lift", ["1.5b"]); LEN6["1.5b"] = 1.3
    MOTION6["3.1a"] = ("ctm_motion_3_1_door_v7", ["3.1a", "3.1b"]); LEN6["3.1a"] = 0.53; LEN6["3.1b"] = 0.8
    MOTION6["3.2b"] = ("ctm_motion_3_2b_bow", ["3.2b"])
    JOLT5["2.3c"] = (0.08, [(0, 4), (0, -3), (0, 2), (0, -1)])
    MOTION6["K1a"] = ("ctm_motion_K1a_life", ["K1a"])
    SFX18[0] = os.path.join(OUT, "ctm_sound_v42.wav")
    OUTNAME[0] = "v42"


def v43_setup():
    """v43 (17 Dec, ledger 223, the still shots): 1.1pre the intercom's LED blinks red while she speaks, green when
    she is let in (the hold baked into ctm_motion_1_1_door_v8); 3.3b reframed (760, 300, 2.4: Pam, the machine and
    the bowed guard fill the frame) and the guard nods at the machine; 2.2b a slow push over the shot; 2.3b 1.2 s
    (the press and the hands back, the long hold cut)"""
    v42_setup()
    import ctm_lips as L
    MOTION6["1.1pre"] = ("ctm_motion_1_1_door_v8", MOTION6["1.1pre"][1]); PAD6["1.1pre"] = 0
    MOTION6["3.3b"] = ("ctm_motion_3_3b_nod", ["3.3b"])
    STILLS6["3.3b"] = (os.path.join(STL, "ctm_3.3bn_plain.png"), os.path.join(STL, "ctm_3.3bn_talk.png"))
    L.FACES["3.3b"] = {"pam": dict(L.FACES["3.3b"]["pam"], mouth=(118, 405), w=17, erase=(28, 10),
                                   eyes=[(87, 360, 17, 9), (147, 360, 17, 9)])}
    PUNCH["2.2b"] = (0.0, 1.08, (270, 430), 3.2)
    LEN6["2.3b"] = 1.2
    MOTION6["1.7"] = ("ctm_motion_1_7_heads", ["1.7"])    # the guards turn their heads to the door at 0.9 s (Gemini)
    NOCARD43.update({"0.1": (0, 380, 170, 700), "3.6": (0, 150, 330, 700), "3.6b": (0, 150, 330, 700)})   # Tomas: no cards
    SFX18[0] = os.path.join(OUT, "ctm_sound_v43.wav")
    OUTNAME[0] = "v43"


def v50_setup():
    """v50 (1 Jan 2027, fix process step 2, Tomas "darom"): the working version of the fix round. Breath and a nod on
    the stressed syllable on every held painting with people (ctm_life50, rules-motion §2/§2b/§7). Picture only."""
    v49_setup()
    LIFE50[0] = True
    import ctm_lips                                                    # step 2, acting in the rigs (Tomas "Vaidyba riguose")
    ACT50 = ["1.5b", "2.2b", "2.3c"]                                                   # shots re-drawn by ctm_act50 (the canon lean)
    for sid in ACT50:
        MOTION6[sid] = ("ctm_motion_%s_act" % sid.replace(".", "_"), [sid])
        ctm_lips.OFFS[sid] = os.path.join(OUT, "ctm_motion_%s_act_faces.json" % sid.replace(".", "_"))
        import ctm_life50
        ctm_life50.PEOPLE.pop(sid, None)                               # its breath is in the rig now
    # head boxes acted over the approved clips (ctm_act50.composite_14b, head_composite): 1.4b Father, 2.5 the Client
    # found 1 Jan: since v49 cut 1.4a, the watch clip (keyed to 1.4a) was skipped, so 1.4b showed a still: no pocket
    # watch, no doors closing. 1.4b now plays its own part of the clip (frames 15-86, acted)
    MOTION6["1.4b"] = ("ctm_motion_1_4b_act", ["1.4b"])
    BUBOFF6["1.4b"] = 2.25                                             # the bubble off as his line ends (it stood on the shut doors)
    MOTION6["2.5"] = ("ctm_motion_2_5_act", ["2.5"])
    for sid in ("1.4b", "2.5"):
        ctm_lips.OFFS[sid] = os.path.join(OUT, "ctm_motion_%s_act_faces.json" % sid.replace(".", "_"))
        ctm_life50.PEOPLE.pop(sid, None)
    # step 3 (1 Jan): 1.3 from Tomas's four paints with Father carried between them (ctm_act50.key13); 36 frames as before
    MOTION6["1.3"] = ("ctm_motion_1_3_act", ["1.3"])
    ctm_life50.PEOPLE.pop("1.3", None)
    # step 3: 2.3b, the Client's arm comes in to meet her finger, then goes again and presses 6 (ctm_act50.key23b)
    MOTION6["2.3b"] = ("ctm_motion_2_3b_act", ["2.3b"])
    # step 3: 1.7, the guards dip and snap up onto their head turn, whole figures (ctm_act50.key17)
    MOTION6["1.7"] = ("ctm_motion_1_7_act", ["1.7"])
    # 1.5 (Tomas "A"): the wide shot 0.6 s, then her finger on the call button close up (ctm_insert15, Payday's hand)
    MOTION6["1.5"] = ("ctm_motion_1_5_insert", ["1.5"])
    ctm_life50.PEOPLE.pop("1.5", None)
    # 3.6b: Pam's four wipe keys, pose to pose (ctm_act50.key36b); the print on the glass fades as she wipes
    MOTION6["3.6b"] = ("ctm_motion_3_6b_act", ["3.6b"])
    ctm_life50.PEOPLE.pop("3.6b", None)
    # step 4: the mouths open with the voice frame by frame inside each 12 fps code (ctm_lips.LOUD30)
    ctm_lips.LOUD30[0] = True
    STILLS6["3.2b"] = (STILLS6["3.2b"][0], os.path.join(STL, "ctm_3.2bnb_talk_tail.png"))   # polish 2 (K12): the tail on his cheek
    MOTION6["2.1a"] = ("ctm_motion_2_1a_look", ["2.1a"])                # after G4: her sideways look on her line
    ctm_lips.OFFS["2.1a"] = os.path.join(OUT, "ctm_motion_2_1a_look_faces.json")
    EDGECOL50["2.3b"] = (470, 539, 490, 600)                             # the sleeve solid to the edge (columns, rows searched)
    EDGE50["2.3c"] = os.path.join(OUT, "ctm_motion_2_3c_act_edge.mp4")
    EDGE50["2.2b"] = os.path.join(OUT, "ctm_motion_2_2b_act_edge.mp4")   # the same smear, 75 px   # the Client's shoulder drawn, not smeared
    ctm_lips.MOUTH30[0] = True                                          # polish 1: spoken parts at 30 a second
    # 3.2b: the guard's rig nod (rig_nod standard, twice) instead of the code bow at the hip (ctm_act50.nod32)
    MOTION6["3.2b"] = ("ctm_motion_3_2b_nod", ["3.2b"])
    SFX18[0] = os.path.join(OUT, "ctm_sound_v50.wav"); OUTNAME[0] = "v50"


def v49_setup():
    """v49 (17 Dec, Tomas: "there is a shot where Dad goes into the lift"): 1.3 (ctm_motion_1_3_enter_v2, his five
    Gemini paints, 1.2 s) back after 1.2n, in place of the 0.5 s still 1.4a (1.3 ends on 1.4a's picture). v42 had cut
    it on a wrong reason. Picture changes: render from 1.2n on (CTM_UPTO for a preview)."""
    v48_setup()
    DROP26.remove("1.3"); ORDER23.insert(ORDER23.index("1.4a"), "1.3")
    DROP26.append("1.4a"); ORDER23.remove("1.4a")
    MOTION6["1.3"] = ("ctm_motion_1_3_enter_v2", ["1.3"]); LEN6["1.3"] = 1.2
    LINES6["1.3"] = []
    SOUND49[0] = True
    SFX18[0] = os.path.join(OUT, "ctm_sound_v49.wav"); OUTNAME[0] = "v49"


def v48_setup():
    """v48 (17 Dec, Tomas names the takes): the door's hit = rec97's slam, then rec96 (her press on the glass) in 1.1
    (ctm_sound.EVENTS48). Sound only: run with CTM_REMUX=<v44 mp4>."""
    v47_setup()
    SOUND48[0] = True
    SFX18[0] = os.path.join(OUT, "ctm_sound_v48.wav"); OUTNAME[0] = "v48"


def v47_setup():
    """v47 (17 Dec, Tomas option A + rec94-97): the door's handle, swing and hit from his recordings, no synth squeaks
    (ctm_sound.EVENTS47); the music ducked as v46. Sound only: run with CTM_REMUX=<v44 mp4>."""
    v46_setup()
    SOUND47[0] = True
    SFX18[0] = os.path.join(OUT, "ctm_sound_v47.wav"); OUTNAME[0] = "v47"


def v46_setup():
    """v46 (17 Dec, Tomas: the v45 effects can't be heard): the same effects louder, a bright knock on the door's hit,
    the music ducked under each (ctm_sound.EVENTS46, DUCK46). Sound only: run with CTM_REMUX=<v44 mp4>."""
    v45_setup()
    SOUND46[0] = True
    SFX18[0] = os.path.join(OUT, "ctm_sound_v46.wav"); OUTNAME[0] = "v46"


def v45_setup():
    """v45 (17 Dec, Tomas "daryk viska"): sound only. The effects lost when shots were renamed (1.2->1.2n, 2.1->2.1a,
    2.2->2.2b, 1.1c out) or re-timed (1.1pre's hold) back on today's shots, and the door that presses Sofia heard
    (ctm_sound.EVENTS45, DROP45). Run with CTM_REMUX=<v44 mp4> to keep v44's picture."""
    v44_setup()
    SOUND45[0] = True
    SFX18[0] = os.path.join(OUT, "ctm_sound_v45.wav"); OUTNAME[0] = "v45"


def v44_setup():
    """v44 (17 Dec, ledger 228, the grill + the dead zones): Pam's lanyard out (3.3b); 2.5 her palm comes up at 0.5 s
    with "He's expecting you."; 2.3c a light band slides down the lift's walls (it climbs); one music and a room tone
    (ctm_sound.build one=True); the button rail: 2.2b, 2.3b moved 75 px left, 1.4b 55, 2.3c 30 (the right edge's
    columns continued); 3.6c reframed (845, 300, 3.2) so the DON · CEO plate is whole"""
    v43_setup()
    NOLANY44["3.3b"] = (40, 380, 260, 560)
    MOTION6["2.5"] = ("ctm_motion_2_5_palmup", ["2.5"])
    LIGHT44["2.3c"] = (0.3, 2.3)
    SHIFT44.update({"2.2b": 75, "2.3b": 75, "1.4b": 55, "2.3c": 30})
    STILLS6["3.6c"] = (os.path.join(STL, "ctm_3.6cm2_plain.png"), os.path.join(STL, "ctm_3.6cm2_plain.png"))
    SMOKE22.update({"light": (50, 368), "top": (119, 296)})
    ONE44[0] = True
    PUNCH["1.1pre"] = (0.0, 1.08, (215, 560))          # Tomas "A": the UPTIMEZ plate whole (was 1.3, cut)
    PUNCH["1.1"] = (0.0, 1.08, (220, 600))
    SFX18[0] = os.path.join(OUT, "ctm_sound_v44.wav")
    OUTNAME[0] = "v44"


def arm27(im, sid, t_in):
    if sid not in ARM27 or t_in < ARM27[sid][2]:
        return im
    if sid not in _ARM27:
        import cv2
        a = np.asarray(Image.open(ARM27[sid][0]).convert("RGB").resize((W, H), Image.LANCZOS)).astype(np.float32)
        m = cv2.resize(cv2.imread(ARM27[sid][1], 0), (W, H), interpolation=cv2.INTER_AREA)
        m = cv2.GaussianBlur(m, (0, 0), 0.8).astype(np.float32)[..., None] / 255
        _ARM27[sid] = (a, m)
    a, m = _ARM27[sid]
    return (a * m + im.astype(np.float32) * (1 - m)).astype(im.dtype)


def push20(sid, t_in, lines, plain):
    """the frame for a shot in PUSH20 from its push on (None before it)"""
    import ctm_lips, cv2
    a, b, (x0, y0, x1, y1), pp, pt = PUSH20[sid]
    if t_in < a:
        return None
    if t_in >= b:
        src = pt if any(t_in >= l["at"] and l["at"] >= b for l in lines) else pp
        arr = np.asarray(Image.open(src).convert("RGB").resize((W, H), Image.LANCZOS))
        return ctm_lips.apply(arr, sid + "p", t_in, lines)
    arr = np.asarray(Image.open(plain).convert("RGB").resize((W, H), Image.LANCZOS))
    arr = ctm_lips.apply(arr, sid, t_in, lines)
    u = (t_in - a) / (b - a); u = u * u * (3 - 2 * u)
    wx0, wy0 = x0 * u, y0 * u
    ww = W + ((x1 - x0) - W) * u
    z = W / ww
    M = np.float32([[z, 0, -wx0 * z], [0, z, -wy0 * z]])
    return cv2.warpAffine(arr, M, (W, H), flags=cv2.INTER_CUBIC)


def v6_timeline(tm):
    import wave
    t2 = json.load(open(os.path.join(VOX, "takes2.json")))
    if os.path.exists(os.path.join(VOX, "takes3.json")):                 # lines v6 (only v10's LINES6 names them)
        t2.update(json.load(open(os.path.join(VOX, "takes3.json"))))
    if os.path.exists(os.path.join(VOX, "takes4.json")):                 # lines v7 (only v18's LINES6 names them)
        t2.update(json.load(open(os.path.join(VOX, "takes4.json"))))
    if os.path.exists(os.path.join(VOX, "takes5.json")):                 # lines v8 (only v22's LINES6 names them)
        t2.update(json.load(open(os.path.join(VOX, "takes5.json"))))
    for k, v in json.load(open(os.path.join(VOX, "takes.json"))).items():    # v12: 2.3c's v1 takes by name
        t2.setdefault(k, v)
    tm = v5_timeline(tm)
    rows = []
    for s in tm["shots"]:
        rows.append(dict(s))
        for after, new, ln in INS6:
            if s["shot"] == after:
                rows.append({"shot": new, "len": ln, "lines": []})
    if ORDER23:                                                       # v23: the intercut order
        by_ = {r["shot"]: r for r in rows}
        missing = [r["shot"] for r in rows if r["shot"] not in ORDER23 and r["shot"] not in DROP26]
        assert not missing and all(k in by_ for k in ORDER23), (missing, [k for k in ORDER23 if k not in by_])
        rows = [by_[k] for k in ORDER23]
    shots, t = [], 0.0
    for s in rows:
        sid = s["shot"]; ln = LEN6.get(sid, s["len"])
        ls = []
        for l in ([] if sid in DROP12 else s["lines"]):
            at = LINE_AT6.get(l["key"], l["at"])
            if l["key"] in TAKE11:                                      # v12: a remade take of a v1 line
                w = wave.open(os.path.join(VOX, "%s_%s.wav" % (l["key"], TAKE11[l["key"]])))
                l = dict(l, take=TAKE11[l["key"]], len=round(w.getnframes() / float(w.getframerate()), 3))
            ls.append(dict(l, at=at, start=round(t + at, 4)))
        for key, at in LINES6.get(sid, []):
            pick = TAKE11.get(key, t2[key]["pick"])
            w = wave.open(os.path.join(VOX, "%s_%s.wav" % (key, pick)))
            ls.append(dict(key=key, who=t2[key]["who"].lower(), take=pick, text=t2[key]["text"], at=at,
                           len=round(w.getnframes() / float(w.getframerate()), 3), start=round(t + at, 4)))
        shots.append(dict(s, start=round(t, 4), len=ln, lines=ls)); t += ln
    return dict(tm, shots=shots, total=round(t, 4))


def camera(im, sid, t_in):
    """1.4b's Dutch angle, 2.5's push (numpy in, numpy out)"""
    import cv2, math
    if sid in DUTCH:
        deg, piv = DUTCH[sid]
        th = math.radians(deg); s = math.cos(th) + (H / W) * math.sin(th)
        M = cv2.getRotationMatrix2D(piv, deg, s)
        im = cv2.warpAffine(im.astype(np.float32), M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    push = PUSH6 if VER[0] == "v6" else PUSH
    if sid in push:
        a, b, z1, (hx, hy), oy = push[sid]
        u = min(1.0, max(0.0, (t_in - a) / (b - a))); u = u * u * (3 - 2 * u)
        z = 1.0 + (z1 - 1.0) * u
        if z > 1.0001:
            cw, ch = W / z, H / z
            x0 = min(max(hx - cw / 2, 0), W - cw)
            y0 = min(max(hy - (hy * (1 - u) + oy * u) / z, 0), H - ch)
            M = np.float32([[z, 0, -x0 * z], [0, z, -y0 * z]])
            im = cv2.warpAffine(im.astype(np.float32), M, (W, H), flags=cv2.INTER_CUBIC)
    if VER[0] == "v5" and sid in LOGO5:
        dy, y1, fn = LOGO5[sid]
        if sid not in _TOP:
            top = np.asarray(Image.open(os.path.join(OUT, fn)).convert("RGB").resize((W, H), Image.LANCZOS)).astype(np.float32)
            w = np.clip((np.arange(H, dtype=np.float32) - dy) / (y1 - dy), 0, 1)[:, None, None]
            _TOP[sid] = (top, w * w * (3 - 2 * w))
        top, w = _TOP[sid]
        sh = cv2.warpAffine(im.astype(np.float32), np.float32([[1, 0, 0], [0, 1, dy]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
        im = top * (1 - w) + sh * w
    zoom = ZOOM6 if VER[0] == "v6" else ZOOM5
    if VER[0] in ("v5", "v6") and sid in zoom:
        z0, (zx, zy), ta, tb = zoom[sid]
        u = min(1.0, max(0.0, (t_in - ta) / (tb - ta))); u = u * u * (3 - 2 * u)
        z = z0 + (1.0 - z0) * u
        if z > 1.0001:
            cw, ch = W / z, H / z
            x0 = min(max(zx - cw / 2, 0), W - cw); y0 = min(max(zy - ch / 2, 0), H - ch)
            im = cv2.warpAffine(im.astype(np.float32), np.float32([[z, 0, -x0 * z], [0, z, -y0 * z]]), (W, H), flags=cv2.INTER_CUBIC)
    if VER[0] in ("v5", "v6") and sid in JOLT5:
        t0, offs = JOLT5[sid]
        i = int(round((t_in - t0) * FPS))
        if 0 <= i < len(offs):
            M = np.float32([[1, 0, offs[i][0]], [0, 1, offs[i][1]]])
            im = cv2.warpAffine(im.astype(np.float32), M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return np.clip(im, 0, 255).astype(np.int16)


def motion_frames(tm):
    """film frame -> (png of the test's frame, shot id) for every frame a test covers"""
    by = {(s.get("id") or s["shot"]): s for s in tm["shots"]}
    out = {}
    table = dict(MOTION)
    if VER[0] in ("v5", "v6"):
        table.update(MOTION5)
    if VER[0] == "v6":
        table.update(MOTION6)
    for k in NOMO28:                                                 # v28: shots now built from a new still
        table.pop(k, None)
    for first, (name, sids) in table.items():
        if any(x not in by for x in sids):                           # v26: a test whose shot was cut
            continue
        d = "/tmp/ctm_anim_v3_" + name
        os.makedirs(d, exist_ok=True)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(OUT, name + ".mp4"),
                        os.path.join(d, "m%04d.png")], check=True)
        got = len([f for f in os.listdir(d) if f.startswith("m")])
        f0 = round(by[sids[0]]["start"] * FPS)
        want = sum(round(by[s]["len"] * FPS) for s in sids)
        pad = PAD6.get(sids[0], 0) if VER[0] == "v6" else 0
        if VER[0] != "v6":
            assert got >= want, (name, got, want)
        for i in range(want):
            f = f0 + i
            sid = [s for s in sids if round(by[s]["start"] * FPS) <= f][-1]
            j = min(got, max(1, i + 1 - pad))                 # v6: the first frame held `pad` frames, the last held to the end
            out[f] = (os.path.join(d, "m%04d.png" % j), sid)
        if VER[0] in ("v5", "v6") and sids[0] in SPLIT5 and SPLIT5[sids[0]][4] in by:   # the rest of the split shot
            rid = SPLIT5[sids[0]][4]
            r0 = round(by[rid]["start"] * FPS)
            for j in range(round(by[rid]["len"] * FPS)):
                out[r0 + j] = (os.path.join(d, "m%04d.png" % (want + j + 1)), rid)
    return out


def bubble(sid, first=False):
    talk = os.path.join(ST, sid + ".png")
    plain = os.path.join(ST, sid + "_plain.png")
    if VER[0] == "v6" and sid in STILLS6:
        plain, talk = STILLS6[sid]
    if first:
        talk = TALK7[sid]
    if not os.path.exists(talk):
        return None
    a = np.asarray(Image.open(talk).convert("RGB").resize((W, H), Image.LANCZOS)).astype(np.int16)
    b = np.asarray(Image.open(plain).convert("RGB").resize((W, H), Image.LANCZOS)).astype(np.int16)
    m = np.abs(a - b).max(2) > 12
    return (a, m) if m.sum() > 200 else None


def main():
    tm = json.load(open(os.path.join(HERE, "ctm_timing.json")))
    if VER[0] == "v4":
        tm = v4_timeline(tm)
    os.makedirs(OUT, exist_ok=True)
    fdir = "/tmp/ctm_animatic_frames_" + (OUTNAME[0] or VER[0])   # PNGs: kept out of the repo
    import shutil; shutil.rmtree(fdir, ignore_errors=True)
    if VER[0] == "v5":
        tm = v5_timeline(tm)
    if VER[0] == "v6":
        tm = v6_timeline(tm)
    mov = motion_frames(tm) if VER[0] in ("v3", "v4", "v5", "v6") else {}
    if VER[0] in ("v5", "v6"):
        import ctm_motion
        by = {s["shot"]: s for s in tm["shots"]}
        for sid, (n0, iid, iln, nk1, rid) in SPLIT5.items():
            if iid not in by:                                          # v26: the insert was cut
                continue
            f0 = round(by[iid]["start"] * FPS)
            for j in range(round(iln * FPS)):
                k = "k1" if j < nk1 else "k2"
                pth = "/tmp/ctm_anim_v5_%s_%s.png" % (iid, k)
                if not os.path.exists(pth) or j in (0, nk1):
                    ctm_motion.elbow_insert(k).save(pth)
                mov[f0 + j] = (pth, iid)
    if VER[0] == "v4":
        import ctm_motion
        ins = "/tmp/ctm_anim_v4_2.4c.png"
        ctm_motion.elbow_insert().save(ins)
        by = {(s.get("id") or s["shot"]): s for s in tm["shots"]}
        for f in range(round(by["2.4c"]["start"] * FPS), round((by["2.4c"]["start"] + by["2.4c"]["len"]) * FPS)):
            mov[f] = (ins, "2.4c")
    bub = {}
    os.makedirs(fdir, exist_ok=True)
    n = 0
    total = round(tm["total"] * FPS)
    for sh in ([] if REMUX45 else tm["shots"]):
        sid = sh["id"] if "id" in sh else sh["shot"]
        SHOT_T0[sid] = sh["start"]
        SHOT_LINES[sid] = sh["lines"]
        if UPTO[0] and sh["start"] >= UPTO[0]:                        # CTM_UPTO: only the head of the film (a preview)
            continue
        plain = os.path.join(ST, sid + "_plain.png")
        if VER[0] == "v5" and sid in STILL5:
            plain = os.path.join(OUT, STILL5[sid])
        talk = os.path.join(ST, sid + ".png")
        if VER[0] == "v6" and sid in STILLS6:
            plain, talk = STILLS6[sid]
        t_on = sh["start"] + min(l["at"] for l in sh["lines"]) if sh["lines"] and os.path.exists(talk) else None
        cache = {}
        f0, f1 = round(sh["start"] * FPS), round((sh["start"] + sh["len"]) * FPS)
        for f in range(f0, f1):
            t = f / FPS
            pushed = push20(sid, t - sh["start"], sh["lines"], plain) if sid in PUSH20 else None
            if f in mov and pushed is not None:                    # v20: from the push on, the stills
                tmp = "/tmp/_anim_f.png"
                Image.fromarray(pushed).save(tmp)
                frame(tmp, sid, t).save(os.path.join(fdir, "f%05d.png" % f))
            elif f in mov:
                im = np.asarray(Image.open(mov[f][0]).convert("RGB").resize((W, H), Image.LANCZOS)).astype(np.int16)
                if sid in OVER20:
                    if sid not in _OVER:
                        import cv2
                        a_ = np.asarray(Image.open(OVER20[sid][0]).convert("RGB").resize((W, H), Image.LANCZOS)).astype(np.int16)
                        b_ = np.asarray(Image.open(OVER20[sid][1]).convert("RGB").resize((W, H), Image.LANCZOS)).astype(np.int16)
                        m_ = cv2.dilate((np.abs(a_ - b_).max(2) > 10).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
                        _OVER[sid] = (a_, m_)
                    a_, m_ = _OVER[sid]
                    im[m_] = a_[m_]
                if sid in UNBUB14 and (t_on is None or sid in UNBUB32):   # v14: the test carries a bubble whose line moved
                    uk = "un:" + sid if sid in UNBUB32 else sid    # v32: its own key (the shot's new bubble has sid)
                    if uk not in bub:
                        if sid in UNBUB32:
                            vv = VER[0]; VER[0] = "v5"
                            try:
                                bub[uk] = bubble(sid)                  # the test's old bubble, from the v5 stills
                            finally:
                                VER[0] = vv
                        else:
                            bub[uk] = bubble(sid)
                        if bub[uk] is not None:
                            bub[uk] = bub[uk] + (np.asarray(Image.open(os.path.join(ST, sid + "_plain.png")).convert(
                                "RGB").resize((W, H), Image.LANCZOS)).astype(np.int16),)
                    if bub[uk] is not None:
                        a, m, pl = bub[uk]
                        if np.abs(im[m] - a[m]).mean() < 25:       # the bubble is there: the plain still under it
                            im[m] = pl[m]
                off = VER[0] == "v6" and sid in BUBOFF6 and t - sh["start"] >= BUBOFF6[sid]
                if t_on is not None and t >= t_on and not off:
                    bk = sid
                    if OUTNAME[0] in ("v7", "v8", "v9", "v10", "v11", "v12", "v13", "v14", "v15", "v16", "v17", "v18", "v19", "v20", "v21", "v22", "v23", "v24", "v25", "v26", "v27", "v28", "v29", "v30", "v31", "v32", "v33", "v34", "v35", "v36", "v37", "v38", "v39", "v40", "v41", "v42", "v43", "v44", "v45", "v46", "v47", "v48", "v49", "v50") and sid in TALK7 and len(sh["lines"]) > 1 and t < sh["lines"][1]["start"]:
                        bk = sid + "#1"
                    if bk not in bub:
                        bub[bk] = bubble(sid, first=(bk != sid))
                    if bub[bk] is not None:
                        a, m = bub[bk]
                        if np.abs(im[m] - a[m]).mean() > 20:          # the test does not carry the bubble: lay it on
                            im[m] = a[m]
                if sid in PRINT22:
                    im = print22(np.clip(im, 0, 255).astype(np.uint8), PRINT22[sid]).astype(np.int16)
                if sid in ARM27:
                    im = arm27(im, sid, t - sh["start"])
                if LIPS19[0]:                                       # v19: mouths on a test whose face holds still
                    import ctm_lips
                    if sid in ctm_lips.FACES:
                        im = ctm_lips.apply(np.clip(im, 0, 255).astype(np.uint8), sid, t - sh["start"], sh["lines"]).astype(np.int16)
                if VER[0] in ("v4", "v5", "v6") and not (sid in PUSH20):
                    im = camera(im, sid, t - sh["start"])
                if sid in CARD22 and CARD22[sid][0] <= t - sh["start"] < CARD22[sid][1]:
                    im = card22(np.clip(im, 0, 255).astype(np.uint8), CARD22[sid][2]).astype(np.int16)
                tmp = "/tmp/_anim_f.png"
                Image.fromarray(im.astype(np.uint8)).save(tmp)
                frame(tmp, sid, t).save(os.path.join(fdir, "f%05d.png" % f))
            else:
                src = talk if (t_on is not None and t >= t_on) else plain
                if OUTNAME[0] in ("v7", "v8", "v9", "v10", "v11", "v12", "v13", "v14", "v15", "v16", "v17", "v18", "v19", "v20", "v21", "v22", "v23", "v24", "v25", "v26", "v27", "v28", "v29", "v30", "v31", "v32", "v33", "v34", "v35", "v36", "v37", "v38", "v39", "v40", "v41", "v42", "v43", "v44", "v45", "v46", "v47", "v48", "v49", "v50") and sid in TALK7 and len(sh["lines"]) > 1 and t < sh["lines"][1]["start"]:
                    src = TALK7[sid] if src == talk else src
                pushed = push20(sid, t - sh["start"], sh["lines"], plain) if sid in PUSH20 else None
                if sid in GEN22:
                    pushed = GEN22[sid](t - sh["start"])
                if pushed is not None:
                    src = "/tmp/_anim_lips.png"
                    Image.fromarray(pushed).save(src)
                elif LIPS19[0]:
                    import ctm_lips
                    if sid in ctm_lips.FACES:
                        arr = np.asarray(Image.open(src).convert("RGB").resize((W, H), Image.LANCZOS))
                        arr = ctm_lips.apply(arr, sid, t - sh["start"], sh["lines"])
                        src = "/tmp/_anim_lips.png"
                        Image.fromarray(arr).save(src)
                frame(src, sid, t).save(os.path.join(fdir, "f%05d.png" % f))
            n += 1
    if VER[0] == "v6" and abs(n - total) <= 1:          # shot ends rounded to frames one by one: one frame either way
        total = n
    if REMUX45:
        n = total
    assert n == total or UPTO[0], (n, total)
    # the voices: one track, each take delayed to its start
    ins, flt = [], []
    lines = [l for sh in tm["shots"] for l in sh["lines"]]
    for i, l in enumerate(lines):
        ins += ["-i", os.path.join(VOX, "%s_%s.wav" % (l["key"], l["take"]))]
        ms = int(round(l["start"] * 1000))
        cut = ",atrim=0:%.3f,afade=t=out:st=%.3f:d=0.012" % (CUT7[l["key"]], CUT7[l["key"]] - 0.012) \
            if OUTNAME[0] in ("v7", "v8", "v9", "v10", "v11") and l["key"] in CUT7 else ""
        flt.append("[%d:a]aresample=48000%s,adelay=%d|%d[a%d]" % (i + 1, cut, ms, ms, i))
    nin = len(lines)
    if OUTNAME[0] in ("v18", "v19", "v20", "v21", "v22", "v23", "v24", "v25", "v26", "v27", "v28", "v29", "v30", "v31", "v32", "v33", "v34", "v35", "v36", "v37", "v38", "v39", "v40", "v41", "v42", "v43", "v44", "v45", "v46", "v47", "v48", "v49", "v50") and SFX18[0]:
        import ctm_sound
        ctm_sound.build(tm, SFX18[0], SPANS23 or None, (list(ctm_sound.EVENTS25) + (ctm_sound.EVENTS49 if SOUND49[0] else ctm_sound.EVENTS48 if SOUND48[0] else ctm_sound.EVENTS47 if SOUND47[0] else ctm_sound.EVENTS46 if SOUND46[0] else ctm_sound.EVENTS45 if SOUND45[0] else [])) if OUTNAME[0] in ("v25", "v26", "v27", "v28", "v29", "v30", "v31", "v32", "v33", "v34", "v35", "v36", "v37", "v38", "v39", "v40", "v41", "v42", "v43", "v44", "v45", "v46", "v47", "v48", "v49", "v50") else (), one=ONE44[0],
                         drop=ctm_sound.DROP49 if SOUND49[0] else ctm_sound.DROP45 if SOUND45[0] else (),
                         fxduck=ctm_sound.DUCK49 if SOUND49[0] else ctm_sound.DUCK46 if SOUND46[0] else ())
        ins += ["-i", SFX18[0]]
        flt.append("[%d:a]aresample=48000[a%d]" % (nin + 1, nin)); nin += 1
    mix = "".join("[a%d]" % i for i in range(nin)) + "amix=inputs=%d:normalize=0,apad,atrim=0:%.3f[aout]" % (
        nin, tm["total"])
    mp4 = os.path.join(OUT, "ctm_animatic_%s%s.mp4" % (OUTNAME[0] or VER[0], "_head" if UPTO[0] else ""))
    vin = ["-i", REMUX45] if REMUX45 else ["-framerate", str(FPS), "-i", os.path.join(fdir, "f%05d.png")]
    cmd = ["ffmpeg", "-y", "-loglevel", "error"] + vin + ins + [
        "-filter_complex", ";".join(flt) + ";" + mix, "-map", "0:v", "-map", "[aout]",
        *(["-c:v", "copy"] if REMUX45 else ["-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p"]),
        "-c:a", "aac", "-b:a", "160k",
        "-shortest", mp4]
    subprocess.run(cmd, check=True)
    if UPTO[0]:
        print("wrote", mp4, "(head only)"); return
    if REMUX45:
        print("wrote", mp4, "(picture from", REMUX45 + ")"); return
    # a strip: one frame a second, at 135 px
    secs = int(tm["total"])
    cols = 11
    rows = (secs + cols) // cols
    strip = Image.new("RGB", (cols * 137, rows * 242), "white")
    for s in range(secs + 1):
        f = min(round(s * FPS), total - 1)
        im = Image.open(os.path.join(fdir, "f%05d.png" % f)).resize((135, 240))
        strip.paste(im, ((s % cols) * 137, (s // cols) * 242))
    strip.save(os.path.join(HERE, "..", "series", "ctm_animatic_%s_strip.png" % (OUTNAME[0] or VER[0])))
    print("wrote", mp4, n, "frames")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] in ("v3", "v4", "v5", "v6"):
        VER[0] = sys.argv[1]
    if len(sys.argv) > 1 and sys.argv[1] == "v7":
        VER[0] = "v6"; v7_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v50":
        VER[0] = "v6"; v50_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v49":
        VER[0] = "v6"; v49_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v48":
        VER[0] = "v6"; v48_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v47":
        VER[0] = "v6"; v47_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v46":
        VER[0] = "v6"; v46_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v45":
        VER[0] = "v6"; v45_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v44":
        VER[0] = "v6"; v44_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v43":
        VER[0] = "v6"; v43_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v42":
        VER[0] = "v6"; v42_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v41":
        VER[0] = "v6"; v41_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v40":
        VER[0] = "v6"; v40_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v39":
        VER[0] = "v6"; v39_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v38":
        VER[0] = "v6"; v38_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v37":
        VER[0] = "v6"; v37_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v36":
        VER[0] = "v6"; v36_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v35":
        VER[0] = "v6"; v35_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v34":
        VER[0] = "v6"; v34_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v33":
        VER[0] = "v6"; v33_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v32":
        VER[0] = "v6"; v32_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v31":
        VER[0] = "v6"; v31_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v30":
        VER[0] = "v6"; v30_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v29":
        VER[0] = "v6"; v29_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v28":
        VER[0] = "v6"; v28_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v27":
        VER[0] = "v6"; v27_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v26":
        VER[0] = "v6"; v26_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v25":
        VER[0] = "v6"; v25_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v24":
        VER[0] = "v6"; v24_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v23":
        VER[0] = "v6"; v23_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v22":
        VER[0] = "v6"; v22_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v21":
        VER[0] = "v6"; v21_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v20":
        VER[0] = "v6"; v20_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v19":
        VER[0] = "v6"; v19_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v18":
        VER[0] = "v6"; v18_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v17":
        VER[0] = "v6"; v17_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v16":
        VER[0] = "v6"; v16_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v15":
        VER[0] = "v6"; v15_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v14":
        VER[0] = "v6"; v14_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v13":
        VER[0] = "v6"; v13_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v12":
        VER[0] = "v6"; v12_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v11":
        VER[0] = "v6"; v11_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v10":
        VER[0] = "v6"; v10_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v9":
        VER[0] = "v6"; v9_setup()
    if len(sys.argv) > 1 and sys.argv[1] == "v8":
        VER[0] = "v6"; v8_setup()
    sys.exit(main())
