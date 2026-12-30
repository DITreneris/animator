"""Dad report, variant B "out through the glass" (Tomas 24 Dec: an alternative with all of the first one's strengths,
for a part after E10; "use the wine shots we already have"). A frame strip, stills first.
  A    wide: Father counts (constant gag A), the Client reports            (the same as variant A)
  in   zoom into the club TV; the TV gag full frame                         (the same as variant A)
  out  the picture shrinks into Father's raised wine glass (close-up FTM-12 take 2): the news is in his wine
  CU   a beat on the glass and his eye, the reflection a ghost in the wine
  Good push-in medium (FTM-12 takes 10 / 9: open / round): "Good."
  pull the camera pulls back from the push-in to the wide (B6): the glass, the stack, the guard
The way out is new: the camera leaves through his glass, not the TV. Pose change hidden by the CU.
  python3 ftm_report_glass_v1.py [OUT dir]"""
import os, sys, subprocess, cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "running-gags"))
import dad_report_tv as DR
P = lambda f: os.path.join(HERE, f)
FPS = 30
T = dict(a=2.2, zin=0.6, tv=1.8, zout=0.6, cu=0.5, good=0.8, pull=0.5, b=1.5)
N = {k: int(round(v * FPS)) for k, v in T.items()}; TOTAL = sum(N.values())
L = lambda f: cv2.resize(cv2.imread(P(f)), (1080, 1920), interpolation=cv2.INTER_AREA)

COUNT = [cv2.imread(P("club_5_count_%02d.png" % i)) for i in (0, 4, 8, 12)]
REP5, B6 = cv2.imread(P("05_report_picked.png")), cv2.imread(P("06_good_glass_picked.png"))
CU = L("ftm12_take2.jpg")                                    # Tomas's wine close-up
PUSH_OPEN, PUSH_OO = L("ftm12_take10.jpg"), L("ftm12_take9.jpg")
PUSH_M = np.float32([[1.2798, 0, -138.0], [0, 1.2545, -216.7]])  # B6 -> push-in, ECC 0.91 (takes 9 and 10 alike)
GLASS = (425.0, 275.0, 225.0, 400.0)                         # the bowl above his fingers in the CU, 9:16
AD = P("../cain/vote_for_cain_final_1080x1920.mp4"); AD_T0 = 14.0 - T["a"]


def client_layer():
    d = (cv2.absdiff(REP5, COUNT[0]).max(2) > 30).astype(np.uint8); m = np.zeros_like(d); m[900:1400, :330] = d[900:1400, :330]
    m = cv2.morphologyEx(cv2.dilate(m, np.ones((15, 15), np.uint8)), cv2.MORPH_CLOSE, np.ones((41, 41), np.uint8))
    return cv2.GaussianBlur(m.astype(np.float32), (15, 15), 0)[..., None]


def pull(u):
    """u=0 the push-in, u=1 the wide: one camera move, the push-in drawing fading into the wide one on the way."""
    e = DR.ease(u)
    sx, sy = 1 + (PUSH_M[0, 0] - 1) * (1 - e), 1 + (PUSH_M[1, 1] - 1) * (1 - e)
    tx, ty = PUSH_M[0, 2] * (1 - e), PUSH_M[1, 2] * (1 - e)
    wide = cv2.warpAffine(B6, np.float32([[sx, 0, tx], [0, sy, ty]]), (1080, 1920), borderMode=cv2.BORDER_REPLICATE)
    # the push drawing at this camera: push = M*b6  ->  out = S_t*b6 + t  =>  out = (S_t/M)*(push - Mt) + t
    rx, ry = sx / PUSH_M[0, 0], sy / PUSH_M[1, 1]
    push = cv2.warpAffine(PUSH_OO, np.float32([[rx, 0, tx - rx * PUSH_M[0, 2]], [0, ry, ty - ry * PUSH_M[1, 2]]]),
                          (1080, 1920), borderMode=cv2.BORDER_REPLICATE)
    a = min(1.0, e * 5.0)                                      # the drawings hand over at the start of the move (short ghost)
    return cv2.addWeighted(push, 1 - a, wide, a, 0)


def build():
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(AD_T0), "-i", AD, "-frames:v", str(TOTAL), "-f", "rawvideo",
                          "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
    tv = list(np.frombuffer(raw, np.uint8).reshape(-1, 1920, 1080, 3)); tv += [tv[-1]] * (TOTAL - len(tv))
    plate = cv2.imread(P("../office/ad_14s.png")); rect = DR.find_screen(COUNT[0], plate)
    cl = client_layer()
    A = [(COUNT[(i // 4) % 4] * (1 - cl) + REP5 * cl).astype(np.uint8) for i in range(N["a"] + N["zin"])]
    fr = []
    for i in range(N["a"]):
        fr.append(DR.zoom_frame(A[i], tv[i], rect, 0.0, plate))
    for i in range(N["zin"]):
        j = N["a"] + i; fr.append(DR.zoom_frame(A[j], tv[j], rect, (i + 1) / N["zin"], plate))
    k = N["a"] + N["zin"]
    fr += tv[k:k + N["tv"]]; k += N["tv"]
    for i in range(N["zout"]):                                    # out through the wine
        fr.append(DR.zoom_frame(CU, tv[k + i], GLASS, 1 - (i + 1) / N["zout"], lens=DR.LENS_WINE))
    k += N["zout"]
    for i in range(N["cu"]):
        fr.append(DR.zoom_frame(CU, tv[k + i], GLASS, 0.0, lens=DR.LENS_WINE))
    k += N["cu"]
    for i in range(N["good"]):                                    # "Good.": open, round, held round
        fr.append(PUSH_OPEN if i < 8 else PUSH_OO)
    for i in range(N["pull"]):
        fr.append(pull((i + 1) / N["pull"]))
    fr += [B6] * N["b"]
    return fr


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/ftm_glass"; os.makedirs(out, exist_ok=True)
    fr = build(); print("frames", len(fr), "s", len(fr) / FPS)
    marks = {}
    t = 0
    for k, v in N.items():
        marks[k] = t; t += v
    pick = [0, marks["zin"] + 9, marks["tv"] + 20, marks["zout"] + 3, marks["zout"] + 9, marks["zout"] + 14,
            marks["cu"] + 8, marks["good"] + 2, marks["good"] + 14, marks["pull"] + 4, marks["pull"] + 9, len(fr) - 1]
    tiles = []
    for i in pick:
        tl = cv2.resize(fr[i], (216, 384), interpolation=cv2.INTER_AREA)
        cv2.putText(tl, "%d  %.2fs" % (i, i / FPS), (6, 376), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1, cv2.LINE_AA)
        tiles.append(tl)
    cv2.imwrite(os.path.join(out, "glass_strip.png"), np.vstack([np.hstack(tiles[:6]), np.hstack(tiles[6:])]))
    if os.environ.get("RENDER"):
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", "30",
                              "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                              "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", os.environ["RENDER"]],
                             stdin=subprocess.PIPE)
        for f in fr:
            p.stdin.write(cv2.cvtColor(f, cv2.COLOR_BGR2RGB).tobytes())
        p.stdin.close(); p.wait()
