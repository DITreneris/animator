"""THE BIG BANG (episode 17): the Client's forearms and hands as skin in the two opening Runway takes (P7 segment 1;
Tomas 20 Dec: "juodos nuo riešų iki alkūnių, nėra gerai" -- his forearms and hands are skin, as client_ps.ARMS_SKIN
draws them in every code shot). The takes came from keys with the old black forearms and dark gloves; no new Runway
(Tomas). Per frame, in a box round his arms: the large dark, non-blue masses (forearms, gloves; thin outlines, the
navy jeans, the watch's green dial left alone) are painted his face's skin, keeping their shading, and given back a
1 px ink edge.

  python3 bb_arms_rw.py   ->  ../the-big-bang/runway/takes/<take>_arms.mp4 (+ a before/after sheet)
"""
import os
import subprocess
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
TAKES = os.path.join(HERE, "..", "the-big-bang", "runway", "takes")
SKIN = np.array([118., 152., 205.], np.float32)      # BGR, sampled on his cheek in the takes
INK = np.array([38., 34., 40.], np.float32)
BOX = (300, 680, 720, 910)                           # x0, y0, x1, y1 at 720 x 1280: his forearms and hands
LO, HI, AMIN = 20, 82, 900
# v2 (Tomas 20 Dec: "0:03 pasikeičia client rankų spalva"): v1 painted the take's cheek colour darkened by 0.80-1.0
# shading, so his forearms came out tan (170,127,98) and changed at the cut to 1.3's code skin. v2 paints client_ob.SKIN
# (230,176,140), as ARMS_SKIN draws him in the code shots, with light shading only. Writes <take>_arms2.mp4.
V2 = [True]
SKIN2 = np.array([140., 176., 230.], np.float32)     # BGR = client_ob.SKIN (0.9, 0.69, 0.55)
SHADE2 = (0.92, 0.08)
# v3 (21 Dec, Tomas: "pradžioje aiškiai matosi, kaip rankos pasiverčia kitokiomis" -> A: greasy everywhere): the code
# shots and 1.3's Gemini hands carry his E14 oil smudges (D-V4-1 B); the takes had clean skin, so the cut at 2.27 s
# changed his arms. v3 puts the same soft oil smudges on each arm's skin, placed by fractions of that arm's own box
# every frame, so they ride with the arm. Writes <take>_arms3.mp4.
V3 = [True]
OIL = np.array([0.11, 0.15, 0.21], np.float32) * 255          # BGR of bb_board_hands._grease's oil
SPOTS = [(0.40, 0.30, 0.09), (0.58, 0.48, 0.07), (0.38, 0.80, 0.08), (0.66, 0.88, 0.065)]   # u, v, r/w: 2 forearm, 2 hand


def grease(roi, keep):
    """per ARM (the box's left and right halves, all its pieces as one), a few smudges at fixed fractions of its box"""
    lay = np.zeros(keep.shape, np.float32)
    mid = keep.shape[1] // 2
    for half in (slice(0, mid), slice(mid, keep.shape[1])):
        m = np.zeros_like(keep); m[:, half] = keep[:, half]
        ys, xs = np.nonzero(m)
        if len(xs) < AMIN:
            continue
        x, y, w, h = xs.min(), ys.min(), xs.max() - xs.min() + 1, ys.max() - ys.min() + 1
        for j, (u, v, rr) in enumerate(SPOTS):
            cx, cy = int(x + u * w), int(y + v * h)
            r = max(2, int(rr * w))
            cv2.ellipse(lay, (cx, cy), (r, int(r * 0.75)), 15 * j, 0, 360, 0.55, -1)
    lay = cv2.GaussianBlur(lay, (0, 0), 1.4) * (keep > 0)
    roi[:] = roi * (1 - lay[..., None]) + OIL[None, None, :] * lay[..., None]


FILES = ["rw_light_v1_seedance_4s_lips.mp4", "rw_v3_seedance_8s_lips.mp4"]   # opening v2 (bb_lips): his mouth on the cigar


def recolor(im):
    x0, y0, x1, y1 = BOX
    roi = im[y0:y1, x0:x1].astype(np.float32)
    b, g, r = roi[..., 0], roi[..., 1], roi[..., 2]
    luma = 0.114 * b + 0.587 * g + 0.299 * r
    dark = (luma < HI) & (b < r + 14) & (g < r + 6)
    core = cv2.morphologyEx((dark & (luma >= LO)).astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(core, 8)
    keep = np.zeros(core.shape, np.uint8)
    for i in range(1, n):
        if st[i, cv2.CC_STAT_AREA] >= AMIN:
            keep[lab == i] = 1
    keep = cv2.dilate(keep, np.ones((5, 5), np.uint8)) & (dark & (luma >= LO)).astype(np.uint8)
    keep = cv2.morphologyEx(keep, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))     # no thin rail line beside a hand
    k = keep.astype(bool)
    t = np.clip((luma - LO) / (HI - LO), 0, 1)
    sk, (s0, s1) = (SKIN2, SHADE2) if V2[0] else (SKIN, (0.80, 0.20))
    roi[k] = (sk[None, None, :] * (s0 + s1 * t)[..., None])[k]
    if V3[0]:
        grease(roi, cv2.erode(keep, np.ones((3, 3), np.uint8)))
    edge = (keep - cv2.erode(keep, np.ones((3, 3), np.uint8))).astype(bool)
    roi[edge] = INK
    out = im.copy(); out[y0:y1, x0:x1] = np.clip(roi, 0, 255).astype(np.uint8)
    return out


def run(name):
    src = os.path.join(TAKES, name)
    dst = src.replace(".mp4", "_arms3.mp4" if V3[0] else "_arms2.mp4" if V2[0] else "_arms.mp4")
    cap = cv2.VideoCapture(src)
    fps = cap.get(cv2.CAP_PROP_FPS); w = int(cap.get(3)); h = int(cap.get(4))
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "%dx%d" % (w, h),
                          "-r", str(fps), "-i", "-", "-i", src, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264",
                          "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "copy", dst],
                         stdin=subprocess.PIPE)
    sheet, i = [], 0
    while True:
        ok, im = cap.read()
        if not ok:
            break
        o = recolor(im)
        if i % 40 == 0:
            sheet.append(np.hstack([im[640:960, 280:720], o[640:960, 280:720]]))
        p.stdin.write(o.tobytes()); i += 1
    p.stdin.close(); p.wait()
    cv2.imwrite(dst.replace(".mp4", "_sheet.png"), np.vstack(sheet))
    print("wrote", dst, i, "frames")
    return dst


if __name__ == "__main__":
    for f in FILES:
        run(f)
