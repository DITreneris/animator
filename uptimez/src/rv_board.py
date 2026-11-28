"""Approved. (episode 16), stage 5: the board (Tomas 28 Nov /grill-me: "5 Board pagal procesa").

One key frame per shot at 540 (two keys where the scene file has them), drawn by rv_layouts.render (the night lock,
the canon hands and props, every frame check), then:
  board   per act, each frame at 270 under a plain mock of the app (top bar, the button column, the caption block),
          labelled with the shot, its time and its line: G3 by eye on top of the measured checks
  cold    neutral sheets for G4 (no labels but a number and a time stamp, no app, no text from the script):
          two sheets at ~400 px tiles and one at phone size (270)
  python3 rv_board.py frames 1 2 3     (renders and caches the frames of those acts, /tmp/rv_board/<label>.png)
  python3 rv_board.py sheets           (writes ../the-review/rv_board_act<N>_v1.png and the cold sheets)
"""
import os
import sys
import textwrap
import cairo
from PIL import Image, ImageDraw, ImageFont

import rv_layouts as L
import rv_scenes as sc

EP = L.EP
CACHE = "/tmp/rv_board"
COLD = "/tmp/board_test"


def keys():
    out = []
    for a in range(1, 8):
        for sid in L.ACTS[a]:
            sp = L.specs(sid)
            for n, one in enumerate(sp):
                out.append((a, sid, one, sid + ("abcd"[n] if len(sp) > 1 else "")))
    return out


def frames(acts):
    os.makedirs(CACHE, exist_ok=True)
    fails = []
    for a, sid, one, lab in keys():
        if a not in acts:
            continue
        L.LABEL[0] = lab
        surf, msgs = L.render(sid, one)
        L.LABEL[0] = None
        msgs = msgs + ["HAND " + f for f in L.HAND_FAULTS.get(lab, [])]
        msgs = [m for m in msgs if not any(m.startswith(k_) for k_ in L.KNOWN.get(sid, ()))] if hasattr(L, "KNOWN") else msgs
        surf.write_to_png(os.path.join(CACHE, lab + ".png"))
        fails += [(lab, m) for m in msgs]
        print("%-6s %s" % (lab, "ok" if not msgs else msgs))
    return fails


def app(img):
    """a plain app mock over a 540x960 frame: the top bar, the button column, the caption block (G3 by eye)."""
    im = img.convert("RGBA")
    o = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    d.rectangle((0, 0, 540, 96), fill=(0, 0, 0, 70))
    for i, tx in enumerate(("Following", "For You")):
        d.text((170 + i * 110, 40), tx, fill=(255, 255, 255, 220))
    for i in range(5):                                          # the button column (x > 470, y 380-860)
        y = 420 + i * 88
        d.ellipse((480, y, 530, y + 50), fill=(255, 255, 255, 150))
    d.rectangle((0, 820, 470, 960), fill=(0, 0, 0, 60))        # the caption block
    d.text((20, 850), "@uptimez", fill=(255, 255, 255, 230))
    for j in range(2):
        d.rectangle((20, 880 + j * 24, 380 - j * 120, 892 + j * 24), fill=(255, 255, 255, 140))
    return Image.alpha_composite(im, o).convert("RGB")


def _font(n):
    try:
        return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", n)
    except Exception:
        return ImageFont.load_default()


def sheets():
    tm = {s["shot"]: s for s in sc.timing()["shots"]}
    ks = [k_ for k_ in keys() if os.path.exists(os.path.join(CACHE, k_[3] + ".png"))]
    f13, f15 = _font(13), _font(15)
    for a in range(1, 8):                                       # the review board, per act, under the app
        row = [k_ for k_ in ks if k_[0] == a]
        if not row:
            continue
        cols, tw, th = 4, 270, 480
        nr = (len(row) + cols - 1) // cols
        S = Image.new("RGB", (30 + cols * (tw + 30), 80 + nr * (th + 110)), (246, 244, 238)); d = ImageDraw.Draw(S)
        d.text((30, 26), "APPROVED. · board v2 · act %d · each frame at 270 under the app mock (G3)" % a, fill=(20, 20, 20), font=f15)
        for i, (_, sid, one, lab) in enumerate(row):
            x, y = 30 + (i % cols) * (tw + 30), 70 + (i // cols) * (th + 110)
            im = app(Image.open(os.path.join(CACHE, lab + ".png")).convert("RGB")).resize((tw, th))
            S.paste(im, (x, y))
            t = tm[sid]
            d.text((x, y + th + 6), "%s · %.1f-%.1f s" % (lab, t["start"], t["start"] + t["len"]), fill=(20, 20, 20), font=f13)
            if t["line"]:
                for j, ln in enumerate(textwrap.wrap(t["line"].replace("**", ""), 40)[:3]):
                    d.text((x, y + th + 26 + j * 16), ln, fill=(40, 60, 140), font=f13)
        S.save(os.path.join(EP, "rv_board_act%d_v2.png" % a)); print("wrote rv_board_act%d_v2.png" % a)
    os.makedirs(COLD, exist_ok=True)                           # the cold sheets: numbers and times only
    half = (len(ks) + 1) // 2
    for n, part in enumerate((ks[:half], ks[half:])):
        cols, tw, th = 6, 400, 711
        nr = (len(part) + cols - 1) // cols
        S = Image.new("RGB", (cols * (tw + 12) + 12, nr * (th + 34) + 12), (255, 255, 255)); d = ImageDraw.Draw(S)
        for i, (_, sid, one, lab) in enumerate(part):
            num = ks.index((_, sid, one, lab)) + 1
            x, y = 12 + (i % cols) * (tw + 12), 12 + (i // cols) * (th + 34)
            S.paste(Image.open(os.path.join(CACHE, lab + ".png")).convert("RGB").resize((tw, th)), (x, y + 22))
            d.text((x, y + 2), "%d   0:%04.1f" % (num, tm[sid]["start"]), fill=(0, 0, 0), font=f15)
        S.save(os.path.join(COLD, "sheet_%d.png" % (n + 1)))
    cols, tw, th = 10, 270, 480
    nr = (len(ks) + cols - 1) // cols
    S = Image.new("RGB", (cols * (tw + 8) + 8, nr * (th + 28) + 8), (255, 255, 255)); d = ImageDraw.Draw(S)
    for i, (_, sid, one, lab) in enumerate(ks):
        x, y = 8 + (i % cols) * (tw + 8), 8 + (i // cols) * (th + 28)
        S.paste(Image.open(os.path.join(CACHE, lab + ".png")).convert("RGB").resize((tw, th)), (x, y + 20))
        d.text((x, y + 2), str(i + 1), fill=(0, 0, 0), font=f13)
    S.save(os.path.join(COLD, "phone.png")); print("wrote the cold sheets (%d frames)" % len(ks))


if __name__ == "__main__":
    if sys.argv[1] == "frames":
        f = frames([int(a) for a in sys.argv[2:]])
        for lab, m in f:
            print("FAIL %-6s %s" % (lab, m))
        sys.exit(1 if f else 0)
    sheets()
