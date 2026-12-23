"""Reusable Runway takes: signing (P1) and the pen handover (P10). One reader for every episode.

A take is a 4 s, 24 fps, 720x1280 clip next to this file (mp4s stay out of git). TAKES gives each take's usable span
(frames outside it snap toward the Runway keys) and its marks (when things happen, seconds in the take).

    import takes
    for f in takes.frames("p10", 0.3, 2.5, shot=2.2):   # 1080x1920 BGR frames at 30 fps
        ...
"""
import os
import cv2

HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1080, 1920, 30

TAKES = {
    "p1": dict(file="p1_take_v1.mp4", use=(0.0, 4.0),
               marks={"pen_to_line": (0.8, 1.4), "stroke": (1.45, 2.85), "hold": (2.85, 4.0)}),
    "p10": dict(file="p10_take_v1.mp4", use=(0.04, 3.83),
                marks={"hold": (0.0, 0.5), "reach": (0.5, 1.2), "grip": (1.6, 1.9), "still": (2.4, 3.83)}),
}


def frames(name, t_in, t_out, shot=None, fps=FPS, size=(W, H)):
    """Frames of take `name` from t_in to t_out (seconds in the take), stretched to `shot` seconds (default: real
    speed), at `fps`, resized to `size`. Refuses a span outside the take's usable span."""
    tk = TAKES[name]
    lo, hi = tk["use"]
    if t_in < lo - 1e-6 or t_out > hi + 1e-6:
        raise ValueError(f"{name}: {t_in}-{t_out} s is outside the usable span {lo}-{hi} s")
    shot = shot or (t_out - t_in)
    cap = cv2.VideoCapture(os.path.join(HERE, tk["file"]))
    src_fps = cap.get(cv2.CAP_PROP_FPS)
    n = max(2, int(round(shot * fps)))
    for i in range(n):
        t = t_in + (t_out - t_in) * i / (n - 1)
        cap.set(cv2.CAP_PROP_POS_FRAMES, int(round(t * src_fps)))
        ok, f = cap.read()
        if not ok:
            raise IOError(f"{name}: no frame at {t:.2f} s")
        yield cv2.resize(f, size, interpolation=cv2.INTER_LANCZOS4)
