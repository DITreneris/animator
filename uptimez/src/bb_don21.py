"""E17 v6.12 (21 Dec, cold test: "DOR"): the floor label DON in the Runway take 2.1, redrawn whole left of the
archive cabinet. The take is a still room under the label (frame diff <= 20, codec only), so one patch serves all
frames: the old letters inpainted out, D and O pasted 42 px left from the take itself, N drawn to their stroke.
Writes runway/tear21/bb_2_1_v2.mp4 (audio copied). `python3 bb_don21.py stills` -> v4/bb_don21_stills.png"""
import os, sys, subprocess
import numpy as np, cv2, cairo
EP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "the-big-bang")
SRC = os.path.join(EP, "runway", "tear21", "bb_2_1_v1.mp4")
OUT = os.path.join(EP, "runway", "tear21", "bb_2_1_v2.mp4")
Y0, Y1, X1 = 740, 815, 247          # the label's band in clip px (540x960); the cabinet starts at x 248
S = 42                              # shift left


def patch():
    f = "/tmp/bb_don21_f.png"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "1.0", "-i", SRC, "-frames:v", "1", f], check=True)
    a = cv2.imread(f)
    R = a[Y0:Y1, 0:X1].copy()
    ink = np.clip((110.0 - R.max(axis=2)) / 60.0, 0, 1)                 # soft ink alpha
    hard = (R.max(axis=2) < 110).astype(np.uint8)
    plate = cv2.inpaint(R, cv2.dilate(hard, np.ones((5, 5), np.uint8)), 6, cv2.INPAINT_TELEA)
    col = np.median(R[hard.astype(bool) & (R.max(axis=2) < 60)], axis=0)
    out = plate.astype(np.float32)
    # D and O (x 60..222 of the band) and the dash, moved S left
    keep = np.zeros_like(ink); keep[:, 0:222] = ink[:, 0:222]
    sh = np.zeros_like(keep); sh[:, 0:X1 - S] = keep[:, S:X1]
    for k in range(3):
        out[..., k] = out[..., k] * (1 - sh) + col[k] * sh
    # N: stems as wide as D's stem, the height of D, drawn antialiased
    ys = np.where(ink[:, 60:140].max(axis=1) > 0.5)[0]; top, bot = ys.min() + 0.5, ys.max() + 0.5
    xs = np.where(ink[int((top + bot) / 2), 60:140] > 0.5)[0]; stem = 17.0
    surf = cairo.ImageSurface(cairo.FORMAT_A8, X1, Y1 - Y0); c = cairo.Context(surf)
    x0 = 228 - S; w = 52
    c.rectangle(x0, top, stem, bot - top); c.rectangle(x0 + w - stem, top, stem, bot - top)
    c.move_to(x0, top); c.line_to(x0 + stem + 2, top); c.line_to(x0 + w, bot); c.line_to(x0 + w - stem - 2, bot)
    c.close_path(); c.fill()
    na = np.ndarray((Y1 - Y0, surf.get_stride()), np.uint8, surf.get_data())[:, :X1] / 255.0
    for k in range(3):
        out[..., k] = out[..., k] * (1 - na) + col[k] * na
    # feather the patch edge into the take
    al = np.ones((Y1 - Y0, X1), np.float32); al[:3] = np.linspace(0, 1, 5)[1:4, None]; al[-3:] = np.linspace(1, 0, 5)[1:4, None]
    al[:, -3:] = np.minimum(al[:, -3:], np.linspace(1, 0, 5)[1:4][None])
    rgba = np.dstack([out.clip(0, 255).astype(np.uint8), (al * 255).astype(np.uint8)])
    p = "/tmp/bb_don21_patch.png"; cv2.imwrite(p, rgba)
    return p, a


def build():
    p, _ = patch()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-i", p, "-filter_complex",
                    f"[0:v][1:v]overlay=0:{Y0}:format=auto,format=yuv420p", "-c:v", "libx264", "-crf", "14",
                    "-preset", "veryfast", "-c:a", "copy", OUT], check=True)
    print("wrote", OUT)


if __name__ == "__main__":
    if sys.argv[1:] == ["stills"]:
        p, a = patch(); pt = cv2.imread(p, cv2.IMREAD_UNCHANGED); b = a.copy()
        al = pt[..., 3:4] / 255.0; b[Y0:Y1, 0:X1] = (pt[..., :3] * al + b[Y0:Y1, 0:X1] * (1 - al)).astype(np.uint8)
        crop = lambda im: cv2.resize(im[680:860, 0:320], None, fx=2, fy=2)
        cv2.imwrite(os.path.join(EP, "v4", "bb_don21_stills.png"), np.vstack([crop(a), crop(b)]))
    else:
        build()
