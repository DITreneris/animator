"""Colour match for a Gemini face pasted on our frame (E01, 21 Dec: Ruby's real smile came back paler, pinker and with
lighter lips than KEY3). Opt-in, used by the scripts that paste a Gemini face:
  skin(gem, ref, gem_box, ref_box)  -> gem with its skin moved to ref's skin (LAB mean and spread, skin pixels only)
  lips(gem, ref, gem_box, ref_box)  -> gem with its lips moved to ref's lip colour (the tongue and teeth left alone)
Boxes are (x0, y0, x1, y1) in px on 1080x1920 frames. Blush is not skin by the mask (a > skin + 12), so it stays."""
import numpy as np
import cv2


def _lab(img):
    return cv2.cvtColor(img, cv2.COLOR_BGR2LAB).astype(np.float32)


def _skin_mask(lab):
    L, a, b = lab[..., 0], lab[..., 1], lab[..., 2]
    m = (L > 150) & (L < 235) & (a > 135) & (a < 160) & (b > 140) & (b < 175)
    return m


def skin(gem, ref, gem_box, ref_box):
    gx0, gy0, gx1, gy1 = gem_box; rx0, ry0, rx1, ry1 = ref_box
    gl, rl = _lab(gem[gy0:gy1, gx0:gx1]), _lab(ref[ry0:ry1, rx0:rx1])
    gm, rm = _skin_mask(gl), _skin_mask(rl)
    out = gem.copy()
    gl2 = gl.copy()
    for ch in range(3):
        gs, rs = gl[..., ch][gm], rl[..., ch][rm]
        k = rs.std() / max(gs.std(), 1e-3)
        k = min(max(k, 0.7), 1.3)
        gl2[..., ch][gm] = (gs - gs.mean()) * k + rs.mean()
    soft = cv2.GaussianBlur(gm.astype(np.float32), (5, 5), 0)[..., None]
    lab = gl * (1 - soft) + gl2 * soft
    out[gy0:gy1, gx0:gx1] = cv2.cvtColor(np.clip(lab, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR)
    return out


def _lip_mask(lab):
    L, a = lab[..., 0], lab[..., 1]
    return (a > 160) & (L > 50) & (L < 150)          # deep red; the tongue (lighter pink) and teeth fall outside


def lips(gem, ref, gem_box, ref_box, keep=()):
    """keep: ellipses ((cx, cy), (ax, ay)) in frame px left as Gemini drew them (the tongue)."""
    gx0, gy0, gx1, gy1 = gem_box; rx0, ry0, rx1, ry1 = ref_box
    gl, rl = _lab(gem[gy0:gy1, gx0:gx1]), _lab(ref[ry0:ry1, rx0:rx1])
    gm, rm = _lip_mask(gl), _lip_mask(rl)
    for (cx, cy), (ax, ay) in keep:
        e = np.zeros(gm.shape, np.uint8); cv2.ellipse(e, (cx - gx0, cy - gy0), (ax, ay), 0, 0, 360, 1, -1)
        gm &= e == 0
    out = gem.copy()
    gl2 = gl.copy()
    for ch in range(3):
        gs, rs = gl[..., ch][gm], rl[..., ch][rm]
        gl2[..., ch][gm] = gs - gs.mean() + rs.mean()
    soft = cv2.GaussianBlur(gm.astype(np.float32), (3, 3), 0)[..., None]
    lab = gl * (1 - soft) + gl2 * soft
    out[gy0:gy1, gx0:gx1] = cv2.cvtColor(np.clip(lab, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR)
    return out
