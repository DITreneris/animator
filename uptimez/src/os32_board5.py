"""One Star v32, stage 5 (Tomas 22 Dec 07:11 "good"): the board, one frame per shot of the shot list (draft 2), in
its order. v1 is pictures only: the room shots drawn in v32's room by os32_stop3.shot (cameras and marks of os32_set,
the Gemini cut-outs); the inserts not yet rebuilt are v31's own frame at the shot's middle (marked "v31"), so the
board shows the whole film; the split shots get both halves. Bubbles (speech.draw) and the dead-zone check come in v2.

  python3 os32_board5.py  ->  customer-success/stage5/board5_v1.png (270 px) + one PNG per shot at 1080
"""
import os
import subprocess
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "customer-success", "stage5")
V31 = os.environ.get("V31", "/home/claude/ref31/one_star_rough_v31.mp4")
GEM = os.path.join(HERE, "..", "customer-success", "gemini32")
ST3 = os.path.join(HERE, "..", "customer-success", "stop3")

R = "robot"
# (shot, length v32, source, note). source: ("cam", camera, cast) | ("v31", t) | ("file", path)
ROWS = [
    ("1.1", 2.17, ("cam", "DON", [(R, None), ("don", "OS-D1", 101)]), "frame 0 = 6.6a; the gag 0-1.9"),
    ("1.1 gag", 0, ("file", os.path.join(GEM, "OS-D4_check_grip.png")), "horror held to 2.17"),
    ("1.2a", 2.00, ("file", os.path.join(OUT, "I_1.2a.png")), "the post, its count to 10K (os32_inserts, review 3)"),
    ("1.2b", 1.83, ("cam", "DON_CU", [(R, None), ("don", None, 90)]), "Don reads, V.O. ends"),
    ("1.4", 4.58, ("cam", "DON_PRINT", [(R, None), ("don", None, 75)]), "Approved. 75-77, D-point"),
    ("1.4b-a", 1.00, ("file", os.path.join(OUT, "I_1.4b-a.png")), "the reply big, its count past the post's 10K (os32_inserts, review 3)"),
    ("1.4b-b", 1.17, ("cam", "DON", [(R, None), ("don", None, 93)]), "Stupid human. 93 at the robot"),
    ("2.1a", 0.50, ("v31", 13.0), "dialing (v31 insert)"),
    ("2.1", 2.17, ("cam", "DON_LOW", [(R, None), ("don", "OS-D1", 81)]), "Let's fix this together. 81-83"),
    ("2.2a", 1.20, ("v31", 16.2), "FRI 9:00 (v31 insert)"),
    ("2.2b", 1.13, ("cam", "DON", [(R, None), ("don", "OS-D1", 119)]), "Don's face 119"),
    ("3.1p", 2.55, ("cam", "DON_PRINT", [(R, None), ("don", None, 118)]), "the robot prints the plan, its line (grill 22 Dec: 3.1 split)"),
    ("3.1", 1.12, ("cam", "DON_CU", [(R, None), ("don", "OS-D6", 75)]), "Approved. again (closer: not 1.4's frame)"),
    ("3.1b", 1.00, ("v31", 21.9), "the roll to the door (v31)"),
    ("3.2a", 0.83, ("v31", 22.8), "THU 11 > FRI 12 (v31 insert)"),
    ("3.2", 1.00, ("step", "DOOR"), "R1 mid-step (toward, as CTM 1.6): confident, the corner"),
    ("3.2w", 1.00, ("cam", "WIDE", [("sofia", "OS-S1"), (R, None), ("don", None)]), "the room (R1 at stage 6)"),
    ("3.3", 1.42, ("file", os.path.join(OUT, "d7b_v32", "OS_D7b_03.png"), [dict(who="don", x=268.2, y=397.8, r=103.8, screen=None)]),
     "Recovered. said at the chest (Tomas f03), then the plan goes up over his head (f16); Tomas 10:39 option 1"),
    ("3.4", 1.50, ("file", os.path.join(GEM, "inserts", "I-3.4_check.png")), "the AI plan, his Gemini finger (Tomas 10:44)"),
    ("3.4b", 1.67, ("cam", "CLIENT", [("client", "OS-C2", "suspicious")]), "the read: brow up (the 90-degree turn at stage 6)"),
    ("3.5", 1.83, ("cam", "CLIENT", [("client", "OS-C3", "suspicious")]), "Is this a joke? (disgust; Runway take)"),
    ("3.5b", 1.50, ("file", os.path.join(GEM, "throw", "t35b_2.png")), "the hit, 103 > 95"),
    ("4.1", 2.00, ("cam", "AT_DOOR", [("pam_door", "OS-P1"), ("client_stop", "OS-C8", "suspicious")]), "Wait. (review 22 Dec: no smile before the 7)"),
    ("4.2", 1.80, ("v31", 36.7), "the taped plan, hole at 7 (v31 insert)"),
    ("4.2b", 1.50, ("cam", "AT_DOOR", [("pam_door", "OS-P2b", None, (1.0, 0.6)), ("client_stop", "OS-C8", "suspicious")]),
     "Check your pocket. (doubt)"),
    ("4.3a", 1.30, ("file", os.path.join(GEM, "batch2", "c4seq", "C4_02_al.png")), "the pull"),
    ("4.3s", 1.00, ("cam", "CLIENT_PIECE", [("client", "OS-C5", "shock")]), "the 7 up: horror"),
    ("4.3w", 1.17, ("v31", 42.5), "the 7 fills the hole (v31 insert)"),
    ("4.4", 2.83, ("cam", "PAM_ROBOT_SAFE", [("pam_door", "OS-P5"), ("client_stop", "OS-C8", "dawning"), ("robot_step", None)]),
     "FOUND BY: HUMAN (paddle at stage 6)"),
    ("5.1", 2.25, ("cam", "AT_DOOR_51", [("pam_door", "OS-P3"), ("client_stop", "OS-C6b", "warm")]), "Your number. (polite, his phone to her)"),
    ("5.2a", 0.92, ("cam", "PAM", [("pam_door", "OS-P5")]), "her Gemini hands (OS-P5)"),
    ("5.2", 1.50, ("file", os.path.join(GEM, "inserts", "I-5.2_check.png")), "the number on the tape, her Gemini hand"),
    ("5.3", 1.75, ("file", os.path.join(GEM, "inserts", "I-5.3_check.png")), "Finds things., SAVE, his Gemini finger"),
    ("5.4c", 0.25, ("cam", "WIDE", [("sofia", "OS-S1"), (R, None), ("don", None)]), "the place"),
    ("5.4d", 1.08, ("cam", "DON_CU", [(R, None), ("don", None, 117)]), "Customer success. 117"),
    ("6.1", 1.00, ("cam", "CLIENT_STOP", [("client_stop", "OS-C7")]), "phone at his chest"),
    ("6.2", 1.50, ("file", os.path.join(GEM, "inserts", "I-6.2_check.png")), "the update, his Gemini finger"),
    ("6.3i", 1.00, ("file", os.path.join(GEM, "inserts", "I-6.3i_gemini_1.png")), "her hand holds the real phone, 1/5 on the screen, before the turn (Gemini, Tomas 10:58; moved before 6.3 on 22 Dec 11:47)"),
    ("6.3", 1.50, ("file", os.path.join(GEM, "inserts", "I-6.3v_gemini_1.png")), "Pam sits at her desk and turns the phone face down (v32 Pam, os32_desk_seated + Gemini; Tomas 11:11 option 3)"),
    ("6.3b-a", 1.30, ("v31", 61.7), "UPDATE: Pam found it. (v31 insert)"),
    ("6.3b-b", 1.03, ("cam", "DESK_LOW", [("pam", "OS-P5")]), "Some post. Others find. (OS-P5 moved)"),
    ("6.5", 1.67, ("cam", "SOFIA_MS_SAFE", [("sofia", "OS-S3")]), "Still one star. (shows the 1/5, deadpan)"),
    ("6.6a", 1.17, ("cam", "DON", [(R, None), ("don", "OS-D8", 119)]), "the clutch = frame 0"),
]


