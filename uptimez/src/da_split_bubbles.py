"""The Double Agent split, bubbles (Tomas 8 Dec, "bubles pagal canon"): the place table and its stills.
Canon: DITreneris/uptimez docs/rules-bubbles.md (speech.draw, Lilita 26, MAX_W 220, tail 10-20 on the cheek; no wall ->
reframe, never a smaller size; off-frame -> a named card; Don's bare scalp and the robot's antenna may take `overhead`).

Per line: the frame at its middle, the speaker's head (x, y, r) and mouth as drawn there (measured on the grid stills),
the other faces, the scalp / antenna point for `overhead`. speech.draw picks the wall; a painted size under 26 or more
than three rows is the squeeze the canon forbids, and is reported as `reframe`.
  python3 da_split_bubbles.py -> ../the-double-agent/da_split_bubbles_v1_{1..5}.png and the table on stdout
"""
import os
import sys

import cairo
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import kit  # noqa: E402
import speech  # noqa: E402
import speech_gate  # noqa: E402

EP = os.path.join(HERE, "..", "the-double-agent")
# id, ep, t (s), shot, who, line, head (x, y, r) or None (off the frame: card), mouth, above (scalp/antenna) or None, others, mono
LINES = [
    ("L1", "15a", 3.03, "1.3", "DON", "I pay you!", (155, 390, 32), (158, 412), (155, 356), [(355, 440, 26)], False),
    ("L2", "15a", 3.93, "1.3", "ROBOT", "He pays you.", None, None, None, [(155, 390, 32)], False),   # (12 Dec cold test, 2/2
    # unsure who speaks: the robot is behind Father's leg, the box lay on Don) a named card, held 1.2 s
    ("L3", "15a", 7.05, "1.4", "DON", "Forget them.", (78, 300, 46), (85, 332), (75, 252), [], False),
    ("L4", "15a", 7.95, "1.4", "ROBOT", "Four cents each.", (512, 505, 30), None, (505, 470), [(78, 300, 46)], True),
    ("L5", "15a", 12.36, "2.2", "SOFIA", "Who's this?", None, None, None, [(255, 355, 55), (430, 505, 38)], False),   # (12 Dec
    # audit: her head was typed 15 px low and the tip landed on her shoulder: re-measured on the frame)
    ("L6", "15a", 13.70, "2.2", "FATHER", "An expense.", (255, 355, 55), (255, 380), None, [(430, 520, 40)], False),
    ("L7", "15a", 16.30, "2.4", "DON", "I want you to spy on me.", (157, 405, 60), (164, 440), (152, 345), [(355, 385, 52)], False),
    ("L8", "15a", 18.07, "2.4", "PAM", "...For you?", (355, 385, 52), (355, 425), None, [(157, 405, 60)], False),
    ("L9", "15a", 19.27, "2.4", "DON", "That's what I said.", (157, 405, 60), (147, 445), (152, 345), [(355, 385, 52)], False),
    ("L10", "15a", 21.07, "3.1", "DON", "Pam! Coffee.", (355, 455, 58), (360, 508), (345, 398), [], False),
    ("L11", "15a", 25.07, "3.3", "CLIENT", "Pam. We need you.", None, None, None, [(95, 385, 50)], False),
    ("L12", "15a", 29.94, "3.4", "DON", "Mom! That's for THEM!", (127, 250, 56), (127, 282), (122, 195), [(451, 365, 55)], False),
    ("L13", "15a", 31.62, "3.4", "MOM", "Your rule, sweetheart.", (451, 365, 55), (451, 392), None, [(127, 250, 56)], False),
    # (12 Dec, MUST 1: 3.4 restaged: in the old camera's frame Don 37 left, Mom 96 right; da_split.REFRAME moves them on)
    ("L14", "15a", 42.78, "5.2", "DON", "I'm fine.", (300, 330, 62), (300, 372), (300, 268), [], False),
    ("L15", "15b", 2.97, "0.1", "DON", "I'm not fine.", (398, 355, 50), (402, 392), (395, 305), [(35, 460, 38)], False),
    ("L16", "15b", 4.15, "0.1", "ROBOT", "File a complaint.", (35, 460, 38), None, (35, 420), [(398, 355, 50)], True),
    ("L17", "15b", 5.12, "0.1", "DON", "With who?", (398, 355, 50), (402, 392), (395, 305), [(35, 460, 38)], False),
    # 5.4 (13 Dec, Tomas /grill-me): the exchange; heads measured on the redrawn shot's stills (1.3 s and 3.2 s)
    ("L29", "15b", 7.40, "5.4", "DON", "Pam is my double agent.", (232, 398, 52), (238, 428), (232, 336), [(405, 358, 50), (322, 392, 30)], False),
    ("L30", "15b", 9.37, "5.4", "MOM", "Double means two, sweetheart.", (405, 358, 50), (405, 388), (405, 298), [(232, 398, 52), (322, 392, 30)], False),
    ("L18", "15b", 11.07, "6.2", "PAM", "I took notes.", None, None, None, [], False),
    ("L19", "15b", 13.47, "6.4", "DON", "Good. Keep spying on me.", (245, 440, 66), (240, 482), (245, 374), [(425, 440, 50)], False),
    ("L20", "15b", 22.70, "7.2", "DON", "Approved.", (315, 520, 58), (300, 548), (315, 452), [(280, 640, 40)], False),
    ("L21", "15b", 25.38, "7.3", "CLIENT", "Don't lose it.", (38, 495, 45), (45, 525), (38, 448), [(195, 510, 35), (320, 395, 40), (450, 490, 38)], False),
    ("L22", "15b", 26.55, "7.3", "FATHER", "Let him play.", None, None, None, [], False),   # (8 Dec build: his line runs
    # over the wide, Pam's face and the tug insert; he is in only the first two: a named card, as an off-frame voice)
    # 7.4 redrawn 12 Dec: heads measured on it (the robot at 0.55 s, Don at 1.9 s); MOVE follows the throne's roll
    ("L23", "15b", 28.85, "7.4", "ROBOT", "One clip. Four cents.", (302, 425, 24), None, (290, 396), [(70, 380, 32)], True),
    ("L24", "15b", 30.23, "7.4", "DON", "I will kill you!", (105, 385, 32), (107, 405), (105, 353), [(302, 425, 24)], False),
    ("L28", "15b", 31.34, "7.4", "ROBOT", "Threat logged.", (302, 425, 24), None, (290, 396), [(105, 385, 32)], True),
    # 15a 1.1h (12 Dec): the wide held at the throne
    ("L26", "15a", 1.495, "1.1h", "DON", "Robots are not allowed.", (395, 375, 57), (395, 409), (395, 314), [(55, 495, 47)],
     False),
    ("L27", "15a", 2.895, "1.1h", "ROBOT", "It's racism!", (55, 495, 47), None, (44, 425), [(395, 375, 57)], True),
    ("L25", "15b", 33.90, "8.1", "PAM", "Some take sides. Others take notes.", (211, 578, 36), (211, 604), (211, 536),
     [(55, 575, 48), (330, 468, 40), (447, 568, 36)], False),           # (re-measured on the 2x still, 8 Dec)
]
NAMES = {"SOFIA": "SOFÍA", "CLIENT": "CLIENT", "PAM": "PAM", "FATHER": "FATHER", "ROBOT": "ROBOT"}
HOLD_MIN = {"L2": 1.2, "L3": 1.15, "L5": 1.2, "L14": 1.3, "L17": 1.2, "L20": 1.2, "L28": 1.2}   # (13 Dec: 15b's at 1.0 s)
STEADY = {"L23", "L24", "L28"}                                   # riding lines that may hold the last frame's box
EARLY = {"L21": 0.25}                                             # on before the voice: its end is fixed by the next line (0.87 s on screen)                                  # seconds on screen at least (12 Dec cold test)
# the drawer's first pick put the tip on Don's headset (his right cheek) or the box over the face beside him: overhead
TOP = {"L7", "L3", "L9", "L12", "L23", "L26", "L28",
       "L15", "L17", "L20", "L24", "L25", "L29", "L30", "L21"}   # (13 Dec audit: boxes on Don's headset and eye; Pam's line read as Father's, over his hands)
