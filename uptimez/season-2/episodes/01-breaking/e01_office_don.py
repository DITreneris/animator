"""E01 Breaking: Don at mark 3 of the CEO office V1, in place of Sofía (Tomas 21 Dec: "A"). Work frames for Gemini.
Hands job (rules-hands-and-phones.md, Jobs): "A rig pose's hands ... across every shot of that pose: Father, Don, the
Client ... | one Gemini paint per POSE". Don's poses in E01: WAVE (beats 6, 9a: one arm up, an open palm, the elbow below
the hand so the thumb is up toward his head; anatomy first), OPEN (beat 7: both arms open toward the Client, palms up),
STAND (the nod and the glance at Father, 7b). The rig's arms with the canon hands drawn as Gemini's guide (Tomas 20 Dec:
never a figure without hands). office_s2_v2, office_hands_s2 and don_ps are not changed.
  python3 e01_office_don.py   -> /home/claude/out/e01_office_don_work_v1.png (+ one PNG per pose in /home/claude/gem_e01)
"""
import os
import sys
import numpy as np
import cv2

HERE = os.path.dirname(os.path.abspath(__file__))
SPLIT = os.path.join(HERE, "../../split")
sys.argv = ["x", "/tmp/gem/p5_start_clean.png", "/tmp/offr"]
sys.path.insert(0, SPLIT)
import office_hands_s2 as OH

DON_X, DON_F, DON_S = 102, 760, 0.98       # Tomas 21 Dec ("A"): Don and Father swap; Don at the left mark, the tallest
FATHER_X = 424                              # Father at the right mark (slim, hands folded): clear of the rail
FATHER_LOOK = [None]                        # board v2 (cold test 0/3, R6): his eyes up-left to the TV; None = as V1
FATHER_HIDE = [False]                       # motion (21 Dec): the room without Father, the plate behind his head turn
DON_HIDE = [False]                          # cut v7 (21 Dec): the room without Don, under his pop-in to the call
FATHER_FACE = [None]                        # board v3 (v2 test still 0/3): "low" brings the eyes up under the brows
POSES = {                                   # (left a1, a2, right a1, a2): kit's arm angles (0 = down, +90 = screen right)
    "stand": ((-8, 0, 8, 0), ("relax", "relax")),
    "wave": ((-8, 0, 100, 70), ("relax", "palm")),            # his screen-right arm up toward the TV, palm out
    "open": ((-22, -78, 22, 78), ("palm", "palm")),          # both arms open, the Client to his right
}


def render(pose):
    import don_ps as dp
    SP = OH.O.SP
    keep_marks = dict(OH.O.MARKS); keep_tf = OH.T_FATHER
    d = FATHER_X - keep_marks["father"][0]
    OH.O.MARKS["father"] = (FATHER_X, keep_marks["father"][1])
    OH.T_FATHER = tuple((x + d, y) for x, y in keep_tf)      # Father's hands follow him (the IK targets read this)
    undo = OH._install_ik()
    import dh_cast as dc
    keep_fa = dc.father
    if FATHER_HIDE[0]:
        dc.father = lambda *a, **kw: {"head": (0, 0), "hands": []}
    elif FATHER_LOOK[0] is not None:
        dc.father = lambda k, x, feet, s=1.0, pose="stand", face="hard", look=(0, 0), seed=1500: \
            keep_fa(k, x, feet, s, pose, FATHER_FACE[0] or face, FATHER_LOOK[0], seed)

    def don_at_left(k, x, f, s, face="knowing", look=(-0.4, -1)):
        if DON_HIDE[0]:
            return
        arms, hands = POSES[pose]
        SP.R.contact(k, DON_X, DON_F, 40 * DON_S / 0.6)
        dp.don(k, DON_X, DON_F, DON_S, arms, "grin" if pose != "stand" else "smug", (0.6, -1), hands=hands)
    keep_sofia = SP.sofia
    SP.sofia = don_at_left                                   # mark 3's slot draws Don, at the left mark
    try:
        return OH.O.render("V1")
    finally:
        SP.sofia = keep_sofia
        dc.father = keep_fa
        undo()
        OH.O.MARKS.clear(); OH.O.MARKS.update(keep_marks); OH.T_FATHER = keep_tf


def main():
    os.makedirs("/home/claude/gem_e01", exist_ok=True)
    tiles = []
    for p in POSES:
        img = render(p)
        cv2.imwrite(f"/home/claude/gem_e01/office_don_{p}_work.png", img)
        t = cv2.resize(img, (540, 960), interpolation=cv2.INTER_AREA)
        cv2.line(t, (470, 380), (470, 860), (0, 0, 255), 1)          # the right rail's edge (x 470, y 380-860)
        cv2.putText(t, p, (12, 940), 0, 1.0, (255, 255, 255), 2)
        tiles.append(t)
    cv2.imwrite("/home/claude/out/e01_office_don_work_v1.png", np.hstack(tiles))


if __name__ == "__main__":
    main()


# ---- composite (21 Dec): our render, Don's box from Gemini, the Client's and Father's O3 hands (Father's moved) ----
GEM = {"wave": "e01_don_wave_gemini_v1.png", "open": "e01_don_open_gemini_v1.png", "stand": "e01_don_stand_gemini_v1.png"}
DON_BOX = (0, 370, 205, 660)          # frame units: Don's head, arms and hands (left of the chair), Gemini's pixels


def _feather(patch, base, x0, y0):
    h, w = patch.shape[:2]
    a = np.zeros((h, w), np.float32); f = 6
    a[f:-f, f:-f] = 1; a = cv2.GaussianBlur(a, (13, 13), 0)[..., None]
    roi = base[y0:y0 + h, x0:x0 + w].astype(np.float32)
    base[y0:y0 + h, x0:x0 + w] = (patch * a + roi * (1 - a)).astype(np.uint8)


def composite(pose):
    img = render("stand")                                   # the rig's arms down: Gemini's box brings the pose
    o3 = cv2.imread(OH.O3)
    k = 2 / OH.Z
    shift = {"client": 0, "father": (FATHER_X - 102) * 2}
    for who in ("client", "father"):
        x0, y0, x1, y1 = OH.O3_BOXES[who]
        patch = cv2.resize(o3[y0:y1, x0:x1], (round((x1 - x0) * k), round((y1 - y0) * k)), interpolation=cv2.INTER_AREA)
        _feather(patch, img, round(x0 * k + OH.X0 * 2) + shift[who], round(y0 * k + OH.Y0 * 2))
    if pose in GEM and not DON_HIDE[0]:
        g = cv2.imread(os.path.join(SPLIT, "gemini", GEM[pose]))
        x0, y0, x1, y1 = [v * 2 for v in DON_BOX]
        _feather(g[y0:y1, x0:x1], img, x0, y0)
    return img


def sheet():
    tiles = []
    for p in ("stand", "wave", "open"):
        img = composite(p)
        cv2.imwrite(f"/home/claude/out/e01_office_don_{p}_v1.png", img)
        t = cv2.resize(img, (540, 960), interpolation=cv2.INTER_AREA)
        cl = cv2.resize(img[700:1340, 0:1080], (540, 320), interpolation=cv2.INTER_AREA)
        sm = np.pad(cv2.resize(img, (270, 480), interpolation=cv2.INTER_AREA), ((0, 0), (135, 135), (0, 0)), constant_values=40)
        tiles.append(np.vstack([t, cl, sm]))
    cv2.imwrite("/home/claude/out/e01_office_don_sheet_v1.png", np.hstack(tiles))


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[-1] == "sheet":
    pass