def v31_frame(t, path):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "%.3f" % t, "-i", V31, "-frames:v", "1", path], check=True)
    return Image.open(path).convert("RGB")


def frame(row):
    import os32_stop3 as S
    import os32_say as SAY
    S.HEADS.clear()
    im, src = _frame(row)
    if BUBBLES[0] and row[0] in SAY.LINES:
        im, fl = SAY.bubble(row[0], im, list(S.HEADS))
        im.save(os.path.join(OUT, "B_%s.png" % row[0].replace(" ", "_")))
    return im, src


BUBBLES = [False]                  # board v2 (22 Dec 10:17): the spoken lines (os32_say)


def _frame(row):
    name, _, src, _ = row
    p = os.path.join(OUT, "B_%s.png" % name.replace(" ", "_"))
    import os32_pocket as PK                               # review 4 (Tomas "imam 1"): the corner from R1 to 4.2b
    names = [r[0] for r in ROWS]
    PK.ON[0] = names.index("3.2") <= names.index(name) <= names.index("4.2b")
    if src[0] == "v31":
        return v31_frame(src[1], p), "v31"
    if src[0] == "step":                                    # the Client mid-step in the door (os32_entrance)
        import os32_entrance as EN, cs_cal
        im = EN.shot(src[1], cs_cal.FRI).convert("RGB"); im.save(p)
        return im, src[1]
    if src[0] == "file":
        im = Image.open(src[1]).convert("RGB").resize((1080, 1920))
        if len(src) > 2:                                    # opt-in (22 Dec, 3.3 Tomas frames): the speaker's head,
            import os32_stop3 as S                          # measured on the file (540 space), for the bubble
            S.HEADS.extend(src[2])
    else:
        import os32_stop3 as S
        import cs_cal
        after = [r[0] for r in ROWS].index(name) > [r[0] for r in ROWS].index("3.2a")
        im = S.shot(name, src[1], src[2], day=cs_cal.FRI if after else None).convert("RGB")   # review 7a
    im.save(p)
    return im, src[1] if src[0] == "cam" else "file"