# the wall on the other side, not the button rail: the tip measured on that cheek (speech.draw's aim)
AIM = {"L6": (210, 380)}


def _tr(p, old, new):
    """a point (or head) measured under camera old = (cx, cy, z) to where camera new puts it (frame centre 270, 480)."""
    if p is None:
        return None
    wx, wy = (p[0] - 270) / old[2] + old[0], (p[1] - 480) / old[2] + old[1]
    q = ((wx - new[0]) * new[2] + 270, (wy - new[1]) * new[2] + 480)
    return q + ((p[2] * new[2] / old[2],) if len(p) > 2 else ())


def _D():
    """da_split as loaded (run as a script it is __main__, whose _setup filled the cameras)."""
    m = sys.modules.get("__main__")
    if getattr(m, "_CAM", None):
        return m
    import da_split
    return da_split


def cams():
    """the reframes (da_split: REFRAME, CROP73, S81_CAM) as (old, new) cameras per shot; 1.4 and 2.4 need _setup's cameras."""
    D = _D()
    import da_anim_s1 as S1
    out = {}
    for sid, (dx, dy, zf) in D.REFRAME.items():
        new = (S1.CAMS if sid == "1.4" else D._CAM)[sid][0]
        out[sid] = ((new[0] - dx, new[1] - dy, new[2] / zf), new)
    out["7.3"] = ((262, 548, 1.12), (262 + D.ZOOM73[0], 548 + D.ZOOM73[1], 1.12 * D.ZOOM73[2]) if D.ZOOM73 else
                  (262 + D.CROP73[0], 548, 1.12))
    out["8.1"] = ((270, 480, 1.0), D.S81_CAM)
    out["7.4"] = ((270, 480, 1.0), D.CAM74)                         # (13 Dec: 7.4 closer)
    return out


