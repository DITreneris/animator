"""One Star v32 stage 6: motion strips (10 fps PNG sheets, drawing by drawing), Tomas 22 Dec 11:21: holds + Gemini
keys, the quick moments first.
  python3 os32_strips.py [name ...]   -> customer-success/stage6/strip_<name>.png
  3.3    Recovered. at the chest, then the lift (his OS_D7b_01..16, v32 tie/stain/fit): 0.5 s chest, 0.4 s lift, top held
  3.5    the throw and the hit (gemini32/throw/os32_3.5_3.5b_v2.mp4, stage 3)
  4.3a   the pull from the pocket and the 7 up (gemini32/batch2/c4seq/os32_4.3a_4.3s_v1.mp4)"""
import os, sys, subprocess
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
CS = os.path.join(HERE, "..", "customer-success")
OUT = os.path.join(CS, "stage6")
FPS = 10
TW, TH = 216, 384


def sheet(name, frames, labels, cols=7):
    rows = (len(frames) + cols - 1) // cols
    sh = Image.new("RGB", (cols * TW, rows * (TH + 18)), "white"); d = ImageDraw.Draw(sh)
    for i, (im, lb) in enumerate(zip(frames, labels)):
        x, y = (i % cols) * TW, (i // cols) * (TH + 18)
        sh.paste(im.convert("RGB").resize((TW, TH)), (x, y + 18)); d.text((x + 4, y + 3), lb, fill="black")
    p = os.path.join(OUT, "strip_%s.png" % name); sh.save(p)
    return p


def from_clip(path, t0=0.0, t1=None):
    tmp = "/tmp/strip_clip"; os.makedirs(tmp, exist_ok=True)
    for f in os.listdir(tmp):
        os.remove(os.path.join(tmp, f))
    cmd = ["ffmpeg", "-v", "error", "-y", "-ss", "%.3f" % t0, "-i", path]
    if t1:
        cmd += ["-t", "%.3f" % (t1 - t0)]
    subprocess.run(cmd + ["-vf", "fps=%d" % FPS, os.path.join(tmp, "f%03d.png")], check=True)
    return [Image.open(os.path.join(tmp, f)).copy() for f in sorted(os.listdir(tmp))]


# 3.3: which of his drawings shows at each 1/10 s (14 = 1.42 s): chest 0.5, lift 0.4, the top held 0.5
SEQ33 = [1, 2, 3, 3, 3, 5, 8, 11, 14, 16, 16, 16, 16, 16]
SAY33 = 6                      # "Recovered." over the head for the first 0.6 s (the plan reaches his crown at f09)


def s33():
    import os32_say as SAY
    D = os.path.join(CS, "stage5", "d7b_v32")
    heads = [dict(who="don", x=268.2, y=397.8, r=103.8, screen=None)]
    frames, labels = [], []
    for i, f in enumerate(SEQ33):
        im = Image.open(os.path.join(D, "OS_D7b_%02d.png" % f)).convert("RGB")
        if i < SAY33:
            im, _ = SAY.bubble("3.3", im, heads)
        frames.append(im); labels.append("%.1f s  f%02d" % (i / FPS, f))
    return sheet("3.3", frames, labels)


def s35():
    """3.5 on the board's frame (OS-C3, suspicious, the corner in his pocket) with two Gemini keys of the throw
    (throw32/T35_K1 release, K2 follow-through; his arm is Gemini's, as 4.3a), then 3.5b (stage 3's DON hit)"""
    import os32_cams as OC; OC._measure(); OC.hands_setup()
    import os32_gemini_batch2 as B; B.install()
    import os32_board5 as BD, os32_stop3 as S, os32_say as SAY
    BD.BUBBLES[0] = False
    k0, _ = BD.frame([r for r in BD.ROWS if r[0] == "3.5"][0]); heads = list(S.HEADS)
    k0 = k0.convert("RGB")
    T = os.path.join(CS, "gemini32", "throw32")
    k1 = Image.open(os.path.join(T, "T35_K1_gemini_1.png")).convert("RGB")
    k2 = Image.open(os.path.join(T, "T35_K2_gemini_1.png")).convert("RGB")
    said, _ = SAY.bubble("3.5", k0.copy(), heads)
    plan = [(said, "K0 line")] * 11 + [(k1, "K1 release")] * 2 + [(k2, "K2 follow")] * 5
    fd = os.path.join(CS, "gemini32", "throw", "clip35")
    bs = sorted(f for f in os.listdir(fd) if f.startswith("b"))[::3]
    bb = [Image.open(os.path.join(fd, f)).convert("RGB") for f in bs]
    bb += [bb[-1]] * (15 - len(bb))
    plan += [(im, "3.5b hit") for im in bb]
    return sheet("3.5", [p[0] for p in plan], ["%.1f s  %s" % (i / FPS, p[1]) for i, p in enumerate(plan)])


def s43a():
    """4.3a: his four Gemini drawings (os32_c4_seq.TIMING, 1.30 s), then the cut to 4.3s as the board has it
    (OS-C5, the shock face, 1.0 s): the c4seq clip ended on OS-C5's plain face"""
    import os32_c4_seq as C4
    fr, lb = [], []
    t = 0
    for name, n in C4.TIMING[:-1]:
        im = C4.aligned(name)
        for _ in range(n):
            if t % 3 == 0:
                fr.append(im); lb.append("%.1f s  4.3a %s" % (t / 30.0, name))
            t += 1
    shock = Image.open(os.path.join(CS, "stage5", "B_4.3s.png")).convert("RGB")
    for i in range(10):
        fr.append(shock); lb.append("%.1f s  4.3s shock" % (1.3 + i / FPS))
    return sheet("4.3a", fr, lb)


STRIPS = {"3.3": s33, "3.5": s35, "4.3a": s43a}

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in sys.argv[1:] or STRIPS:
        print(STRIPS[n]())
