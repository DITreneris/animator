"""Reusable gag v2: the pink fob is pressed, the company car answers like an eager little dog: a double bounce.
v2 (2 Jan, outside review 8.3/10): the body drops 20 px on flash 1, rebounds 8 px over its rest, a smaller sharper
dip of 11 px on flash 2; the wheels and their centres never move, the shadow darkens on impact; flat graphic rays,
a bigger white lamp, the glow cut by two thirds; the inactive head lamp a little darker; the stand-in car's seats plum
(the cream seats read as two headless passengers) and its pink matched to the fob.
  blink_frame(plate, body, still, lamps, f)   30 fps; still = wheels + shadow (never move), body = everything else
Stand-in: location-code's curb car (a PROPOSAL); Pity's approved car gets the same function with its own lamp points.
Sound (synth stand-ins, named as such): click f3, BEEP f6, bip f14 (shorter, higher), a soft rubber puk on each settle.
  python3 car_blink_v2.py <out dir>
"""
import os as _os
def _repo(p):
    """a path from the repository root (works from any checkout of DITreneris/animator)"""
    d = _os.path.dirname(_os.path.abspath(__file__))
    while not _os.path.isdir(_os.path.join(d, "uptimez")) and d != "/":
        d = _os.path.dirname(d)
    full = _os.path.join(d, p)
    if not _os.path.exists(full):                 # a sparse checkout: read the file from git instead
        import subprocess, tempfile
        data = subprocess.run(["git", "-C", d, "show", "HEAD:" + p], capture_output=True, check=True).stdout
        full = _os.path.join(tempfile.gettempdir(), p.replace("/", "_"))
        open(full, "wb").write(data)
    return full

import math, os, sys, wave
import numpy as np, cairo
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fob_sheet_v2 as F

T = None  # inputs come from the location-code curb layers (see _repo)
PINK = (0.96, 0.36, 0.64)
PLUM, PLUM_D = (0.40, 0.16, 0.30), (0.30, 0.10, 0.22)
HUBS, TYRE_R = [(227, 1309), (827, 1309)], 104
LAMPS = [(948, 1190, 30, "head"), (80, 1200, 24, "tail")]
DY = {6: 14, 7: 20, 8: 18, 9: -2, 10: -8, 11: -4, 14: 8, 15: 11, 16: 6, 17: -2, 18: -4, 19: -1}
FLASH = {6: 1.0, 7: 1.0, 8: .55, 14: 1.0, 15: 1.0, 16: .55}
LED = set(range(3, 9)) | set(range(13, 17))
N = 24


def car_layers():
    a = np.array(Image.open(_repo("uptimez/season-2/location-code/layers/curb/01_car.png"))).astype(float)
    r, g, b, al = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    body = (al > 10) & (r > g + 60) & (r > b + 50) & ~((r > 250) & (g > 95))
    for i in range(3):                                                  # pink, no lighter than the fob's pink
        a[..., i] = np.where(body, np.clip(PINK[i] * 255 * np.minimum(r / 180.0, 1.0), 0, 255), a[..., i])
    seat_l = (al > 200) & (abs(r - 244) < 14) & (abs(g - 208) < 14) & (abs(b - 166) < 14)
    seat_d = (al > 200) & (abs(r - 188) < 14) & (abs(g - 132) < 14) & (abs(b - 98) < 14)
    for m, col in ((seat_l, PLUM), (seat_d, PLUM_D)):
        for i in range(3):
            a[..., i] = np.where(m, col[i] * 255, a[..., i])
    lamp = (al > 200) & (r > 250) & (g > 215) & (b > 130) & (b < 175)    # the head lamp off: a shade darker
    for i, k in enumerate((0.93, 0.88, 0.80)):
        a[..., i] = np.where(lamp, a[..., i] * k, a[..., i])
    H, W = al.shape
    yy, xx = np.mgrid[0:H, 0:W]
    wt = np.zeros((H, W))                                              # wheel weight, feathered 2 px at the rim
    for hx, hy in HUBS:
        d = np.sqrt((xx - hx) ** 2 + (yy - hy) ** 2)
        wt = np.maximum(wt, np.clip((TYRE_R - d) / 2.0 + .5, 0, 1))
    tyre_px = (r < 60) & (g < 50) & (al > 200)                         # keep only the tyre's own dark ink in the rim band
    wt = np.where((wt < 1) & ~tyre_px, 0, wt)
    shadow = (al > 0) & (al < 200) & (r < 40)
    wt = np.maximum(wt, shadow.astype(float))
    car = a.astype(np.uint8)
    body_a, still_a = car.copy(), car.copy()
    body_a[..., 3] = (car[..., 3] * (1 - wt)).astype(np.uint8)
    still_a[..., 3] = (car[..., 3] * wt).astype(np.uint8)
    return Image.fromarray(body_a, "RGBA"), Image.fromarray(still_a, "RGBA"), Image.fromarray(shadow.astype(np.uint8) * 255)


