"""Season 2 eye test v2 (Tomas 21 Dec on v1: "negeras kadras, nes DAD tarsi kabo viršuje").
v1's mark put his head (212, r 14: top 198) at the raised blinds' bottom bar (~200) and his feet free above the sill
(314): a man hung from the blinds. v2: the marks go down to head 238 (top 224, 24 units of air under the bar) and the
feet to ~322, behind the sill, so he stands behind a window. Eyes: variant b of v1 (pupils further, lid up).
Two framings: W the reaction two-shot re-aimed lower; C a single close-up per watcher (face ~1/3 of the frame width),
the eyes plan's answer to v1's finding that no eye reads in the two-shot at feed size.
  python3 eyes_test_v2.py <out dir>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
OUT = sys.argv[1]
sys.argv = [sys.argv[0], OUT]
import cv2, numpy as np
import eyes_test_v1 as E

HEAD = 238
for w in E.WHO.values():
    w["head"] = HEAD
CAMS = {"W": (754, 262, 3.20),
        "C_father": (700, 252, 6.0), "C_client": (806, 252, 6.0)}


def tile(im, w, label):
    im = cv2.resize(im, (w, int(im.shape[0] * w / im.shape[1])), interpolation=cv2.INTER_AREA)
    im = cv2.copyMakeBorder(im, 34, 6, 6, 6, cv2.BORDER_CONSTANT, value=(255, 255, 255))
    cv2.putText(im, label, (6, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.45 if w < 400 else 0.6, (0, 0, 0), 1, cv2.LINE_AA)
    return im


def main():
    os.makedirs(OUT, exist_ok=True)
    for who in E.WHO:
        for size in (540, 270):
            rows = []
            for cam in ("W", "C_" + who):
                E.CAM = CAMS[cam]
                rows.append(np.hstack([tile(E.render(who, st, "b"), size,
                                            "%s %s  %.1f px" % (cam[0], st, E.travel_px(who, "b", st) * size / 270))
                                       for st in E.STATES]))
            cv2.imwrite(os.path.join(OUT, "eyes_v2_%s_%d.png" % (who, size)), np.vstack(rows))
        for cam in ("W", "C_" + who):
            E.CAM = CAMS[cam]
            print(who, cam, "pupil travel at 270: %s" % " ".join("%s %.1f" % (st, E.travel_px(who, "b", st))
                                                                for st in E.STATES))


if __name__ == "__main__":
    main()
