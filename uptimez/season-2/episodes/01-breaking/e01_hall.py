"""E01 Breaking, beat 4: the hall (split D, locked), work frame for Gemini. Sofía on mark 3 watches the TV; the robot
(HR, bow tie) beside her bows, holds out the coffee in one hand, a heart on its screen; Sofía takes the cup without
looking (R3, kept). Hands job: "Sofía at rest ... Gemini" and the pose row "one Gemini paint per POSE"; the robot's own
claw. The mug is the series' mug (da_cups.mug). The TV shows the P5 Ruby (Tomas 21 Dec: one Ruby). split_s2_v1 unchanged.
  python3 e01_hall.py   -> /home/claude/gem_e01/hall_robot_work.png, /home/claude/out/e01_hall_work_v1.png
"""
import os
import sys
import numpy as np
import cv2

HERE = os.path.dirname(os.path.abspath(__file__))
SPLIT = os.path.join(HERE, "../../split")
sys.argv = ["x", "/tmp/gem/p5_start_clean.png", "/tmp/hall"]
sys.path.insert(0, SPLIT)
sys.path.insert(0, os.path.join(SPLIT, "..", "..", "src"))
import rv_poses                    # first: its rv_hands.setup() runs da_arms.setup() (office_s2_v2's order)
import split_s2_v1 as SP
import bp_set as bs

SOF = (150, 500, 0.60)            # front and centre (Don's mark 1): two people only, so the frame is not one crowded corner
ROB = (272, 500, 0.60)            # to her right, on the same floor line, facing her (frame x ~ 390, clear of the rail)
CUP = (214, 392)                  # world: the cup between them at her chest height
BOW = -0.14                        # the bow is code at animation (a lean at the hip, runway-shot-from-canon §6); the work frame stands


def sofia(k):
    import sofia_ob as so
    x, f, s = SOF
    so.CANON[0] = True
    SP.R.contact(k, x, f, 28 * s / 0.47)
    so.POSES["take"] = so._ik(-1, -10, -120) + so._ik(1, (CUP[0] + 6 - x) / s, (CUP[1] + 4 - f) / s)
    so.sofia(k, x, f, s, "take", "knowing", (0.4, -1))       # her eyes on the TV, not on the robot


def robot(k):
    import robot_ps as rp
    import da_cups as dc
    x, f, s = ROB
    SP.R.contact(k, x, f, 26 * s / 0.48)
    rp.robot(k, x, f, s, arms=((-100, -10), (8, 0)), tilt=0.0, visor="heart", look=(-0.6, -0.2))


def mug(k):
    import da_cups as dc
    dc.mug(k, CUP[0], CUP[1] + 8, 0.95, handle=1)


def render():
    L = SP.LAYOUTS["D"]
    return SP.render(L["cam"], L["tv"], [robot, sofia, mug], ())   # the mug over her hand: Gemini paints the grip


def main():
    img = render()
    os.makedirs("/home/claude/gem_e01", exist_ok=True)
    cv2.imwrite("/home/claude/gem_e01/hall_robot_work.png", img)
    t = cv2.resize(img, (540, 960), interpolation=cv2.INTER_AREA)
    cl = cv2.resize(img[900:1500, 0:700], (540, int(540 * 600 / 700)), interpolation=cv2.INTER_AREA)
    cv2.imwrite("/home/claude/out/e01_hall_work_v1.png", np.hstack([t, np.vstack([cl, np.full((960 - cl.shape[0], 540, 3), 40, np.uint8)])]))


if __name__ == "__main__":
    main()
