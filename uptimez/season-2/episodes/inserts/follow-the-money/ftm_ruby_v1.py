"""Follow the Money v2: Ruby's show as the spine (Tomas 24 Dec: "pradedam nuo gag, kad 5000 žada surinkti...").
The clip is Tomas's `Ruby_TV_2_Suzan_final.mp4` (29.8 s, 1080x1920, captions burnt in), copied to ruby/ruby_tv_2_suzan.mp4.
Times measured on its frames and captions:
  15.5-17.4 Suzan "My husband wants a world record!" · 17.6-18.6 Ruby "In marriage?" · 18.8-19.9 "In shaking hands."
  20.0-24.8 the handshake montage, the counter climbing · 24.8-25.5 4,999 · 25.6 5,000 and confetti
  26.7-29.8 Suzan "He never shakes mine." (26.5-26.7 is still Cain and the confetti)
The clip is cut at 4,999: the bribe behind the poster is the 5,000th handshake, and the club TV shows the record.

Office TV: the TV picture is landscape (154, 264, 772x435 at 1080, the same in all four office shots, matched to
office/tv_still_cain.png at 0.96-0.97); a portrait picture sits in its middle (STRIP) with a blurred, enlarged copy
of itself in the wings, as the plate's own TV shows the ad. The plate's glass sheen (plate minus its own picture) is
kept on top of the new picture."""
import os, sys, subprocess, cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "running-gags"))
import dad_report_tv as DR

P = lambda f: os.path.join(HERE, f)
CLIP = P("ruby/ruby_tv_2_suzan.mp4")
W, H, FPS, SR = 1080, 1920, 30, 48000
TV = (154, 264, 772, 435)                         # the office TV picture
STRIP = (154 + 369 * 772 / 1080, 264, 342 * 772 / 1080, 435)   # its portrait middle (x 417.8, w 244.5)
T_PROMISE, T_MONTAGE, T_4999, T_5000, T_SHAKES_MINE, T_END = 15.5, 20.0, 24.8, 25.6, 26.7, 29.8


def clip_frames(t0, t1):
    n = int(round((t1 - t0) * FPS))
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", "%.3f" % t0, "-i", CLIP, "-frames:v", str(n), "-f", "rawvideo",
                          "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
    return list(np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3))


def clip_audio(t0, t1):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", "%.3f" % t0, "-i", CLIP, "-t", "%.3f" % (t1 - t0), "-vn", "-ac", "1",
                          "-ar", str(SR), "-f", "f64le", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.float64).copy()
    n = int(round((t1 - t0) * SR)); a = np.pad(a, (0, max(0, n - len(a))))[:n]
    f = int(0.02 * SR); a[:f] *= np.linspace(0, 1, f); a[-f:] *= np.linspace(1, 0, f)
    return a


def frame_at(t):
    return clip_frames(t, t + 1.0 / FPS)[0]


def opening():
    """Ruby's show full frame: the promise, "In marriage?", "In shaking hands.", the montage at double speed, held on
    4,999. Returns frames and the audio (the montage's sound at natural speed: music under it)."""
    a = clip_frames(T_PROMISE, T_MONTAGE)
    m = clip_frames(T_MONTAGE, T_4999)[::2]
    hold = clip_frames(T_4999, T_4999 + 0.5)
    frames = a + m + hold
    snd = np.concatenate([clip_audio(T_PROMISE, T_MONTAGE), clip_audio(T_MONTAGE, T_MONTAGE + len(m) / FPS),
                          clip_audio(T_4999, T_4999 + 0.5)])
    return frames, snd


_plate_pic = None


def _plate_tv_picture():
    """what the office plates' own TV shows (landscape band of tv_still_cain), at TV size."""
    global _plate_pic
    if _plate_pic is None:
        tv = cv2.imread(P("office/tv_still_cain.png"))
        rows = np.flatnonzero(tv.max(2).max(1) > 20)
        _plate_pic = cv2.resize(tv[rows[0]:rows[-1] + 1], (TV[2], TV[3]), interpolation=cv2.INTER_AREA)
    return _plate_pic


def tv_picture(pic):
    """a portrait frame as the office TV shows it: blurred, enlarged wings and the frame in the middle."""
    tw, th = TV[2], TV[3]
    s = tw / W
    wing = cv2.resize(pic, (tw, int(round(H * s))), interpolation=cv2.INTER_AREA)
    y0 = (wing.shape[0] - th) // 2
    wing = cv2.GaussianBlur(wing[y0:y0 + th], (0, 0), 14)
    mid = cv2.resize(pic, (int(round(STRIP[2])), th), interpolation=cv2.INTER_AREA)
    x0 = int(round(STRIP[0] - TV[0]))
    wing[:, x0:x0 + mid.shape[1]] = mid
    return wing


def office_with(img, pic):
    """an office shot with the given frame on its TV, the plate's sheen kept."""
    x, y, w, h = TV
    out = img.copy()
    reg = out[y:y + h, x:x + w].astype(np.int16)
    gloss = reg - _plate_tv_picture().astype(np.int16)
    gloss = cv2.GaussianBlur(gloss.astype(np.float32), (0, 0), 3)       # keep the sheen, not the old picture's detail
    gloss = np.clip(gloss, -25, 25)
    out[y:y + h, x:x + w] = np.clip(tv_picture(pic).astype(np.float32) + gloss, 0, 255).astype(np.uint8)
    return out


def zoom_out(office_img, pic, n_zoom, n_hold):
    """from the TV's middle filling the frame back to the office (the dad-report move backwards)."""
    plate = office_with(office_img, pic)
    fr = [DR.zoom_frame(plate, pic, STRIP, 1 - (i + 1) / n_zoom, pic) for i in range(n_zoom)]
    return fr + [plate] * n_hold
