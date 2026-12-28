"""The spoon flick, moved, v4 (Tomas 28 Dec 16:22 "good"): film v3 with the revenge on its end (spoon_revenge.py): she flicks her own coffee in his face, "Oops!", he sips from his empty cup: "Too fake. Again."
  python3 spoon_film_v4.py <work dir> <out.mp4>      SPOON_MUTE=1: no bubbles; PLAN=1: only the times"""
import sys, os; OUT, DST = sys.argv[1:3]; os.makedirs(OUT, exist_ok=True); ONLY_PLAN = os.environ.pop("PLAN", None); sys.argv = ["x"]
import spoon_revenge as R, spoon_film_v3 as F, json, math, functools, subprocess, cv2, numpy as np
from spoon_film_v3 import X0, PLAN, SAY, HIT, LEN, TF, MUTE, SAY_AS, CAM, NEAR, M, V, SA, O, DC_, drop, lips
LOOP = PLAN[-2:]; del PLAN[-2:]; now = lambda: len(PLAN) / TF; SHOT = {}; TWO = R.TWO
def rev(cam, him, key, line=None, **kw): SHOT[len(PLAN)] = (cam, him, key, line, kw); PLAN.append(("rev", cam, key, len(PLAN)))          # him: a function that gives Father's picture
S = lambda pose, face, hand=None, left=None, mouth=None, tear=None, shake=0.0: SA.act(pose, face, hand, tear, 1.0, shake, mouth, left)
dry = lambda n=128, l=None: lambda: DC_.lipped(n, l); wet = lambda u, l=None, nose=None: lambda: R.wet(DC_.lipped(128, l), u, nose); sip = lambda: R.sips()
# 1. he is done; she remembers what stands beside her
HIT["idea"] = now(); [rev(CAM, dry(), S(25, "idea", left="down"), air=(0, .5, 1, 1, .5)[i]) for i in range(5)]
HIT["dip"] = now(); [rev(CAM, dry(), S(32, "idea"), spoon=False, dip=True) for i in range(3)]
# 2. she turns to him: the trick
T = lambda pose, shake=0.0: R.turned(S(pose, "aim", shake=shake)); [rev(TWO, dry(), T(3 if i < 1 else 5), spoon=False, over=True, air=(0, .3, .7, 1)[i]) for i in range(4)]; HIT["flick3"] = now()
def spray(i):
    P = ((752, 322, 5, 200), (744, 306, 3.4, 230), (772, 300, 3, 280), (786, 312, 3.2, 330), (738, 338, 3, 190), (790, 338, 2.6, 10))
    def f(k):
        if i < 0: [drop(k, 735 + dx, 338 + dy, r, 205) for dx, dy, r in ((0, 0, 5.5), (-7, 7, 3.2), (5, -7, 2.8))]; return
        for x, y, r, an in P: t = i; dx, dy = (x - 762) * .55 * t, (y - 330) * .35 * t + 5 * t * t; drop(k, x + dx, y + dy, r * (1 - .1 * t), an)
    return f
rev(TWO, dry(), T(6), spoon=False, over=True, extra=[spray(-1)]); HIT["slap"] = now()
for i, ln in enumerate((3.5, 2, -.8, 0, 0, 0)): rev(TWO, wet(.15 + .07 * i), T(4), spoon=False, over=True, lean=ln, extra=[spray(i)] if i < 4 else [], punch=(1.04, 1.015, 1, 1, 1, 1)[i])
# 3. the spoon away, and the number she has rehearsed
HIT["clink2"] = now(); [rev(CAM, wet(.55 + .04 * i), S(32, "watch"), spoon=False, dip=True) for i in range(2)]
on = SAY["oops"] = now() + 1 / TF; L = lips("oops", on); d0 = len(PLAN)          # her first word of the film, her own take ("I'm so sorry" a third time was too many: Tomas 16:35)
for i in range(16): c = L.get(d0 + i); rev(CAM, wet(min(1, .62 + .03 * i)), S(17, "fake", None, "out", SAY_AS["fake"][c] if c else ("o", 14, 12), None, (0, -3)[i // 2 % 2]), "her" if 1 <= i < 13 else None, air=min(1, i / 3))
# 4. his face does not move; he sips from the empty cup; her smile gets out
[rev(CAM, wet(1, nose=.2 * i), S(17, "leak", None, "out")) for i in range(3)]; HIT["sip2"] = now(); [rev(CAM, sip, S(25, "leak", None, "down"), air=.5 - .5 * math.cos(i * .8)) for i in range(7)]
rev(CAM, wet(1, nose=.8), S(25, "leak", None, "down")); on = SAY["dadfake"] = now(); L = lips("dadfake", on); d0 = len(PLAN); n = math.ceil(LEN["dadfake"] * TF) + 3
for i in range(n): rev(CAM, wet(1, L.get(d0 + i), nose=min(1, .8 + .02 * i)), S(25, "leak", None, "down") if i < 3 else S(17, "flat", None, "out") if i < 10 else S(25, "disgust", left="down"), "him" if i < n - 1 else None)
# 5. again
HIT["dip2"] = now(); [rev(CAM, wet(1, nose=1), S(32, "flat" if i < 1 else "aim2"), spoon=False, dip=True) for i in range(3)]
PLAN.extend(LOOP); N = len(PLAN)
@functools.lru_cache(4)
def frame(d):
    if PLAN[d][0] != "rev": return F.frame(d)
    cam, him, key, line, kw = SHOT[d]; kw = dict(kw); z = kw.pop("punch", 1); im = R.shot(cam, him(), key, **kw); im = F.punch(im, z) if z != 1 else im
    if line and not MUTE: im = V.says(im, cam, "Oops!", 0) if line == "her" else R.says_dad(im, "Too fake. Again.", cam)
    return im
if __name__ == "__main__":
    json.dump(dict(n=N, tf=TF, say=SAY, hit=HIT, len=LEN), open(OUT + "/times.json", "w"), indent=1); print(N, "drawings %.2f s" % (N / TF), {k: round(v, 2) for k, v in SAY.items()}, {k: round(v, 2) for k, v in HIT.items()})
    if ONLY_PLAN: sys.exit()
    e = subprocess.Popen(("ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r %d -i - -r 24 -c:v libx264 -crf 15 -pix_fmt yuv420p -vf scale=out_color_matrix=bt709 -colorspace bt709 -color_primaries bt709 -color_trc bt709" % TF).split() + [DST], stdin=subprocess.PIPE)
    for d in range(N): e.stdin.write(cv2.cvtColor(frame(d), cv2.COLOR_BGR2RGB).tobytes())
    e.stdin.close(); e.wait()
