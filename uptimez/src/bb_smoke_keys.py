"""E17 exterior smoke as HELD KEYS from what we have (16 Dec, Tomas: "darom jau iš to, ką turim"): our work frame
smoke_work_push.png under smoke cut from his 9:16 pictures — two early frames of his 9:16 video and his two 9:16
stills — each registered once onto our frame. Only the smoke blob that grows out of the blown pane is kept (the
connected component through the window), so facade ghosts and the men never come across."""
import sys
import cv2
import numpy as np

import bld_set as B  # noqa: E402
import bb_establish as E  # noqa: E402

import os
GEM = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "the-big-bang", "gemini")
REF = cv2.imread(os.path.join(GEM, "smoke_work_push.png"))
H, W = REF.shape[:2]
SOURCES = {          # key: (file in gemini/, note). K2 (his video at 2.0 s) dropped: the camera had moved, a pale slab came along
    "K1": (os.path.join(GEM, "smoke_video9x16_0p5s_src.png"), "his 9:16 video, 0.5 s"),
    "K3": (os.path.join(GEM, "smoke_still_lean_src.png"), "his 9:16 still: the column leaning left"),
    "K4": (os.path.join(GEM, "smoke_still_tall_src.jpg"), "his 9:16 still: the column, taller"),
}


def to_px(x, z):
    """building metres on the front face -> our 1080x1920 push frame"""
    cx, cy, zz = E.push_view()
    px, py = B.P(x, 0, z)
    return ((px - cx) * zz + 270) * 2, ((py - cy) * zz + 480) * 2


def seed():
    m = np.zeros((H, W), np.uint8)
    q = np.int32([to_px(6.15, 20.8), to_px(8.0, 20.8), to_px(8.0, 23.4), to_px(6.15, 23.4)])
    cv2.fillPoly(m, [q], 1)
    return cv2.dilate(m, np.ones((25, 25), np.uint8))


SEED = seed()
PANE = np.zeros((H, W), np.float32)
cv2.fillPoly(PANE, [np.int32([to_px(6.15, 20.8), to_px(8.0, 20.8), to_px(8.0, 23.4), to_px(6.15, 23.4)])], 1)
PANE = cv2.GaussianBlur(PANE, (7, 7), 0)                              # the pane and its frame stay ours
ORB = cv2.ORB_create(6000)
KR, DR = ORB.detectAndCompute(cv2.cvtColor(REF, cv2.COLOR_BGR2GRAY), None)


def register(img):
    k, d = ORB.detectAndCompute(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY), None)
    m = sorted(cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True).match(d, DR), key=lambda x: x.distance)[:500]
    M, inl = cv2.estimateAffinePartial2D(np.float32([k[x.queryIdx].pt for x in m]),
                                         np.float32([KR[x.trainIdx].pt for x in m]), ransacReprojThreshold=3)
    return M, int(inl.sum())