def board(tiles, cols=8):
    w, h, cap = 270, 480, 44
    rows = (len(tiles) + cols - 1) // cols
    sh = Image.new("RGB", (w * cols, (h + cap) * rows), "white")
    d = ImageDraw.Draw(sh)
    try:
        f = ImageFont.truetype("DejaVuSans.ttf", 13)
    except OSError:
        f = ImageFont.load_default()
    for i, (row, im, src) in enumerate(tiles):
        x, y = (i % cols) * w, (i // cols) * (h + cap)
        sh.paste(im.resize((w, h)), (x, y + cap))
        col = (170, 30, 30) if src == "v31" else (0, 0, 0)
        d.text((x + 4, y + 3), "%s  %.2fs  %s" % (row[0], row[1], src), fill=col, font=f)
        d.text((x + 4, y + 22), row[3][:38], fill=(90, 60, 30), font=f)
    p = os.path.join(OUT, "board5_v2.png" if BUBBLES[0] else "board5_v1.png")
    sh.save(p)
    return p


if __name__ == "__main__":
    import os32_cams as OC
    import os32_gemini_batch2 as B
    OC._measure(); OC.hands_setup(); B.install()
    os.makedirs(OUT, exist_ok=True)
    import sys
    BUBBLES[0] = "--v2" in sys.argv
    tiles = []
    for row in ROWS:
        im, src = frame(row)
        tiles.append((row, im, src))
    print(board(tiles), "%.2f s" % sum(r[1] for r in ROWS))
    if BUBBLES[0]:
        import os32_say as SAY
        for k_, v in SAY.FAULTS.items():
            print(k_, v or "pass")