def flash_layer(size, lamps, k, dy):
    s, c = F.canvas(*size)
    for x, y, r, kind in lamps:
        y += dy
        col = (1.0, 0.97, 0.80) if kind == "head" else (1.0, 0.62, 0.18)
        g = cairo.RadialGradient(x, y, 0, x, y, r * 1.6)                 # a small soft glow only
        g.add_color_stop_rgba(0, col[0], col[1], col[2], .45 * k); g.add_color_stop_rgba(1, col[0], col[1], col[2], 0)
        c.set_source(g); c.new_path(); c.arc(x, y, r * 1.6, 0, 2 * math.pi); c.fill()
        c.new_path(); c.arc(x, y, r * .96, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, k); c.fill()   # the lit lamp
        side = 1 if kind == "head" else -1
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for ang in (-0.6, 0.0, 0.6):                                      # three flat graphic rays
            x0, y0 = x + side * (r * 1.35) * math.cos(ang), y + (r * 1.35) * math.sin(ang)
            x1, y1 = x + side * (r * 1.35 + 40 * k) * math.cos(ang), y + (r * 1.35 + 40 * k) * math.sin(ang)
            c.set_source_rgba(0.13, 0.10, 0.12, k); c.set_line_width(13); c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
            c.set_source_rgba(col[0], col[1], col[2], k); c.set_line_width(8); c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
    a = np.ndarray((size[1], size[0], 4), np.uint8, s.get_data()).astype(float)
    al = a[..., 3:4]
    rgb = np.where(al > 0, a[..., :3] * 255.0 / np.maximum(al, 1), 0)   # cairo is premultiplied: undo it
    return Image.fromarray(np.concatenate([rgb[..., [2, 1, 0]], al], 2).clip(0, 255).astype(np.uint8), "RGBA")


def blink_frame(plate, body, still, shadow, f):
    dy, k = DY.get(f, 0), FLASH.get(f, 0.0)
    out = plate.copy()
    if dy > 0:                                                            # impact: the shadow darkens a little
        extra = Image.new("RGBA", out.size, (20, 12, 26, 0)); extra.putalpha(shadow.point(lambda v: int(v * .18 * dy / 20)))
        out = Image.alpha_composite(out, extra)
    out.alpha_composite(body, (0, dy))
    out.alpha_composite(still, (0, 0))                                    # the wheels never move, drawn over the body
    if k > 0:
        out = Image.alpha_composite(out, flash_layer(out.size, LAMPS, k, dy))
    return out


