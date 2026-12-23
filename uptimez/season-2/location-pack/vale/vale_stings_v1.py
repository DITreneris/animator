"""Mr. Vale's Runway takes laid on our own 1080 stills: the room, the signs, the TV and every part of him that isn't moving are ours and sharp;
only the moving arm, head and lids come from the take. The sponsor on the TV is a parameter, so one take serves every episode.
    python3 vale_stings_v1.py  -> work_people/s1_mic_on.mp4, s2_dust.mp4, s4_welcome.mp4 (silent, 1080x1920, 30 fps; the takes' 24 fps frames 1:1)"""
import os, subprocess, cv2, numpy as np
import vale_people_v1 as P, vale_set_v2 as V
from vale_people_v1 import OUT, H
RW = os.path.join(H, "runway", "takes"); EL = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))


def stills(name, card=None):
    card = V.V1.card() if card is None else card; show = cv2.imread(os.path.join(V.S2, "location-pack", "dentist", "tv", "tv_ruby_mention.png")); mic = ("mic", 588, 1486, .60); mug = ("mug", 720, 1494, .34)
    if name == "s1_mic_on":
        f = lambda w, on: P.scene("podcast", [(w, 285, .84)], card, props=[mug, mic], extra=P.button(261, 1474), on_air=on); return f("vale", False), f("vale_press", True), f("vale", True)
    if name == "s2_dust":
        f = lambda w: P.scene("podcast", [(w, 285, .84)], card, props=[mic]); return f("vale"), f("vale_dust"), None
    f = lambda w: P.scene("living", [(w, 292, .78)], show, 4, props=[("vase", 640, 1500, .40), ("bagels", 880, 1512, .36)]); return f("vale"), f("vale_welcome"), None


TAKE = {"s1_mic_on": ("s1_v1.mp4", 60), "s2_dust": ("s2_v1.mp4", 0), "s4_welcome": ("s4_v1.mp4", 0)}                    # the take, the frame ON AIR lights


def far(a, b):
    """1 where the take differs from a still: small codec noise is ignored, edges get a tolerance of a pixel or two."""
    s = lambda i: cv2.GaussianBlur(cv2.resize(i, (540, 960), interpolation=cv2.INTER_AREA), (0, 0), 1.6).astype(np.int16)
    d = (np.abs(s(a) - s(b)).max(2) > 20).astype(np.uint8); d = cv2.morphologyEx(d, cv2.MORPH_OPEN, EL(3)); return d


def build(name, card=None, hold=0):
    f, lit = TAKE[name]; first, last, first_on = stills(name, card); c = cv2.VideoCapture(os.path.join(RW, f)); out = []; zone = np.zeros((960, 540), np.uint8); zone[395:765, 0:345] = 1; n = 0
    while True:
        ok, t = c.read()
        if not ok:
            break
        t = cv2.resize(t, (1080, 1920), interpolation=cv2.INTER_LANCZOS4); t = cv2.addWeighted(t, 1.45, cv2.GaussianBlur(t, (0, 0), 1.5), -0.45, 0)
        a = (first_on if first_on is not None and n >= lit else first); da, db = far(t, a) & zone, far(t, last) & zone
        up = lambda m, k: cv2.GaussianBlur(cv2.resize(cv2.dilate(m, EL(k)).astype(np.float32), (1080, 1920)), (0, 0), 2)[..., None]
        ma, mb = up(da, 13), up(db, 13)                                                                                 # where the take is not the first still / not the last one
        near = a * (1 - ma) + (last * (1 - mb) + t * mb) * ma; out.append(near.astype(np.uint8)); n += 1
    return out[:n] + [out[-1]] * hold


def write(frames, path):
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-crf", "15", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", path], stdin=subprocess.PIPE)
    for f in frames:
        p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait()


if __name__ == "__main__":
    S = []
    for n in TAKE:
        F = build(n); write(F, os.path.join(OUT, n + ".mp4")); d = [np.abs(cv2.resize(a, (270, 480)).astype(int) - cv2.resize(b, (270, 480))).mean() for a, b in zip(F, F[1:])]
        print(n, len(F), "biggest step %.2f at %d" % (max(d), int(np.argmax(d))), "median %.3f" % np.median(d)); S.append(np.hstack([cv2.resize(F[i][760:1560, 0:760], (380, 400), interpolation=cv2.INTER_AREA) for i in (0, 20, 38, 49, 53, 58, len(F) - 1)])); cv2.imwrite("/tmp/%s_full.png" % n, np.hstack([F[i][800:1560, 0:760] for i in (49, 54, 58)]))
    cv2.imwrite("/tmp/g.png", np.vstack(S))