def key(name):
    img = cv2.imread(SOURCES[name][0])
    M, n = register(img)
    V = cv2.warpAffine(img, M, (W, H))
    cover = cv2.erode(cv2.warpAffine(np.ones(img.shape[:2], np.uint8), M, (W, H)), np.ones((15, 15), np.uint8))
    d = np.abs(V.astype(np.int16) - REF.astype(np.int16)).max(2)
    b = ((d > 30) & (cover > 0)).astype(np.uint8)
    b[:, 600:] = 0                                                   # the men's side never
    b = cv2.morphologyEx(b, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11)))
    n_, lab = cv2.connectedComponents(b)
    keep = np.unique(lab[(SEED > 0) & (lab > 0)])                    # only blobs that pass through the window
    f = np.isin(lab, keep).astype(np.uint8)
    cs, _ = cv2.findContours(f, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    g = np.zeros_like(f)
    cv2.drawContours(g, cs, -1, 1, -1)                               # fill the inside
    A = cv2.GaussianBlur(cv2.dilate(g, np.ones((3, 3), np.uint8)).astype(np.float32), (5, 5), 0)
    return V, A, n


def keys_sheet(path):
    tiles = [REF]
    for k_ in SOURCES:
        V, A, n = key(k_)
        out = (REF * (1 - A[..., None]) + V * A[..., None]).astype(np.uint8)
        tiles.append(out)
    cv2.imwrite(path, np.hstack([cv2.resize(t, (288, 512), interpolation=cv2.INTER_AREA) for t in tiles]))


BIRTH = [("smoke_motion_preview_src.gif", 0), ("smoke_motion_preview_src.gif", 1),
         ("smoke_dense_preview_src.gif", 1), ("smoke_dense_preview_src.gif", 2), ("smoke_dense_preview_src.gif", 3)]


def gif_frame(name, n):
    cap = cv2.VideoCapture(os.path.join(GEM, name))
    cap.set(cv2.CAP_PROP_POS_FRAMES, n)
    ok, f = cap.read()
    return f


def birth_layer(name, n):
    """the smoke's birth from his GIFs (code-drawn puffs on our own frame, 405x720, diff 1.7 from it): the puffs
    cut out against our frame at their size, then scaled up to ours."""
    small = gif_frame(name, n)
    ref_s = cv2.resize(REF, (small.shape[1], small.shape[0]), interpolation=cv2.INTER_AREA)
    d = np.abs(small.astype(np.int16) - ref_s.astype(np.int16)).max(2)
    a = cv2.morphologyEx((d > 18).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)).astype(np.float32)
    a = cv2.GaussianBlur(a, (3, 3), 0)
    V = cv2.resize(small, (W, H), interpolation=cv2.INTER_CUBIC)
    A = cv2.resize(a, (W, H), interpolation=cv2.INTER_LINEAR)
    return V, A


