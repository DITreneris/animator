"""My AI Made Me Rich v5: MY AI's bling, a film-local layer (grill 13 Dec, pick 3A).

Drawn OVER `myai()` with the robot's own transform (translate to the feet, rotate, lift by 280 s + the step bob, scale), so the
shared rig `perfect-date/characters/myai.py` stays untouched. Pass the same arguments the myai() call got.

  shades   gold round frames, dark lenses over its eyes (x +-36, y -8 on the face screen); shots 6-11 on it, then in Eva's hand
  chain    a gold link chain over its neck (the NECK pivot at 0, 85), resting on its shoulders
  bracelet a gold band on its RIGHT (screen-right, q=+1) wrist; shots 6-14, not in frame 0: that is the loop's sign
"""
import math, cairo
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'perfect-date', 'characters')); sys.path.insert(0, os.path.join(HERE, '..', '..', 'every-failure'))
import myai as AI
from frame0 import INK, hx, ell, fs, rr

GOLD, GOLD_D, GOLD_L, LENS = hx('f5c242'), hx('c8901c'), hx('ffe7a0'), hx('1c2233')


def _frame(c, x, gy, s, rot, walk, bob):
    lift = abs(math.sin(walk)) * 8 * s if walk is not None else 0
    c.translate(x, gy); c.rotate(rot); c.translate(0, -280 * s - bob - lift); c.scale(s, s)


def shades_local(c, k=1.0):
    """The shades in the robot's head units, centred on the eyes' line (0, -8). Also used alone (Eva's hand) with k."""
    c.save(); c.scale(k, k)
    c.move_to(-14, -14); c.curve_to(-6, -22, 6, -22, 14, -14); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke_preserve()
    c.set_source_rgb(*GOLD); c.set_line_width(6); c.stroke()                                    # the bridge
    for q in (-1, 1):
        c.move_to(q * 60, -16); c.line_to(q * 96, -22); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke_preserve()
        c.set_source_rgb(*GOLD); c.set_line_width(6); c.stroke()                                # the arms, to the ear modules
        ell(c, q * 38, -8, 32, 28); c.set_source_rgb(*LENS); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(13); c.stroke_preserve(); c.set_source_rgb(*GOLD); c.set_line_width(7); c.stroke()
        c.move_to(q * 38 - 16, -20); c.line_to(q * 38 - 4, -30); c.set_source_rgba(1, 1, 1, .55); c.set_line_width(5); c.stroke()   # a glint
    c.restore()


def chain_local(c):
    """A gold link chain over the neck, resting on the body's top (the body starts at y 85)."""
    pts = [(-62 + i * 12.4, 92 + 30 * math.sin(math.pi * i / 10)) for i in range(11)]            # G2 audit: 50 % thicker, chunky links
    for i, (px, py) in enumerate(pts):
        c.save(); c.translate(px, py); c.rotate(.7 if i % 2 else -.7)
        ell(c, 0, 0, 11, 8); c.set_source_rgb(*GOLD); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3.4); c.stroke()
        ell(c, 0, 0, 4, 2.4); c.set_source_rgb(*GOLD_D); c.fill(); c.restore()


def bracelet_local(c, pose, q=1):
    """A gold band across the forearm just before the hand (hand radius 21)."""
    (sx, sy), (ex, ey), (hx_, hy), t2 = AI.arm_points(q, pose)
    dx, dy = hx_ - ex, hy - ey; n = math.hypot(dx, dy) or 1; ux, uy = dx / n, dy / n
    wx, wy = hx_ - ux * (AI.HAND_R + 6), hy - uy * (AI.HAND_R + 6)
    c.save(); c.translate(wx, wy); c.rotate(math.atan2(uy, ux))
    rr(c, -9, -20, 18, 40, 7); c.set_source_rgb(*GOLD); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3.4); c.stroke()   # G2 audit: chunkier
    for k in (-10, 0, 10): c.move_to(-9, k); c.line_to(9, k); c.set_source_rgb(*GOLD_D); c.set_line_width(2); c.stroke()
    c.move_to(-4, -15); c.line_to(-4, 15); c.set_source_rgb(*GOLD_L); c.set_line_width(2); c.stroke(); c.restore()


def bling(c, x, gy, s, arms=('down', 'down'), rot=0, walk=None, bob=0, tilt=0, shades=True, chain=True, bracelet=True):
    """Over a myai() drawn with the same x, gy, s, arms, rot, walk, bob, tilt."""
    c.save(); _frame(c, x, gy, s, rot, walk, bob)
    if chain: chain_local(c)
    if bracelet and arms[1] is not None: bracelet_local(c, arms[1], 1)
    if shades:
        c.save(); c.translate(*AI.NECK); c.rotate(math.radians(tilt)); c.translate(-AI.NECK[0], -AI.NECK[1]); shades_local(c); c.restore()
    c.restore()
