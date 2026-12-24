"""Sting 3, Mr. Vale on the phone: code only (no credits). His painted mouths and blink (31a) on the phone pose (31b), a seamless 4 s.
    python3 vale_sting_phone_v1.py [stage 1-6]  -> work_people/s3_phone_stage<N>.mp4 (silent, 1080x1920, 30 fps)"""
import os, sys, subprocess, cv2, numpy as np
import vale_people_v1 as P, vale_plates_v1 as R, vale_set_v2 as V
from vale_people_v1 import C, OUT
ST = int(sys.argv[1]) if len(sys.argv) > 1 else 1; N, X, K = 120, 300, .78
body, hand, T = P.who("vale_phone"); src = {"closed": P.who("vale")[0], "mid": None, "open": P.who("vale_open")[0], "shut": P.who("vale_blink")[0]}


def patch(rgba, frm, box):
    if frm is None:
        return rgba
    x0, y0, x1, y1 = box; m = np.zeros((C, C), np.float32); m[y0:y1, x0:x1] = 1; m = cv2.GaussianBlur(m, (13, 13), 0)[..., None]; o = rgba.copy(); o[..., :3] = (o[..., :3] * (1 - m) + frm[..., :3] * m).astype(np.uint8); return o


MOUTH, EYES = (458, 390, 578, 458), (398, 262, 632, 372)
LINE = ["mid", "open", "mid", "closed", "open", "open", "mid", "closed", "closed", "mid", "open", "mid"]                            # one short, bored sentence


def state(f):
    i = (f - 36) // 4; mouth = LINE[i] if 0 <= i < len(LINE) else "closed"; return mouth, any(a <= f < a + 5 for a in (18, 96))


show = cv2.imread(os.path.join(V.S2, "location-pack", "dentist", "tv", "tv_ruby_mention.png")); base = R.load(("living", ST)); base = R.closed_table(base, ST) if ST in (4, 5) else base
room = V.s2_tv.on_plate(base.copy(), show, hang=True, std=V.s2_tv.STD); E = R.EDGE["living"] + 1; cache = {}


def frame(f):
    mouth, shut = state(f); br = round(2 * (1 - np.cos(2 * np.pi * f / 60)) / 2, 1); key = (mouth, shut, br)                        # he breathes twice in the loop
    if key not in cache:
        b = patch(body, src[mouth], MOUTH); b = patch(b, src["shut"], EYES) if shut else b; k = K * (1 + br / 900)
        img = room.copy(); r = cv2.resize(b, None, fx=K, fy=k, interpolation=cv2.INTER_AREA); V.blit(img, r[: int(T * k) + 6], int(X - C / 2 * K), E - int(round(T * k))); img[E:] = base[E:]
        h = cv2.resize(hand, None, fx=K, fy=K, interpolation=cv2.INTER_AREA); V.blit(img, h, int(X - C / 2 * K), E - int(round(T * K))); cache[key] = img
    return cache[key]


if __name__ == "__main__":
    out = os.path.join(OUT, "s3_phone_stage%d.mp4" % ST)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for f in range(N):
        p.stdin.write(frame(f).tobytes())
    p.stdin.close(); p.wait(); assert state(0) == state(N - 1); print(out, "drawings:", len(cache))
    cv2.imwrite("/tmp/s3.png", np.hstack([frame(f)[840:1560, 60:620] for f in (0, 20, 37, 41, 60)]))
