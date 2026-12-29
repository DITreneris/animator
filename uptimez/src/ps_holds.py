"""PICK A SIDE v9, two holds (Tomas, 28 Dec: "sofia pirstai laikantys kvietima yra nukirpti", "ar Pam laiko uz nugaros zaliuzes").
  Sofia  her library v3, hand 243 (whole: the thumb over the edge, the finger under it, the rest behind the paper). The invitation's
         lower right corner sits where 243's envelope had its corner, so nothing of the hand is cut.
  Pam    5.6: the blind held in front of her, both fists round its rail, her head over it (it hung behind her back)."""
import math
import os
import cv2
import numpy as np
import cairo
LIB = os.path.join(os.environ.get("UPTIMEZ_LIB", "/home/claude/uptimez/the-blueprint/rough_work/pic_hands"), "")
N = 4
AP, EDGE_AT, WW = (60, 186), (94, 163), 47.0                  # in 229: where the forearm comes into the palm, the page's edge under her four fingers, the wrist


def build(out):
    """Sofia's hand from her library v3, cell 229: a page held by its side edge, four whole fingers over its front, the thumb behind
    (pairs library, sofia_client H, cells 1-2: "both holding it, each hand on its own side"). The plaque goes, the wrist's stem goes."""
    a = cv2.imread(os.path.join(LIB, "sofia_gemini/library_v3/hands/cut/229.png"), -1); v = a[..., :3].astype(int); B, G, R = v[..., 0], v[..., 1], v[..., 2]
    skin = (B > 112) & (R > 205) & (G > 150) & (G < 212) & (a[..., 3] > 200); nail = (R > 150) & (G < 80) & (a[..., 3] > 200); sk = (skin | nail).astype(np.uint8); sk[:, 142:] = 0; sk[:112] = 0; sk[CUT_Y:] = 0
    n, lb, st, _ = cv2.connectedComponentsWithStats(sk); sk = np.isin(lb, [i for i in range(1, n) if st[i, 4] > 60]).astype(np.uint8)
    body = cv2.morphologyEx(sk, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))); m = cv2.dilate(body, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13)))
    up = lambda z, r: cv2.GaussianBlur(cv2.resize(z[:, ::-1].astype(np.float32), None, fx=N, fy=N, interpolation=cv2.INTER_CUBIC), (0, 0), r * N); edge = lambda z, g=5: np.clip((z - 0.5) * g + 0.5, 0, 1)[..., None]      # her page is on the screen's left of the hand; clean edges
    im = np.full((v.shape[0] * N, v.shape[1] * N, 3), (24, 30, 38), np.float32); s = edge(up(sk, 1.0)); im = im * (1 - s) + np.array([133, 171, 222]) * s; q = edge(up(nail & (sk > 0), 1.0)); im = im * (1 - q) + np.array([38, 30, 214]) * q
    cv2.imwrite(os.path.join(out, "s_card.png"), np.dstack([im, edge(up(m, 1.0), 6) * 255]).clip(0, 255).astype(np.uint8))


CUT_Y, MIR = 214, 301
SKN = (222 / 255, 171 / 255, 133 / 255)


def card(k, PG, sp, draw_card, W, s, bend=0.0, tilt=-0.05, grip=0.10):
    """the invitation held by its right edge, `grip` of its height under the middle; the forearm (W) runs into the palm"""
    m, x, y, a, wd = W; c = k.c; inv = c.get_matrix(); inv.invert(); c.save(); c.set_matrix(m)
    px, py = c.user_to_device(x, y); ux, uy = c.user_to_device_distance(math.cos(a), math.sin(a)); wx, wy = c.user_to_device_distance(0, wd); c.restore()
    px, py = inv.transform_point(px, py); ux, uy = inv.transform_distance(ux, uy); L = math.hypot(ux, uy); ux, uy = ux / L, uy / L; w = math.hypot(*inv.transform_distance(wx, wy)); q = w / WW * SIZE[0]
    R = lambda p: (p[0] * math.cos(tilt) - p[1] * math.sin(tilt), p[0] * math.sin(tilt) + p[1] * math.cos(tilt))
    hx, hy = px + ux * 0.25 * w, py + uy * 0.25 * w; loc = lambda p: R((-(p[0] - AP[0]) * q, (p[1] - AP[1]) * q))
    if draw_card:
        e = loc(EDGE_AT); o = R((-26 * s, -72 * s * grip)); draw_card(hx + e[0] + o[0], hy + e[1] + o[1], s, tilt)
    c.save(); c.translate(hx, hy); c.rotate(tilt); c.scale(q / N, q / N); c.translate(-(MIR - AP[0]) * N, -AP[1] * N)
    c.set_source_surface(PG.png(os.path.join(PG.OUT, "s_card.png")), 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
    t = 2.4 * L; c.save(); c.set_line_cap(1); c.set_source_rgb(*SKN); c.set_line_width(max(1.0, w - t)); c.move_to(px - ux * 0.5 * w, py - uy * 0.5 * w); c.line_to(hx + ux * 0.12 * w, hy + uy * 0.12 * w); c.stroke(); c.set_line_cap(0); c.restore()


SIZE = [1.0]


PAM56 = dict(s=0.54 * 2.75, x=151, head=596, hand=(74, 84))  # size, where her head's middle stands, her fists off her neck (body units)


def fg_56(k):
    """5.6: the blind in front of her: rail at her chest, both fists over it, the slats down past the frame's foot"""
    import ps_scenes as ps, pm_ps as pm, hands_ps as hp
    s, x, hy, (hx, hd) = PAM56["s"], PAM56["x"], PAM56["head"], PAM56["hand"]; feet = hy - pm.PHY * s
    old = pm.P_POSES["rail"]; pm.P_POSES["rail"] = pm.pm.ik(-1, -hx, pm.PBT + hd) + pm.pm.ik(1, hx, pm.PBT + hd)
    pb = pm.pb; ey0 = pb._eyes; lk = ps.LOOK_56[0]                # "frozen" looked left whatever it was told: her eyes on Sofia
    pb._eyes = lambda k_, X, Y, dx, dy, *r: ey0(k_, X, Y, 6.0 * lk[0], 5.0 * lk[1], *r)
    try:
        o = pm.pam(k, x, feet, s, "rail", "frozen", ps.LOOK_56[0], late=False); a, b = o["hands"]
        pm.blind_rail(k, a, b, s, 300); hp.redraw_late(k)
    finally:
        pm.P_POSES["rail"] = old; pb._eyes = ey0
    return {"pam": (o["head"][0], o["head"][1], ps.R["pam"] * s)}


if __name__ == "__main__":
    import ps_gem_hands as PG
    build(PG.OUT)
