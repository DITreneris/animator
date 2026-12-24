"""The smile sparkle (✨), one reusable effect for the season: Dr. Otto's too-white smile, and every smile it passes to
(the "Word of Mouth" relay). Drawn in code, so it can be timed: a four-point star with a small twin, ink outlined.

    import sparkle
    img = sparkle.draw(img, x, y, size, t)        # BGR uint8, any size; t in 0..1 over its life (pop, hold, fade)
    sparkle.strip(path)                           # a 12-frame strip of one life, for review

t: 0-0.2 it pops up from nothing with an overshoot and a quarter turn; 0.2-0.75 it holds and twinkles; 0.75-1 it
shrinks away. size = the big star's radius in pixels (at 1080 wide: ~40 for a smile in a medium shot).
"""
import math
import cairo
import cv2
import numpy as np

GOLD = (1.0, 0.97, 0.78)
INK = (0.16, 0.12, 0.10)


def _star(c, x, y, r, rot, thin=0.22):
    c.new_path()
    for i in range(8):
        a = rot + i * math.pi / 4
        rr = r if i % 2 == 0 else r * thin
        px, py = x + rr * math.cos(a), y + rr * math.sin(a)
        (c.move_to if i == 0 else c.line_to)(px, py)
    c.close_path()


def _env(t):
    """scale and rotation over the life."""
    if t < 0.2:
        u = t / 0.2
        s = 1.25 * math.sin(u * math.pi / 2) - 0.25 * max(0.0, u - 0.7) / 0.3   # overshoot to 1.25, settle to 1
        return max(0.0, s), (1 - u) * math.pi / 4
    if t < 0.75:
        return 1.0 + 0.08 * math.sin((t - 0.2) / 0.55 * 4 * math.pi), 0.0
    u = (t - 0.75) / 0.25
    return max(0.0, 1 - u) ** 1.5, u * math.pi / 6


def draw(img, x, y, size, t=0.5):
    s, rot = _env(t)
    if s <= 0.01:
        return img
    H, W = img.shape[:2]
    bgra = cv2.cvtColor(img, cv2.COLOR_BGR2BGRA)
    surf = cairo.ImageSurface.create_for_data(bgra, cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    r = size * s
    g = cairo.RadialGradient(x, y, 0, x, y, r * 1.6)                     # a soft glow behind
    g.add_color_stop_rgba(0, 1, 1, 0.9, 0.55 * s); g.add_color_stop_rgba(1, 1, 1, 0.9, 0)
    c.set_source(g); c.arc(x, y, r * 1.6, 0, 2 * math.pi); c.fill()
    for (dx, dy, k) in ((0, 0, 1.0), (0.85, -0.75, 0.42)):               # the star and its small twin
        _star(c, x + dx * size * s, y + dy * size * s, r * k, rot + (0.3 if k < 1 else 0))
        c.set_source_rgb(*GOLD); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(max(1.2, r * 0.07)); c.set_line_join(1); c.stroke()
        _star(c, x + dx * size * s, y + dy * size * s, r * k * 0.45, rot, 0.3)
        c.set_source_rgb(1, 1, 1); c.fill()
    surf.flush()
    return cv2.cvtColor(bgra, cv2.COLOR_BGRA2BGR)


def strip(path, n=12):
    tiles = []
    for i in range(n):
        t = i / (n - 1)
        tile = np.full((160, 160, 3), (205, 225, 215), np.uint8)
        tile = draw(tile, 80, 85, 45, t)
        cv2.putText(tile, f"{t:.2f}", (6, 152), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (40, 40, 40), 1)
        tiles.append(tile)
    cv2.imwrite(path, np.hstack(tiles))


if __name__ == "__main__":
    strip("/tmp/sparkle_strip.png")