def moved(row, cam):
    r = list(row)
    old, new = cam
    r[6], r[7], r[8] = _tr(r[6], old, new), _tr(r[7], old, new), _tr(r[8], old, new)
    r[9] = [_tr(o, old, new) for o in r[9]]
    if r[0] in AIM:
        AIM[r[0]] = _tr(AIM[r[0]], old, new)
    return tuple(r)


# the tip on cheek skin in the reframed shots (full-size crops, 8 Dec: the drawer's cheek fell on Pam's hair and earring
# line, on the Client's temple)
AIM_FRAMED = {"L25": (183, 560)}      # (13 Dec: L21 "L21": (243, 524) in the old pan; now over his head in the close frame)
# the tip on cheek skin in a pushed shot: (the point on a built frame, that frame's time in its shot); it rides the push
# (12 Dec audit at full size: L8's tip sat on her hair's edge, L13's on Mom's glasses chain; speech_gate's circle saw neither)
AIM_PUSHED = {"L8": ((400, 366), 2.4), "L13": ((350, 390), 4.73 - 1.74)}   # (the time: seconds into its shot)
LID_CAM = {"L26": lambda: ((270, 480, 1.0), _D().SHOT11H[0][1])}   # 1.1h: Don's line in the close shot
# the reframed lines' stills: (shot-local time, how da_split draws it)
REFRAMED = {"L3": 1.6, "L4": 2.6, "L7": 1.2, "L8": 2.9, "L9": 4.1, "L21": 1.26, "L25": 1.8}
DRAW = {"1.4": "s14_surface", "2.4": "s24_cast", "7.3": "s73_surface", "8.1": "s81_hold"}


