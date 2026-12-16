"""Coming to the Meeting: the animatic of the whole film (v2, 15 Dec; Tomas: "pradžioj padarom ir žiūrėsim, kur
daugiausiai pauzių ir neaišku").

Board v6.1's checked stills (ctm_scenes writes them to /tmp/ctm_scenes), cut at ctm_timing.json's times; a shot with
lines shows its plain still until the first line starts, then the still with its bubbles; the picked takes laid at
their times, dry. The shot id small in the top-left corner, so a pause can be named. 540 x 960, 30 fps.

  python3 ctm_scenes.py all      (the stills)
  python3 ctm_animatic.py        -> ../coming-to-the-meeting/animatic/ctm_animatic_v2.mp4 (not committed)
                                    ../series/ctm_animatic_v2_strip.png (one frame a second)
"""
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


def frame(png, sid, t_film):
    im = Image.open(png).convert("RGB").resize((W, H), Image.LANCZOS)
    if sid in PUNCH and sid in SHOT_T0 and t_film - SHOT_T0[sid] >= PUNCH[sid][0] - 1e-6:
        import cv2
        _, z, (ax, ay) = PUNCH[sid]
        M = np.float32([[z, 0, ax - ax * z], [0, z, ay - ay * z]])
        im = Image.fromarray(cv2.warpAffine(np.asarray(im), M, (W, H), flags=cv2.INTER_LINEAR))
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
    for k, v in json.load(open(os.path.join(VOX, "takes.json"))).items():    # v12: 2.3c's v1 takes by name
        t2.setdefault(k, v)
    tm = v5_timeline(tm)
    rows = []
    for s in tm["shots"]:
        rows.append(dict(s))
        for after, new, ln in INS6:
            if s["shot"] == after:
                rows.append({"shot": new, "len": ln, "lines": []})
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
    for first, (name, sids) in table.items():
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
        if VER[0] in ("v5", "v6") and sids[0] in SPLIT5:                   # the rest of the split shot, after its insert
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
    for sh in tm["shots"]:
        sid = sh["id"] if "id" in sh else sh["shot"]
        SHOT_T0[sid] = sh["start"]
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
                if sid in UNBUB14 and t_on is None:                # v14: the test carries a bubble whose line moved
                    if sid not in bub:
                        bub[sid] = bubble(sid)
                        if bub[sid] is not None:
                            bub[sid] = bub[sid] + (np.asarray(Image.open(os.path.join(ST, sid + "_plain.png")).convert(
                                "RGB").resize((W, H), Image.LANCZOS)).astype(np.int16),)
                    if bub[sid] is not None:
                        a, m, pl = bub[sid]
                        if np.abs(im[m] - a[m]).mean() < 25:       # the bubble is there: the plain still under it
                            im[m] = pl[m]
                off = VER[0] == "v6" and sid in BUBOFF6 and t - sh["start"] >= BUBOFF6[sid]
                if t_on is not None and t >= t_on and not off:
                    bk = sid
                    if OUTNAME[0] in ("v7", "v8", "v9", "v10", "v11", "v12", "v13", "v14", "v15", "v16", "v17", "v18", "v19", "v20") and sid in TALK7 and len(sh["lines"]) > 1 and t < sh["lines"][1]["start"]:
                        bk = sid + "#1"
                    if bk not in bub:
                        bub[bk] = bubble(sid, first=(bk != sid))
                    if bub[bk] is not None:
                        a, m = bub[bk]
                        if np.abs(im[m] - a[m]).mean() > 20:          # the test does not carry the bubble: lay it on
                            im[m] = a[m]
                if LIPS19[0]:                                       # v19: mouths on a test whose face holds still
                    import ctm_lips
                    if sid in ctm_lips.FACES:
                        im = ctm_lips.apply(np.clip(im, 0, 255).astype(np.uint8), sid, t - sh["start"], sh["lines"]).astype(np.int16)
                if VER[0] in ("v4", "v5", "v6") and not (sid in PUSH20):
                    im = camera(im, sid, t - sh["start"])
                tmp = "/tmp/_anim_f.png"
                Image.fromarray(im.astype(np.uint8)).save(tmp)
                frame(tmp, sid, t).save(os.path.join(fdir, "f%05d.png" % f))
            else:
                src = talk if (t_on is not None and t >= t_on) else plain
                if OUTNAME[0] in ("v7", "v8", "v9", "v10", "v11", "v12", "v13", "v14", "v15", "v16", "v17", "v18", "v19", "v20") and sid in TALK7 and len(sh["lines"]) > 1 and t < sh["lines"][1]["start"]:
                    src = TALK7[sid] if src == talk else src
                pushed = push20(sid, t - sh["start"], sh["lines"], plain) if sid in PUSH20 else None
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
    assert n == total, (n, total)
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
    if OUTNAME[0] in ("v18", "v19", "v20") and SFX18[0]:
        import ctm_sound
        ctm_sound.build(tm, SFX18[0])
        ins += ["-i", SFX18[0]]
        flt.append("[%d:a]aresample=48000[a%d]" % (nin + 1, nin)); nin += 1
    mix = "".join("[a%d]" % i for i in range(nin)) + "amix=inputs=%d:normalize=0,apad,atrim=0:%.3f[aout]" % (
        nin, tm["total"])
    mp4 = os.path.join(OUT, "ctm_animatic_%s.mp4" % (OUTNAME[0] or VER[0]))
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fdir, "f%05d.png")] + ins + [
        "-filter_complex", ";".join(flt) + ";" + mix, "-map", "0:v", "-map", "[aout]",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
        "-shortest", mp4]
    subprocess.run(cmd, check=True)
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
