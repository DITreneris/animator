"""E09: the hall's TV drawn apart from the room, then set into the clean hall (hall_clean.png). tv(pic, how) -> 1080x1920 picture.
wall: straight, flat on the wall, clear of the door, its cable goes to a socket. stand: on a wheeled stand on the floor, nothing hangs."""
import where as WH
import cv2, numpy as np, cairo
W, H = 1080, 1920; INK, BODY = (.11, .09, .10), (.15, .15, .17)
def rr(x, a, b, w, h, r):
    x.new_path(); [x.arc(cx, cy, r, s * np.pi / 2, (s + 1) * np.pi / 2) for cx, cy, s in ((a + w - r, b + h - r, 0), (a + r, b + h - r, 1), (a + r, b + r, 2), (a + w - r, b + r, 3))]; x.close_path()
def paint(x, col, lw=6): x.set_source_rgb(*col); x.fill_preserve(); x.set_source_rgb(*INK); x.set_line_width(lw); x.stroke()
def tv(pic, how="wall", room=(WH.E + "hall_clean.png")):
    o = cv2.imread(room); bx, by, bw, bh = {"wall": (196, 206, 764, 446), "shelf": (196, 196, 764, 440), "pole": (196, 178, 764, 438), "stand": (168, 224, 744, 436)}[how]; e = 13 if how == "pole" else 18; sx, sy, sw, sh = bx + e, by + e, bw - 2 * e, bh - 2 * e - 10
    m = np.zeros((H, W), np.float32); d = (10, 14) if how in ("wall", "shelf") else (26, 30); cv2.rectangle(m, (bx + d[0], by + d[1]), (bx + bw + d[0], by + bh + d[1]), 1, -1); m = cv2.GaussianBlur(m, (0, 0), 7 if how == "wall" else 16)[..., None] * {"wall": .30, "pole": .08}.get(how, .16); o = np.uint8(o * (1 - m))
    z = np.zeros((H, W, 4), np.uint8); x = cairo.Context(cairo.ImageSurface.create_for_data(z, cairo.FORMAT_ARGB32, W, H)); x.set_line_join(1); x.set_line_cap(1)
    if how == "wall":
        cx = bx + bw - 120
        for c, l in ((INK, 13), (BODY, 6)): x.move_to(cx, by + bh - 4); x.curve_to(cx, by + bh + 60, cx + 34, by + bh + 40, cx + 34, by + bh + 112); x.set_source_rgb(*c); x.set_line_width(l); x.stroke()
        rr(x, cx + 8, by + bh + 98, 52, 66, 8); paint(x, (.96, .94, .88), 5)
        for yy in (122, 142): x.arc(cx + 34, by + bh + yy, 4.5, 0, 7); x.set_source_rgb(*INK); x.fill()
    elif how == "shelf":          # it stands on a shelf; two steel angles carry the shelf
        for cx in (bx + 150, bx + bw - 150):
            x.new_path(); x.move_to(cx - 13, by + bh + 30); x.line_to(cx + 13, by + bh + 30); x.line_to(cx + 13, by + bh + 128); x.line_to(cx - 13, by + bh + 128); x.close_path(); paint(x, (.52, .54, .58), 5)
            for yy in (64, 108): x.new_path(); x.arc(cx, by + bh + yy, 4.5, 0, 7); x.set_source_rgb(*INK); x.fill()
        rr(x, bx - 26, by + bh + 8, bw + 52, 28, 5); paint(x, (.55, .33, .18), 6)
        for cx in (bx + 190, bx + bw - 190): rr(x, cx - 46, by + bh - 6, 92, 16, 5); paint(x, BODY, 5)
    elif how == "pole":          # one thick pole from the ceiling, a plate behind the set
        cx = bx + bw / 2; met, dk = (.50, .52, .57), (.30, .31, .35); rr(x, cx - 18, 78, 36, by - 78 - 22, 2); paint(x, met, 6); x.new_path(); x.move_to(cx - 7, 90); x.line_to(cx - 7, by - 34); x.set_source_rgb(.66, .68, .73); x.set_line_width(4); x.stroke()
        rr(x, cx - 26, 82, 52, 15, 4); paint(x, dk, 5)
        rr(x, cx - 70, 58, 140, 26, 5); paint(x, met, 6)          # the plate on the edge of the ceiling, two screws
        for dx in (-50, 50): x.new_path(); x.arc(cx + dx, 71, 6, 0, 7); paint(x, (.78, .80, .84), 3); x.new_path(); x.move_to(cx + dx - 3.5, 74); x.line_to(cx + dx + 3.5, 68); x.set_line_width(2.5); x.stroke()
        rr(x, cx - 44, by - 12, 88, 50, 8); paint(x, dk, 6); x.new_path(); x.arc(cx, by - 20, 19, 0, 7); paint(x, met, 6); x.new_path(); x.arc(cx, by - 20, 6, 0, 7); x.set_source_rgb(*INK); x.fill()          # the hinge, half behind the set
    else:
        cx = bx + bw / 2; fl = 1612
        for dx in (-34, 34): rr(x, cx + dx - 11, by + bh - 20, 22, fl - by - bh, 4); paint(x, (.34, .35, .39), 5)
        rr(x, cx - 200, fl - 30, 400, 26, 10); paint(x, (.28, .29, .33), 5)
        for dx in (-176, 176): x.new_path(); x.arc(cx + dx, fl + 10, 17, 0, 7); paint(x, BODY, 5)
        rr(x, cx - 92, by + bh + 250, 184, 20, 6); paint(x, (.28, .29, .33), 5)
    rr(x, bx, by, bw, bh, 16); paint(x, BODY, 7); rr(x, sx - 3, sy - 3, sw + 6, sh + 6, 5); x.set_source_rgb(*INK); x.fill(); x.arc(bx + bw - 34, by + bh - 11, 5, 0, 7); x.set_source_rgb(.25, .85, .35); x.fill()
    a = z[..., 3:] / 255.; o = np.uint8(np.clip(o * (1 - a) + z[..., :3], 0, 255)); th, tw = pic.shape[:2]; cw = int(tw * .62); ch = int(cw * sh / sw); p = cv2.resize(pic[150:150 + ch, (tw - cw) // 2:(tw + cw) // 2], (sw, sh), interpolation=cv2.INTER_AREA).astype(np.float32)
    g = np.zeros((sh, sw), np.float32); cv2.fillPoly(g, [np.int32([(0, 0), (sw * .30, 0), (sw * .12, sh), (0, sh)])], 1); p = p + 6 * cv2.GaussianBlur(g, (0, 0), 1)[..., None]; o[sy:sy + sh, sx:sx + sw] = np.uint8(np.clip(p, 0, 255)); return o
SCR = (209, 191, 947, 593)
def on_hall(pic, room=(WH.E + "hall_v3.png")):
    """Tomas's polished hall (Gemini, 1 Jan, registered to our scene): a picture goes on its own screen"""
    o = cv2.imread(room).astype(np.float32); x0, y0, x1, y1 = SCR; sw, sh = x1 - x0, y1 - y0; q = o[y0:y1, x0:x1]; m = cv2.GaussianBlur(np.float32(np.abs(q - (57, 43, 37)).max(2) < 16), (0, 0), .8); m = np.where((np.mgrid[0:sh, 0:sw][0] > 8) & (np.mgrid[0:sh, 0:sw][0] < sh - 8) & (np.mgrid[0:sh, 0:sw][1] > 8) & (np.mgrid[0:sh, 0:sw][1] < sw - 8), 1, m)[..., None]
    th, tw = pic.shape[:2]; cw = int(tw * .62); ch = int(cw * sh / sw); p = cv2.resize(pic[150:150 + ch, (tw - cw) // 2:(tw + cw) // 2], (sw, sh), interpolation=cv2.INTER_AREA).astype(np.float32); q[:] = q * (1 - m) + p * m; return np.uint8(np.clip(o, 0, 255))