def reframed():
    import da_split as D
    import da_hand_gate as g
    D._setup()
    cm = cams()
    rows = {r[0]: r for r in LINES}
    tiles = []
    for lid, t in REFRAMED.items():
        row = moved(rows[lid], cm[rows[lid][3]])
        if lid in AIM_FRAMED:
            AIM[lid] = AIM_FRAMED[lid]
        g.reset()
        with g.paused():
            D._draw_new(DRAW[row[3]], t).write_to_png("/tmp/bub_src.png")
        import shutil; shutil.copy("/tmp/bub_src.png", "/tmp/bubraw_%s.png" % lid)
        im, r = place(row, "/tmp/bub_src.png")
        print("%-4s %-4s %-6s %-36s %-8s size %-3s rows %s  %s %s" % (r["id"], r["sid"], r["who"], r["text"], r["place"],
              r["size"], r["rows"], r["verdict"], "; ".join(r["faults"])), r["box"], r["tip"], [round(v) for v in row[6]])
        im.write_to_png("/tmp/bub_%s.png" % lid)
        tiles.append(Image.open("/tmp/bub_%s.png" % lid).convert("RGB"))
    S = Image.new("RGB", (540 * 4, 960 * 2), "white")
    for j, p in enumerate(tiles):
        S.paste(p, ((j % 4) * 540, (j // 4) * 960))
    S.save(os.path.join(EP, "da_split_bubbles_reframe_v1.png"))


# each line's take (for how long its bubble stays): the picks as played (sp_takes, runner) or v21's take B
TAKE_OF = {"L1": "r1a_DON", "L2": "r1b_ROBOT", "L3": "a1", "L4": "a2", "L5": "a3", "L6": "a4", "L7": "a5", "L8": "a6",
           "L9": "a7", "L10": "3.1_B", "L11": "3.3_B", "L12": "a8", "L13": "3.4_A", "L14": "a9", "L15": "b1", "L16": "b2",
           "L17": "b3", "L18": "6.2_B", "L19": "b4", "L20": "7.2_B", "L21": "7.3a_B", "L22": "7.3b_B", "L23": "r3a_ROBOT",
           "L24": "c3", "L25": "8.1_B", "L26": "c1", "L27": "c2", "L28": "c4",
           "L29": "d1", "L30": "d2"}
# 15a's lines measured before the 1.1 hold went in (12 Dec): after 0.6 s they are LEN11H later
SHIFT_15A = ["L%d" % i for i in range(1, 15)]
# a speaker carried by 7.4's rolling throne: (who rides it, the time its head was measured in 7.4); the box stays where the
# line's first drawing put it, the tail follows (speech.draw pin)
LATER = {"L1": 0.30, "L2": 0.30}                                    # (3/3 fresh viewers: "I pay you!" came up while the legs
# still hid Don: the legs seemed to say it)
LATE14 = ["L%d" % i for i in range(4, 15)]                          # measured before 1.4 grew for "Forget them." (12 Dec)
MOVE = {"L23": 0.55, "L24": 1.9, "L28": 0.55}
LINGER = 0.25                                                       # the bubble stays this long after the voice


def take_len(lid):
    import numpy as np
    import soundfile as sf
    import da_split as D
    k = TAKE_OF[lid]
    p = D.take_path(k) if k[0] in "abcd" and "_" not in k else os.path.join(D.TAKES, k + ".wav")
    a, sr = sf.read(p)
    a = a if a.ndim == 1 else a.mean(1)
    i = np.where(np.abs(a) > 0.03 * np.abs(a).max())[0]
    return (i[-1] - i[0]) / float(sr)


def windows(ep, marks):
    """(row as drawn, first frame, last frame) per line of the episode; rows moved by the reframes; 8.1's line on its
    new clock (marks: the builder's (frame, label) per segment)."""
    P15 = __import__("da_parts15")
    if ep in P15.KEEP:
        return P15.windows(ep, marks)
    D = _D()
    cm = cams()
    rows = [r for r in LINES if r[1] == ep]
    out = []
    for r in rows:
        if r[0] in SHIFT_15A:
            r = r[:2] + (r[2] + D.LEN11H,) + r[3:]
        if r[0] in LATE14:                                          # (L4 is the robot's own line: it moves with its take)
            r = r[:2] + (r[2] + (D.AT14["a2"] - 2.15 if r[0] == "L4" else D.LEN14 - 3.0),) + r[3:]
        if ep == "15a":                                             # (13 Dec) the trims inside shots: what was cut before it
            n_ = int(r[0][1:])
            cut_ = ((D.TRIM21 / 30.0 if 5 <= n_ <= 14 else 0) + (D.TRIM22 if 7 <= n_ <= 14 else 0) +
                    (D.CUT34[1] if 12 <= n_ <= 14 else 0) + ((D.TRIM42 + D.TRIM43) / 30.0 + D.CUT52 if n_ == 14 else 0))
            r = r[:2] + (r[2] - cut_ + LATER.get(r[0], 0),) + r[3:]
        if ep == "15b" and r[0] in ("L20", "L21", "L22", "L23", "L24", "L28"):   # (13 Dec) measured before 6.6b grew
            r = r[:2] + (r[2] + D.LEN66B - 0.6 + D.LEN64M,) + r[3:]              # and before Mom's button after 6.4
        if ep == "15b" and r[0] in ("L18", "L19", "L20", "L21", "L22", "L23", "L24", "L28"):   # and before 5.4 had lines
            r = r[:2] + (r[2] + D.LEN54 - 2.6,) + r[3:]
        d = take_len(r[0])
        a, b = r[2] - d / 2 - 0.03 - EARLY.get(r[0], 0), r[2] + max(d / 2 + LINGER, 1.0 - d / 2)   # (at least 1 s to read)
        b = max(b, a + HOLD_MIN.get(r[0], 0))
        if r[0] == "L14":                                           # off before the whip down to the seam
            f52 = [f for f, lab in marks if lab == "5.2"][0] / 30.0
            b = min(b, f52 + D.DROP52[0] - D.CUT52 - 0.04)          # (13 Dec: and before the camera starts down)
        if r[0] == "L25":
            f81 = [f for f, lab in marks if lab == "8.1h"][0] / 30.0
            a = f81 + D.S81_PUSH[1]
            b = min(f81 + D.S81_LINE + d + LINGER, f81 + D.S81_BACK[0])
        row = moved(r, cm[r[3]]) if r[3] in cm else r
        if r[0] in LID_CAM:                                         # (12 Dec) a line in a shot of its own framing
            row = moved(row, LID_CAM[r[0]]())
        out.append([row, a, b])
    out.sort(key=lambda x: x[1])                                    # (in time order: lines added later sit at the table's end)
    for x, y in zip(out, out[1:]):                                  # (never two bubbles at once)
        x[2] = min(x[2], y[1] - 0.04)
    return [(row, int(round(a * 30)), int(round(b * 30))) for row, a, b in out]


def cuts(ep, n, jump=14.0):
    """the cuts in the built frames: a mean level change over `jump` between two frames (on 135x240 copies)."""
    import numpy as np
    prev, d = None, [0.0]
    for f in range(n):
        a = np.asarray(Image.open("/tmp/da_split_%s/%05d.png" % (ep, f)).convert("L").resize((135, 240)), dtype=np.float32)
        if prev is not None:
            d.append(float(np.abs(a - prev).mean()))
        prev = a
    # a cut is one big change with none near it (a camera move or a fast action changes frame after frame)
    return [f for f in range(1, n) if d[f] > jump and all(d[g] < jump / 2 for g in range(max(1, f - 3), min(n, f + 4)) if g != f)]


def cropped(row, marks, f):
    """(29 Dec) the row where da_frame15's closer framing puts it on frame f; heads left outside the crop drop out."""
    import da_frame15 as FR
    f_, seg = [(g, lab) for g, lab in marks if g <= f][-1]
    cr = FR.crop(seg, f - f_)
    if cr is None or row[0] in __import__("da_parts15").BUBBLES:    # (those are measured on the new frames)
        return row
    r = list(row); lid = r[0]
    r[6], r[7], r[8] = (FR.point(cr, p) for p in r[6:9])
    r[9] = [o for o in (FR.point(cr, p) for p in r[9]) if -o[2] < o[0] < 540 + o[2] and -o[2] < o[1] < 960 + o[2]]
    if lid in AIM:
        AIM[lid] = FR.point(cr, AIM[lid])
    r[6:9] = [FR.MOVED.get((lid, i), v) for i, v in zip((6, 7, 8), r[6:9])]
    if (lid, "aim") in FR.MOVED:
        AIM[lid] = FR.MOVED[(lid, "aim")]
    return tuple(r)


def overlay(ep, marks, n):
    """the bubbles drawn on the built frames (/tmp/da_split_<ep>/%05d.png), each frame checked by speech_gate. A bubble
    stays inside its shot (the cut that holds the line's middle); a named card may run over a cut."""
    faults = []
    cs = cuts(ep, n)
    import da_frame15 as FR
    if FR.ON[0]:                                                    # (30 Dec) the closer framing's own cuts too
        cs = sorted(set(cs) | {g + r[0] for g, lab in marks for r in FR.REF.get(lab, ())[1:]})
    for row, f0, f1 in windows(ep, marks):
        lid = row[0]
        if FR.ON[0] and lid in FR.SPAN:
            seg, a_, b_ = FR.SPAN[lid]; s_ = [g for g, lab in marks if lab == seg][0]; f0, f1 = s_ + a_, s_ + b_
        if row[6] is not None:
            mid = (f0 + f1) // 2 if lid != "L25" else f0 + 10
            f0 = max([f0] + [c for c in cs if c <= mid])
            f1 = min([f1] + [c - 1 for c in cs if c > mid])
        if lid in AIM_FRAMED:
            AIM[lid] = AIM_FRAMED[lid]
        f0, f1 = max(0, f0), min(n - 1, f1)
        D = _D()
        sid = row[3]
        pushed = sid in D.PUSH.values()
        f_sid = [g for g, lab in marks if lab == sid][0] if (pushed or lid in MOVE) else None

        def dx_at(f):
            if lid not in MOVE:
                return 0.0
            t_ = (f - f_sid) / 30.0                                  # (13 Dec) the throne's roll less the frame's own pan
            return ((_dx74(t_) - _dx74(MOVE[lid])) * 1.029 - (D.cam74(t_)[0] - D.CAM74[0])) * D.CAM74[2]

        def row_at(f):
            r_ = list(row)
            if lid in MOVE:                                         # carried by 7.4's rolling throne
                dx = dx_at(f)
                r_[6] = (row[6][0] + dx,) + tuple(row[6][1:])
                r_[7] = row[7] and (row[7][0] + dx, row[7][1])
                r_[8] = row[8] and (row[8][0] + dx, row[8][1])
            if pushed:                                              # (12 Dec) the shot's slow push: the heads where it puts them
                old, new = D.push_cam(sid, (f - f_sid) / 30.0)
                if lid in AIM_PUSHED:
                    pt, tm = AIM_PUSHED[lid]
                    o0, n0 = D.push_cam(sid, tm)
                    AIM[lid] = _tr(_tr(pt, n0, o0), old, new)
                r_[6], r_[7], r_[8] = _tr(r_[6], old, new), _tr(r_[7], old, new), _tr(r_[8], old, new)
                r_[9] = [_tr(o, old, new) for o in r_[9]]
            return tuple(r_)
        _row_at = row_at
        aim0 = AIM.get(lid)

        def row_at(f):
            if aim0 is not None:
                AIM[lid] = aim0
            return cropped(_row_at(f), marks, f)
        if not (pushed or lid in MOVE):
            row = cropped(row, marks, (f0 + f1) // 2)
        riding = pushed or lid in MOVE                              # drawn afresh on the moved head each frame: the box may
        prev = None                                                 # only slide with it (or hold at the safe edge), never hop
        for f in range(f0, f1 + 1):
            p = "/tmp/da_split_%s/%05d.png" % (ep, f)
            if not riding:
                im, r = place(row, p)
            else:
                rf = row_at(f)
                im, r = place(rf, p)
                b_, hx_ = r["box"], rf[6][0]
                hop = prev and (abs(b_[0] - prev[0][0]) > abs(hx_ - prev[1]) + 3 or abs(b_[1] - prev[0][1]) > 3
                                or abs(b_[3] - prev[0][3]) > 3)
                if hop and lid in STEADY:                           # (13 Dec, 7.4 closer: the rocking throne is 1.5x wider
                    im, r = place(prev[2], p)                       # on screen and the drawer picked the other side for one
                    b_, hx_, rf = r["box"], prev[1], prev[2]        # frame) the box as on the frame before, a frame late
                    hop = abs(b_[0] - prev[0][0]) > 3 or abs(b_[1] - prev[0][1]) > 3
                if hop:
                    faults.append("%s frame %d: the riding box jumped %s -> %s" % (lid, f, prev[0], b_))
                prev = (b_, hx_, rf)
            if r["verdict"] != "ok":
                faults.append("%s frame %d: %s %s" % (lid, f, r["verdict"], "; ".join(r["faults"])))
            im.write_to_png(p)
        print("  bubble %-4s %5.2f-%5.2f s  %s" % (lid, f0 / 30.0, f1 / 30.0, row[5]))
    return faults


def _dx74(t):
    import da_anim_s7 as S7
    return S7._dx74(S7.drawn(t))


def place(row, src=None, pin=None):
    lid, ep, t, sid, who, text, head, mouth, above, others, mono = row
    import da_frame15 as FR_
    src = src or "/tmp/da_split_%s/%05d.png" % (ep, int(t * 30))
    if pin is None and FR_.ON[0]:
        pin = FR_.PIN.get(lid) or (__import__("da_parts15").BUBBLES.get(lid) or (None,))[-1]
    im = cairo.ImageSurface.create_from_png(src)
    before = speech_gate.snapshot(im)
    c = cairo.Context(im)
    k = kit.Ctx(c, 0)
    got = {}
    keep = speech._paint

    def paint(k_, box, tip, rows, size, font, mono_=False):
        got.update(rows=len(rows), size=size)
        return keep(k_, box, tip, rows, size, font, mono_)
    speech._paint = paint
    speech.ROBOT[0] = bool(mono)
    speech.TOP_FIRST[0] = lid in TOP
    try:
        box, tip = speech.draw(k, text, head, mouth=mouth, above=above, mono=mono, name=NAMES.get(who),
                               others=others, avoid=[speech_gate.RAIL], aim=AIM.get(lid), pin=pin,
                               **({"safe": FR_.CARDS[lid]} if FR_.ON[0] and lid in FR_.CARDS else {}))
    finally:
        speech._paint = keep
        speech.ROBOT[0] = False
        speech.TOP_FIRST[0] = False
    faces = list(others) + ([head] if head else [])
    faults = speech_gate.check(im, box, tip, faces, above=above, aim=AIM.get(lid), before=before, avoid=[speech_gate.RAIL],
                               fill=speech.TINT if mono else None) if tip is not None else []
    if head is None:
        kind = "card"
    elif above is not None and tip is not None and abs(tip[1] - above[1]) < 6 and abs(tip[0] - above[0]) < 6:
        kind = "overhead"
    else:
        kind = "side"
    squeeze = got.get("size", 26) < (24 if mono else 26) or got.get("rows", 1) > 3
    verdict = "reframe" if squeeze else ("FAIL" if faults else "ok")
    return im, dict(id=lid, ep=ep, sid=sid, who=who, text=text, place=kind, size=got.get("size"), rows=got.get("rows"),
                    box=tuple(round(v) for v in box), tip=tip and tuple(round(v) for v in tip), faults=faults, verdict=verdict)


def main():
    out, tiles = [], []
    for row in LINES:
        im, r = place(row)
        out.append(r)
        im.write_to_png("/tmp/bub.png")
        p = Image.open("/tmp/bub.png").convert("RGB")
        d = ImageDraw.Draw(p)
        d.rectangle([0, 900, 540, 960], fill=(0, 0, 0))
        d.text((6, 906), "%s %s %s %s: %s" % (r["id"], r["ep"], r["sid"], r["who"], r["text"]), fill=(255, 255, 0))
        d.text((6, 926), "%s  size %s rows %s  -> %s %s" % (r["place"], r["size"], r["rows"], r["verdict"],
                                                         "; ".join(r["faults"])[:60]), fill=(255, 255, 255))
        tiles.append(p)
        print("%-4s %-3s %-4s %-6s %-36s %-8s size %-3s rows %s  %s %s" % (r["id"], r["ep"], r["sid"], r["who"], r["text"],
              r["place"], r["size"], r["rows"], r["verdict"], "; ".join(r["faults"])))
    for i in range(0, len(tiles), 5):
        S = Image.new("RGB", (540 * 5, 960), "white")
        for j, p in enumerate(tiles[i:i + 5]):
            S.paste(p, (j * 540, 0))
        S.save(os.path.join(EP, "da_split_bubbles_v1_%d.png" % (i // 5 + 1)))


if __name__ == "__main__":
    reframed() if sys.argv[1:] == ["reframed"] else main()
