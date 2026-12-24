# Beat 6: put Dad's cash stack back on the table (Gag A: the stack stays and grows).
import cairocffi as cairo, numpy as np, cv2
b = cv2.imread('06_good_glass_picked.png')
H, W = b.shape[:2]
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
OUT = (0.16, 0.10, 0.10); LIGHT = (0.70, 0.78, 0.56); DARK = (0.45, 0.62, 0.44); BAND = (0.93, 0.86, 0.62)
x0, y_bot, w, depth, n, th = 445, 1386, 150, 26, 5, 11   # stack front edge on the table line
for i in range(n):
    y = y_bot - i * th
    # top face of each bill (parallelogram going back), front edge as a thin slab
    c.move_to(x0, y - th); c.line_to(x0 + w, y - th); c.line_to(x0 + w + 18, y - th - depth); c.line_to(x0 + 18, y - th - depth); c.close_path()
    c.set_source_rgb(*LIGHT); c.fill_preserve(); c.set_source_rgb(*OUT); c.set_line_width(3.5); c.stroke()
    c.rectangle(x0, y - th, w, th); c.set_source_rgb(*DARK); c.fill_preserve(); c.set_source_rgb(*OUT); c.stroke()
# paper band round the stack
yt = y_bot - n * th
c.rectangle(x0 + w * 0.42, yt, 26, n * th); c.set_source_rgb(*BAND); c.fill_preserve(); c.set_source_rgb(*OUT); c.stroke()
c.move_to(x0 + w * 0.42 + 18, yt); c.line_to(x0 + w * 0.42 + 26 + 18, yt - depth); c.line_to(x0 + w * 0.42 + 26 + 18 - 26, yt - depth); c.close_path()
c.set_source_rgb(*BAND); c.fill_preserve(); c.set_source_rgb(*OUT); c.stroke()
a = np.frombuffer(surf.get_data(), np.uint8).reshape(H, W, 4)
al = a[..., 3:4].astype(np.float32) / 255
rgb = a[..., :3].astype(np.float32)  # premultiplied BGRA
out = (b * (1 - al) + rgb).clip(0, 255).astype(np.uint8)
cv2.imwrite('06_good_glass_picked.png', out)
cv2.imwrite('/tmp/b6s.png', out[1150:1420, 380:900])
