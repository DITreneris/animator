"""Cut Sofía's S2 hands out of the Gemini paints (order 13, the canon method): each sheet cell back onto its work frame,
then what the paint has that the handless frame has not, near her wrists = her hands (and what they hold).
  python3 cut_s2_hands.py <orders_dir>  ->  s2-hands-cut/<id>.png (RGBA, 1080 x 1920, frame coords) + hands.json + check"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
import cairo, cv2, numpy as np
import canon_enforce as CE
CE.setup()
import canon_hands as CH
CH.setup()
from kit import Ctx
import sofia_s2 as S2
import work_frames_s2_hands as WF

R_REACH = 330                  # px around a wrist that can hold her hand and its prop (A4 sheet, handbag)


def wrists(x, pose, face):
    got = []
    orig = S2.arm_s2
    def spy(*a, **k):
        p = orig(*a, **k); got.append(a[0].c.user_to_device(*p)); return p
    S2.arm_s2 = spy
    try:
        WF.draw(x, pose, face, ("none", "none"))
    finally:
        S2.arm_s2 = orig
    return got


def main(od):
    dst = os.path.join(od, "s2-hands-cut"); os.makedirs(dst, exist_ok=True)
    meta, checks = {}, []
    for sh, keys in WF.SHEETS.items():
        paint = cv2.imread(os.path.join(od, "s2-hands-paint", "13%s_paint.png" % sh))
        sent = cv2.imread(os.path.join(od, "s2-hands-work", "13%s_sheet_work.png" % sh))
        paint = cv2.resize(paint, (sent.shape[1], sent.shape[0]), interpolation=cv2.INTER_AREA)
        ch, cw = sent.shape[0] // 2, sent.shape[1] // 3
        names = [k for k in WF.FRAMES if k.split("_")[0] in keys]
        for i, n in enumerate(names):
            x, pose, face, jobs = WF.FRAMES[n]
            r, c = divmod(i, 3)
            cell = paint[r * ch:(r + 1) * ch, c * cw:(c + 1) * cw]
            nh = cv2.imread(os.path.join(od, "s2-hands-work", n + "_nohands.png"))
            fh = nh.shape[0] - WF.CROP_Y
            back = cv2.resize(cell, (WF.W, fh), interpolation=cv2.INTER_CUBIC)
            full = nh.copy(); full[WF.CROP_Y:] = back
            diff = np.abs(full.astype(int) - nh.astype(int)).sum(2)
            m = (diff > 60).astype(np.uint8)
            m[:WF.CROP_Y + 12] = 0
            m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
            ws = wrists(x, pose, face)
            near = np.zeros_like(m)
            for (px, py) in ws:
                cv2.circle(near, (int(px), int(py)), 70, 1, -1)
            reach = np.zeros_like(m)
            for (px, py) in ws:
                cv2.circle(reach, (int(px), int(py)), R_REACH, 1, -1)
            m = m & reach
            nlab, lab, st, _ = cv2.connectedComponentsWithStats(m)
            keep = np.zeros_like(m)
            for j in range(1, nlab):
                if (near[lab == j]).any() and st[j, 4] > 40:
                    keep[lab == j] = 1
            keep = cv2.morphologyEx(keep, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
            cs, _ = cv2.findContours(keep, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
            fill = np.zeros_like(keep); cv2.drawContours(fill, cs, -1, 1, -1)
            alpha = cv2.GaussianBlur(fill.astype(np.float32), (3, 3), 0)
            rgba = np.dstack([full, (alpha * 255).astype(np.uint8)])
            cv2.imwrite(os.path.join(dst, n + ".png"), rgba)
            meta[n] = {"sheet": sh, "cell": i + 1, "x": x, "pose": pose, "face": face, "jobs": jobs,
                       "wrists": [[float(a), float(b)] for a, b in ws], "feet": WF.FEET, "s": WF.S}
            comp = nh.copy(); a = alpha[..., None]
            comp = (full * a + nh * (1 - a)).astype(np.uint8)
            t = cv2.resize(comp[700:1920, 60:1020], (300, 381))
            cv2.putText(t, n, (6, 18), 0, 0.5, (255, 255, 255), 2); checks.append(t)
    json.dump(meta, open(os.path.join(dst, "hands.json"), "w"), indent=1)
    rows = [np.hstack(checks[i:i + 6]) for i in range(0, len(checks), 6)]
    cv2.imwrite(os.path.join(dst, "check_cut_on_nohands.png"), np.vstack(rows))
    print(len(meta), "cuts")


if __name__ == "__main__":
    main(sys.argv[1])
