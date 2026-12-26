"""One Star v32 stage 7 (Tomas 22 Dec 13:39 "proceed" on the first video): the rough cut at 540 from the stage 6 strips.

The strips are the drawings at 10 per second (os32_strips); here they are put in the board's order, each drawing held
three frames at 30 fps, and the sound is laid under them (os32_mix). Nothing is redrawn.

  python3 os32_rough.py frames   ->  /tmp/os32_rough/fNNNN.png (540 x 960) + order.json
  python3 os32_rough.py video    ->  customer-success/stage7/one_star_rough_v32_540.mp4 (not committed)
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CS = os.path.join(HERE, "..", "customer-success")
TMP = "/tmp/os32_rough"
OUT = os.path.join(CS, "stage7")

CAP = {}


def _grab(name, frames, labels, cols=7):
    CAP[name] = (list(frames), list(labels))
    return name


def scene(fn):
    import os32_strips as ST
    keep = ST.sheet
    ST.sheet = _grab
    try:
        name = fn()
    finally:
        ST.sheet = keep
    return CAP.pop(name)


def _after(fr, lb, prefix, ins):
    """insert (frames, labels) after the last drawing whose label holds `prefix`"""
    i = max(k for k, l in enumerate(lb) if prefix in l) + 1
    return fr[:i] + ins[0] + fr[i:], lb[:i] + ins[1] + lb[i:]


# 22 Dec 15:08 "karpom, neprarandam metimu ir juokingu kadru": each shot's kept length (s), cut from its end, never
# shorter than its line's end (os32_mix.LINES + the take); throws, the crumple, the plan, the shock, the seam untouched
TRIM_ON = [True]
TRIM = {"1.4": 3.7, "1.4b-b": 1.2, "2.1": 1.9, "2.2b": 0.6, "3.1b": 0.6, "3.2": 0.8, "3.2w": 0.6, "4.1": 1.5,
        "4.2": 1.4, "4.2b": 1.3, "4.4": 2.6, "5.1": 1.4, "5.2a": 0.6, "5.3": 1.2, "6.2": 1.0, "6.3b-a": 1.1}


def frames():
    import os32_strips as ST
    os.makedirs(TMP, exist_ok=True)
    for f in os.listdir(TMP):
        os.remove(os.path.join(TMP, f))
    order = []
    n = [0]

    import os32_mix as MX
    cnt = {}

    def put(fr, lb):
        for im, l in zip(fr, lb):
            sh = MX.shot_of(l)
            cnt[sh] = cnt.get(sh, 0) + 1
            if TRIM_ON[0] and sh in TRIM and cnt[sh] > round(TRIM[sh] * 10):
                continue
            im.convert("RGB").resize((540, 960)).save(os.path.join(TMP, "f%04d.png" % n[0]))
            order.append(l); n[0] += 1

    put(*scene(ST.s1))
    put(*scene(ST.s2))
    f3, l3 = scene(ST.s3_part)
    f3, l3 = _after(f3, l3, " 3.2w ", scene(ST.s33))
    f35 = scene(ST.s35)
    put(f3 + f35[0], l3 + f35[1])
    del f3, f35
    f4, l4 = scene(ST.s4_part)
    f4, l4 = _after(f4, l4, " 4.2b ", scene(ST.s43a))
    put(f4, l4)
    del f4
    put(*scene(ST.s5))
    put(*scene(ST.s6))
    json.dump(order, open(os.path.join(TMP, "order.json"), "w"), indent=0)
    print("%d drawings = %.2f s" % (n[0], n[0] / 10.0))


def video():
    import os32_mix as MX
    os.makedirs(OUT, exist_ok=True)
    order = json.load(open(os.path.join(TMP, "order.json")))
    total = len(order) / 10.0
    v = os.path.join(TMP, "v.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "10", "-i", os.path.join(TMP, "f%04d.png"),
                    "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                    "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", v], check=True)
    a = MX.mix(total, os.path.join(TMP, "a.wav"))
    out = os.path.join(OUT, "one_star_rough_v32_540.mp4")
    MX.mux(v, a, out)
    print(out)


if __name__ == "__main__":
    {"frames": frames, "video": video}[sys.argv[1]]()
