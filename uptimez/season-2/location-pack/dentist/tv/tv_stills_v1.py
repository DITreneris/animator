"""The pictures on Otto's ceiling TV (C4): Ruby's show. 16:9, 1080x608.
tv_ruby_mention: E05 (before Don is on the show) — Ruby R06 and the crawl UPTIMEZ: FIRST MENTION (E05 beat 8)."""
import os, cv2, numpy as np, cairo
H = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(H, "..", "..", "..", "characters", "ruby_library")


def band(img, text, y0):
    h, w = img.shape[:2]
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(s)
    c.rectangle(0, y0, w, h - y0); c.set_source_rgb(0.68, 0.06, 0.15); c.fill()
    c.rectangle(0, y0, w, 6); c.set_source_rgb(0.86, 0.72, 0.36); c.fill()
    c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(62); e = c.text_extents(text)
    c.move_to(w / 2 - e.width / 2 - e.x_bearing, y0 + (h - y0) / 2 + e.height / 2); c.set_source_rgb(1, 1, 1)
    c.show_text(text)
    a = np.ndarray((h, w, 4), np.uint8, s.get_data())
    al = a[..., 3:4] / 255.0
    return (a[..., :3] * 1.0 + img * (1 - al)).astype(np.uint8)   # cairo is premultiplied


r = cv2.imread(os.path.join(LIB, "ruby_R06.png"))
crop = r[0:1150, 0:1080]                       # head to waist
k = 470 / crop.shape[0]; ruby = cv2.resize(crop, (int(1080 * k), 470), interpolation=cv2.INTER_AREA)
bg = cv2.imread(os.path.join(H, "..", "..", "..", "split", "studio_downtime_C_v3.png"))[500:1108, 0:1080].copy()
still = bg.copy(); x0 = 120
still[0:470, x0:x0 + ruby.shape[1]] = ruby
cv2.rectangle(still, (x0 - 4, -10), (x0 + ruby.shape[1] + 3, 470), (92, 184, 219), 8)   # a gold-framed panel: a deliberate split
if __name__ == "__main__": cv2.imwrite(os.path.join(H, "tv_ruby_mention.png"), band(still, "UPTIMEZ: FIRST MENTION", 470))

# tv_ruby_don: E13/E16 — Gemini order 29 (Ruby interviews Don, both seated), its plain red foot replaced by the crawl
# with Don's own line (E05 "Want to be found?").
g = cv2.imread(os.path.join(H, "29_ruby_don_gemini.jpg"))
g = cv2.resize(g, (1080, 608), interpolation=cv2.INTER_AREA)
if __name__ == "__main__": cv2.imwrite(os.path.join(H, "tv_ruby_don.png"), band(g, "WANT TO BE FOUND?", 486))