def sound(path, sr=48000, n=N):
    t = np.zeros(int(sr * (n / 30 + .3)))
    def put(t0, y):
        i = int(t0 * sr); t[i:i + len(y)] += y[:len(t) - i]
    def tone(f, d, a=.5):
        x = np.arange(int(sr * d)) / sr
        env = np.minimum(1, x / .004) * np.exp(-x / (d * .6))
        return a * env * np.sign(np.sin(2 * math.pi * f * x)) * .6 + a * env * np.sin(2 * math.pi * f * 2 * x) * .2
    click = np.random.default_rng(1).normal(0, 1, int(sr * .012)) * np.exp(-np.arange(int(sr * .012)) / (sr * .002)) * .35
    def puk(a=.5):
        x = np.arange(int(sr * .09)) / sr
        return a * np.sin(2 * math.pi * (140 - 600 * x) * x) * np.exp(-x / .025)
    put(3 / 30, click); put(6 / 30, tone(1750, .13)); put(14 / 30, tone(2450, .07, .45))
    put(9 / 30, puk(.55)); put(17 / 30, puk(.35))
    t = (t / max(1e-6, np.abs(t).max()) * .7 * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(t.tobytes())


def main(out):
    os.makedirs(out, exist_ok=True)
    plate = Image.open(_repo("uptimez/season-2/location-code/layers/curb/00_kerb.png")).convert("RGBA")
    body, still, shadow = car_layers()
    frames = [blink_frame(plate, body, still, shadow, f) for f in range(N)]
    frames[7].convert("RGB").save(os.path.join(out, "car_blink_v2_peak_1080.png"))
    pick = [0, 3, 5, 6, 7, 8, 10, 12, 14, 15, 18, 22]
    cw, ch = 540, 300
    W, H = 30 + 6 * (cw + 20), 120 + 2 * (ch + 140)
    sheet = Image.new("RGBA", (W, H), (245, 242, 235, 255))
    def text(img, x, y, t, size):
        d = cairo.ImageSurface.create_for_data(bytearray(img.tobytes("raw", "BGRA")), cairo.FORMAT_ARGB32, *img.size)
        F.label(cairo.Context(d), x, y, t, size); return F.to_pil(d)
    sheet = text(sheet, 30, 50, "CAR BLINK v2: press -> pause -> FLASH 1 with a 20 px drop -> 8 px rebound -> FLASH 2, 11 px dip -> still"
                 "  (30 fps; wheels never move; stand-in car)", 24)
    ref = frames[0].crop((0, 900, 1080, 1500)).resize((cw, ch))
    for i, f in enumerate(pick):
        x, y = 30 + (i % 6) * (cw + 20), 90 + (i // 6) * (ch + 140)
        sheet.alpha_composite(frames[f].crop((0, 900, 1080, 1500)).resize((cw, ch)), (x, y))
        fs, fc = F.canvas(110, 110, (0.96, 0.95, 0.92))
        F.fob(fc, 55, 15, 110 / 160, 0.0, led=1.0 if f in LED else 0.0, press=1.0 if f in LED else 0.0)
        sheet.alpha_composite(F.to_pil(fs), (x, y + ch + 5))
        sheet = text(sheet, x + 125, y + ch + 50, f"f{f:02d} {f / 30:.2f}s  body {DY.get(f, 0):+d}px"
                     + ("  FLASH" if FLASH.get(f, 0) >= 1 else ""), 22)
    sheet.convert("RGB").save(os.path.join(out, "car_blink_strip_v2.png"))
    sound(os.path.join(out, "car_blink_v2_synth.wav"))
    # proof: the wheels did not move (pixels inside the tyre discs identical in every frame)
    a0 = np.array(frames[0])
    H, W = a0.shape[:2]; yy, xx = np.mgrid[0:H, 0:W]
    disc = np.zeros((H, W), bool)
    for hx, hy in HUBS:
        disc |= (xx - hx) ** 2 + (yy - hy) ** 2 <= (TYRE_R - 25) ** 2
    worst = max(int(np.abs(np.array(fr)[disc].astype(int) - a0[disc].astype(int)).max()) for fr in frames)
    print("ok; wheel discs max change over all frames:", worst)


if __name__ == "__main__":
    main(os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else "/tmp/blink2")