def preview(out_dir, fps=24, scale=0.5):
    """the held-key smoke shot, ~3.5 s: K0 hold, K1 rising out of the window, then K1/K3/K4 boiling every 6 frames,
    the smoke layer growing slowly from the window (anchored there, so it never leaves the window)."""
    import os
    keys = {k: key(k) for k in ("K1", "K3", "K4")}
    births = [birth_layer(n_, i_) for n_, i_ in BIRTH]
    ys = np.arange(H, dtype=np.float32)[:, None]
    wy = float(np.where(SEED.any(1))[0].min())                       # the window's top on screen
    wx = float(np.where(SEED.any(0))[0].mean())
    cycle = ["K1", "K3", "K4", "K3"]
    n = int(3.5 * fps)
    for i in range(n):
        t = i / fps
        if t < 0.4:
            img = REF.copy()
        elif t < 0.9:                                                    # the birth: his GIF puffs, 10 fps
            V, A = births[min(int((t - 0.4) * 10), len(births) - 1)]
            img = (REF * (1 - A[..., None]) + V * A[..., None]).astype(np.uint8)
        else:
            if t < 1.15:
                name, mix = "K1", (t - 0.9) / 0.25                       # dissolve the last puffs into K1
            else:
                name, mix = cycle[int((t - 1.15) * fps // 6) % len(cycle)], 1.0
            V, A, _ = keys[name]
            g = 1.0 + 0.05 * max(0.0, t - 0.9) / 2.6                  # slow growth from the window
            M = np.float32([[g, 0, wx * (1 - g)], [0, g, wy * (1 - g)]])
            Vg = cv2.warpAffine(V, M, (W, H))
            Ag = cv2.warpAffine(A, M, (W, H))
            dark = (Vg.max(2) < 90).astype(np.float32)                    # Gemini's own hole and frame lines
            Ag = Ag * (1 - cv2.dilate(PANE, np.ones((9, 9), np.uint8)) * dark)   # -> our window shows; smoke stays
            img = (REF * (1 - Ag[..., None]) + Vg * Ag[..., None])
            if mix < 1.0:
                Vb, Ab = births[-1]
                prev = REF * (1 - Ab[..., None]) + Vb * Ab[..., None]
                img = prev * (1 - mix) + img * mix
            img = img.astype(np.uint8)
        img = cv2.resize(img, (int(W * scale), int(H * scale)), interpolation=cv2.INTER_AREA)
        cv2.imwrite(os.path.join(out_dir, "p_%03d.png" % i), img)
    return n


if __name__ == "__main__":
    import tempfile
    keys_sheet(os.path.join(GEM, "smoke_keys_sheet.png"))
    print("frames:", preview(tempfile.mkdtemp()), "(encode with ffmpeg -framerate 24)")


def gif_shot(out_dir, fps=24, scale=0.5, src="window_smoke_src.gif"):
    """v3 (16 Dec, Tomas: "taip, dūmai iš šio GIF"): the smoke from his Window_smoke.gif (on our own frame, 80 frames
    over 6 s), cut out per frame and laid on our frame. Only the blob through the blown pane, never right of x 600:
    the men stay ours and clean (the GIF greys and soots them; the closing T0 has them clean)."""
    cap = cv2.VideoCapture(os.path.join(GEM, src))
    frames = []
    while True:
        ok, f = cap.read()
        if not ok:
            break
        frames.append(f)
    n_src, dur = len(frames), 6.0
    n = int(dur * fps)
    close = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11))
    for i in range(n):
        f = frames[min(int(i / fps * n_src / dur), n_src - 1)]
        d = np.abs(f.astype(np.int16) - REF.astype(np.int16)).max(2)
        b = (d > 26).astype(np.uint8)
        b[:, 600:] = 0
        b = cv2.morphologyEx(cv2.morphologyEx(b, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)), cv2.MORPH_CLOSE, close)
        _, lab = cv2.connectedComponents(b)
        keep = np.unique(lab[(SEED > 0) & (lab > 0)])
        g = np.isin(lab, keep).astype(np.uint8)
        cs, _ = cv2.findContours(g, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        h = np.zeros_like(g)
        cv2.drawContours(h, cs, -1, 1, -1)
        A = cv2.GaussianBlur(cv2.dilate(h, np.ones((3, 3), np.uint8)).astype(np.float32), (5, 5), 0)
        img = (REF * (1 - A[..., None]) + f * A[..., None]).astype(np.uint8)
        img = cv2.resize(img, (int(W * scale), int(H * scale)), interpolation=cv2.INTER_AREA)
        cv2.imwrite(os.path.join(out_dir, "p_%03d.png" % i), img)
    return n


def t0_loop(out_dir, fps=24, scale=0.5, hold=3, secs=6.0):
    """the closing T0 (picked 16 Dec): his 16 smoke frames t0_smoke16_00..15 on our t0_work.png form a seamless
    cycle (15->00 is a normal step), so they loop under the lines as long as needed; men untouched."""
    keys = [cv2.imread(os.path.join(GEM, "t0_smoke16_%02d.png" % k)) for k in range(16)]
    h, w = keys[0].shape[:2]
    size = (int(w * scale), int(h * scale))
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "t0_loop16_preview_%d.mp4" % size[0])
    vw = cv2.VideoWriter(out, cv2.VideoWriter_fourcc(*"mp4v"), fps, size)
    for i in range(int(secs * fps)):
        vw.write(cv2.resize(keys[(i // hold) % 16], size, interpolation=cv2.INTER_AREA))
    vw.release()
    return out


def t0_closing(out_dir, fps=24, scale=0.5, hold=4, tail=2.0):
    """the closing T0 (16 Dec): his 8 smoke frames painted on our t0_work.png (only the smoke differs from it: the
    men are untouched), as held keys every `hold` frames, then the last one held `tail` s for "Rest in peace."."""
    keys = [cv2.imread(os.path.join(GEM, "t0_smoke_%02d.png" % k)) for k in range(1, 9)]
    seq = [k for k in keys for _ in range(hold)] + [keys[-1]] * int(tail * fps)
    for i, img in enumerate(seq):
        img = cv2.resize(img, (int(img.shape[1] * scale), int(img.shape[0] * scale)), interpolation=cv2.INTER_AREA)
        cv2.imwrite(os.path.join(out_dir, "p_%03d.png" % i), img)
    return len(seq)
