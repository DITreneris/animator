"""One Star v32: Pam's hands at rest, Gemini's own pixels (21 Dec; Tomas: "pam irgi turi rankas paprastas be manikiuro,
ieskok gemini buvo sukurtos").

Source: the canon's pose library, cell P-D1 "rest at the sides" (DITreneris/uptimez
the-blueprint/rough_work/pic_hands/pam_gemini/library_v1/pam_library_D_basic.png, docs/cast-pose-library-v1.md): short
plain unpainted nails, no rings. A D cell is painted on Pam's own rig (pic_hands/sheet_cast.py: pam_mf.pam, arms
(-8, 0, 8, 0) = pose "stand", s 2.05, the cell 512, feet at the cell's foot + 170), so it lines up with the rig: the
cut-out is what the paint has that the same cell drawn WITHOUT the rig's hands has not (ctm_big_hands' method).
In a film Pam ("stand") draws without hands and the cut-out is painted in her own coordinates (x, feet, s).

  python3 os32_pam_hands.py   ->  ../customer-success/gemini32/pam_rest_cut.png + pam_rest_check.png (4x)
"""
import os
import sys
import cairo
import numpy as np
from PIL import Image
from scipy import ndimage

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.environ.get("PAM_D", "/home/claude/uptimez/the-blueprint/rough_work/pic_hands/pam_gemini/library_v1/"
                     "pam_library_D_basic.png")
OUT = os.path.join(HERE, "..", "customer-success", "gemini32")
CUT = os.path.join(OUT, "pam_rest_cut.png")
CELL, S, DROP = 512, 2.05, 170            # sheet_cast.py's SET["pam"]
X0, FEET0 = CELL / 2, CELL + DROP          # the rig's x and feet inside cell 1
BOXES = [(40, 330, 175, 512), (337, 330, 472, 512)]   # round each hanging hand (the cell's lower corners)


def _cell(hands):
    import kit
    import pam_mf
    import bld_staging as ST
    import ctm_big_hands as BH
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, CELL, CELL); c = cairo.Context(s)
    c.set_source_rgb(0.80, 0.82, 0.86); c.paint()
    k = kit.Ctx(c, 0)
    if hands:
        ST._canon_draw(lambda: pam_mf.pam(k, X0, FEET0, S, pose="stand"))
    else:
        with BH.no_hands():
            ST._canon_draw(lambda: pam_mf.pam(k, X0, FEET0, S, pose="stand"))
    s.flush()
    return np.ndarray((CELL, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :CELL, :3][..., ::-1].copy()


def make():
    os.makedirs(OUT, exist_ok=True)
    sheet = Image.open(SRC).convert("RGB")
    sheet = sheet.resize((CELL * 4, CELL * 4), Image.LANCZOS)
    gem = np.asarray(sheet.crop((0, 0, CELL, CELL))).astype(np.float32)
    base = _cell(False).astype(np.int16)
    full = _cell(True).astype(np.int16)
    bg = np.abs(gem - full).max(axis=2) < 24                       # tone match on what both share
    for ch in range(3):
        gs, ws = gem[..., ch][bg], full[..., ch][bg].astype(np.float32)
        a_ = ws.std() / max(1e-3, gs.std()); b_ = ws.mean() - a_ * gs.mean()
        gem[..., ch] = np.clip(a_ * gem[..., ch] + b_, 0, 255)
    d = np.abs(gem.astype(np.int16) - base).max(axis=2)
    box = np.zeros((CELL, CELL), bool)
    for x0, y0, x1, y1 in BOXES:
        box[y0:y1, x0:x1] = True
    m = ndimage.binary_opening((d > 34) & box, iterations=1)
    lab, n = ndimage.label(m)
    sizes = ndimage.sum(m, lab, range(1, n + 1))
    m = np.isin(lab, [i + 1 for i, s_ in enumerate(sizes) if s_ > 250])
    m = ndimage.binary_fill_holes(ndimage.binary_closing(m, iterations=3))
    g = gem.astype(np.int16)                                       # only the hand: its skin and the ink round it, not
    skin = (g[..., 0] > 215) & (g[..., 1] > 175) & (g[..., 2] > 120) & (g[..., 0] - g[..., 2] > 50)   # the strips of
    skin = ndimage.binary_opening(skin & box, iterations=2)       # Gemini's sleeve edge beside the rig's sleeve
    m &= ndimage.binary_dilation(ndimage.binary_fill_holes(skin), iterations=5)
    m = ndimage.binary_dilation(m, iterations=1)
    al = ndimage.gaussian_filter(m.astype(np.float32), 0.7)
    rgba = np.dstack([gem.astype(np.uint8), (np.clip(al, 0, 1) * 255).astype(np.uint8)])
    Image.fromarray(rgba, "RGBA").save(CUT)
    return CUT, base, gem.astype(np.uint8), m


_SURF = {}


def _surface():
    if "s" not in _SURF:
        a = np.asarray(Image.open(CUT).convert("RGBA")).astype(np.float32)
        pre = a.copy(); pre[..., :3] *= a[..., 3:4] / 255.0
        bgra = np.dstack([pre[..., 2], pre[..., 1], pre[..., 0], a[..., 3]]).astype(np.uint8)
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, CELL, CELL)
        np.ndarray((CELL, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :CELL] = bgra
        s.mark_dirty(); _SURF["s"] = s
    return _SURF["s"]


def paste(k, x, feet, s):
    """Pam's Gemini rest hands in her own coordinates (draw her "stand" without hands first)"""
    c = k.c
    c.save()
    c.translate(x, feet); c.scale(s / S, s / S); c.translate(-X0, -FEET0)
    c.set_source_surface(_surface(), 0, 0); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint()
    c.restore()


if __name__ == "__main__":
    import canon_enforce
    canon_enforce.setup(edition="2026-12-13")
    p, base, gem, m = make()
    # the check at 4x: Gemini's cell, the handless rig, the rig + the cut-out
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, CELL, CELL)
    arr = np.ndarray((CELL, s.get_stride() // 4, 4), np.uint8, s.get_data())
    arr[:, :CELL, :3] = base[..., ::-1].astype(np.uint8); s.mark_dirty()
    import kit
    paste(kit.Ctx(cairo.Context(s), 0), X0, FEET0, S); s.flush()
    comp = arr[:, :CELL, :3][..., ::-1].copy()
    crop = lambda a: Image.fromarray(a).crop((20, 300, 492, 512)).resize((472 * 2, 212 * 2), Image.LANCZOS)
    sheet = Image.new("RGB", (944, 212 * 2 * 3 + 20), "white")
    for i, a in enumerate([gem, base.astype(np.uint8), comp]):
        sheet.paste(crop(a), (0, i * (424 + 10)))
    q = os.path.join(OUT, "pam_rest_check.png"); sheet.save(q)
    print(p, q, "mask px", int(m.sum()))
