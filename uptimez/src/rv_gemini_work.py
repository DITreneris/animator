"""Approved. (E16): work frames for the cast's Gemini hands (hands plan v1, steps 7 and 7b; Tomas "proceed", 19 Dec).

One Gemini paint per rig POSE (a cut-out holds only for the pose it was painted on: Coming to the Meeting ledger 44):
the pose's first shot is drawn again exactly as on board v4 (night, props, canon hands as the guide), with the camera
pushed in on that person so the hands are big, then doubled to 1080x1920 (E16's 2.5/6.8 work frames were the stills
at 2x). Tomas paints the hands in Gemini with the character's prompt; the cut-out is what the paint changed against
this frame (rv_board4_patch / ctm_big_hands' method), laid in the rig's own coordinates in every shot of the pose.

  python3 rv_gemini_work.py [ids]   ->  ../the-review/gemini_hands/<id>_work.png, <id>_prompt.txt, poses.json, sheet
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
OUT = os.path.join(HERE, "..", "the-review", "gemini_hands")

# id: (who, the first shot, the other shots of the pose, what the hands do; props they touch)
POSES = {
    # Father, standing (dh_cast.father, pose angles from the board)
    "F1": ("father", "1.4a", [], "his left hand (right of the image) hangs relaxed; his right hand (left of the image) holds the folded grey metal chair by its top edge under his arm"),
    "F2": ("father", "1.4b", [], "one hand rests on the top of the opened grey folding chair's back, the other hangs relaxed"),
    "F3": ("father", "1.7a", ["1.7b", "6.10a"], "his raised hand pinches the thin cord of the paper ticket (REVIEW) hanging from the throne's crown, between the thumb and the side of the index finger, the ticket's words fully visible; the other hand hangs relaxed"),
    "F3h": ("father", "1.7h", [], "as F3 but at the top of a small hop: the raised hand pinches the cord just above the ticket; the other hand hangs relaxed"),
    "F4": ("father", "4.2b a", ["4.2b b"], "both hands hang relaxed at his sides, calm, slightly curled"),
    "F5": ("father", "6.1", ["6.3a", "6.7b", "6.9"], "both hands hang relaxed at his sides, calm, slightly curled"),
    "F6": ("father", "6.10b", [], "one hand carries the folded grey chair by its frame at his side, the other holds the folded paper report by its edge"),
    # Father, seated on the folding chair (rv_poses.father_folding)
    "FS1": ("father", "2.1", ["2.3"], "seated: his raised hand shows an open palm toward the throne, fingers together, a firm 'no'; the other hand rests on his knee"),
    "FS2": ("father", "5.9", ["5.2", "5.10"], "seated: both hands rest on his knees, calm"),
    "FS3": ("father", "5.3", [], "seated: his raised hand takes the invoice sheet between the thumb (in front) and the fingertips (behind), the words and the red stamp fully visible; the other hand rests on his knee"),
    # the Client (client_ps, E16's work clothes)
    "C1": ("client", "3.2", ["3.7a"], "both hands hang relaxed at his sides: big, heavy, knuckly hands of a strong man"),
    # Don (don_ps / rv_poses)
    "D-sleep": ("don", "1.1a", ["1.1c", "1.1b1", "7.1b0", "7.1b1", "7.1b2", "7.2"], "asleep across the throne: both hands limp and relaxed, fingers loosely curled (7.2 = 1.1a, the loop's seam)"),
    "D-back": ("don", "1.4a", ["1.1b2", "1.4b"], "lying on his back on the floor: both hands lie limp on the floor beside him"),
    "D-back2": ("don", "2.1", [], "lying on his back, starting to get up: both palms pushing on the floor"),
    "D-stand": ("don", "5.9", ["3.2", "3.4a", "3.7a", "3.7b", "3.7c", "4.2b a", "5.8b", "6.1", "6.3a", "6.4"], "both hands hang relaxed at his sides"),
    "D-palms": ("don", "4.2b b", [], "both hands raised in front of his belly, palms up, he looks down at them"),
    "D-52": ("don", "5.2", [], "stepping back: one open palm raised a little in front of him, the other hangs relaxed"),
    "D-fists": ("don", "6.7", ["6.7b", "6.9", "6.10b"], "both fists on his hips, elbows out"),
    "D-point": ("don", "6.5", ["6.6"], "his raised hand points one index finger up toward the robot's screen, not touching it; the other hand hangs relaxed"),
    "D-510": ("don", "5.10", [], "his raised hand rests flat on the gold edge of the throne's back, tilting it back proudly; the other hand hangs relaxed"),
    "D-report": ("don", "7.1a1", ["7.1a2"], "one hand holds the folded paper report's tail by its edge in front of him; the other hangs relaxed"),
}
ZOOM = {"father": 2.0, "client": 2.0, "don": 2.0}
# per pose (dx, dy, zoom) in world units, where the default centre on the head cut a hand off (looked at, 19 Dec)
CAMFIX = {"F1": (-15, 0, 3.2), "F3": (-18, -22, 3.6), "F3h": (-34, -28, 3.6), "F6": (0, 10, 3.2),
          "D-sleep": (-8, 25, 3.4), "D-back": (45, -45, 2.6), "D-back2": (45, -45, 2.6), "D-point": (25, -10, 4.2)}


def _prompt(who, hands_line):
    p = {
        "father": open(os.path.join(HERE, "..", "the-review", "gemini_hands", "_father_base.txt")).read(),
        "don": open(os.path.join(HERE, "..", "the-review", "gemini_hands", "_don_base.txt")).read(),
        "client": open(os.path.join(HERE, "..", "the-review", "gemini_hands", "_client_base.txt")).read(),
    }[who]
    return p.replace("[POSE]", hands_line)


def prompt_for(pid):
    who, sid, others, hands_line = POSES[pid]
    return _prompt(who, hands_line).replace("{FILE}", "%s_work.png" % pid)


def build(ids):
    import rv_board4_all as ALL
    A6, A1 = ALL.A6, ALL.A1
    meta = {}
    for pid in ids:
        who, sid, others, hands_line = POSES[pid]
        spec_fn = A1.SHOTS[sid]
        sp = spec_fn()
        heads = {}
        draw0 = sp["draw"]

        def draw(k, draw0=draw0):
            h = draw0(k) or {}
            heads.update(h)
            return h
        sp0 = dict(sp)
        sp0["draw"] = draw
        A1.SHOTS[sid] = lambda sp0=sp0: dict(sp0)
        try:
            A6.still(sid)                                   # once at the shot's own camera: where is he
        finally:
            A1.SHOTS[sid] = spec_fn
        hx, hy = heads[who][0], heads[who][1]
        cx, cy, z = sp["cam"]
        z2 = z * ZOOM[who]
        tx, ty = hx, hy + 55 * (1.0 / max(z, 1e-3)) * 1.6     # the frame's middle a little under his head: the hands
        if pid in CAMFIX:
            dx, dy, z2 = CAMFIX[pid]
            tx, ty = tx + dx, ty + dy
        sp1 = dict(sp)
        sp1["cam"] = (tx, ty, z2)
        A1.SHOTS[sid] = lambda sp1=sp1: dict(sp1)
        try:
            im, f, n = A6.still(sid)
        finally:
            A1.SHOTS[sid] = spec_fn
        big = im.convert("RGB").resize((1080, 1920), Image.LANCZOS)
        big.save(os.path.join(OUT, "%s_work.png" % pid))
        with open(os.path.join(OUT, "%s_prompt.txt" % pid), "w") as fh:
            fh.write(prompt_for(pid))
        meta[pid] = dict(who=who, shot=sid, shots=[sid] + others, cam=[tx, ty, z2], shot_cam=list(sp["cam"]), head=[hx, hy])
        print(pid, sid, "cam", (round(tx), round(ty), round(z2, 2)), "faults" if f else "")
    p = os.path.join(OUT, "poses.json")
    old = json.load(open(p)) if os.path.exists(p) else {}
    old.update(meta)
    json.dump(old, open(p, "w"), indent=1)
    return meta


def sheet(ids, out):
    f = ImageFont.truetype("DejaVuSans-Bold.ttf", 18)
    tw, th = 270, 480
    cols = 6
    rows = (len(ids) + cols - 1) // cols
    S = Image.new("RGB", (cols * (tw + 10) + 10, rows * (th + 40) + 10), (240, 240, 240))
    d = ImageDraw.Draw(S)
    for i, pid in enumerate(ids):
        im = Image.open(os.path.join(OUT, "%s_work.png" % pid)).resize((tw, th), Image.LANCZOS)
        x, y = 10 + (i % cols) * (tw + 10), 10 + (i // cols) * (th + 40)
        S.paste(im, (x, y + 30))
        d.text((x, y + 4), "%s  %s" % (pid, POSES[pid][1]), fill=(180, 0, 0), font=f)
    S.save(out)


if __name__ == "__main__":
    ids = sys.argv[1:] or list(POSES)
    build(ids)
    sheet(ids, "/tmp/rv_gemini_work_sheet.png")
