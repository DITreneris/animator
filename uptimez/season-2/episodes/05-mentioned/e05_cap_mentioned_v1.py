"""E05 shot R: Ruby's caption "We mentioned Don." (Tomas, 25 Dec), the same strap as cap_weather on the same band -> src_img/ruby_paid/cap_mentioned.png"""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + "/../../ruby-tv")
import ruby_tv_hero_lib as L, cv2, cairo, numpy as np


def cap(text):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920); c = cairo.Context(s); L.font(c, 60); e = c.text_extents(text); c.set_source_rgba(*L.CREAM, 1); c.rectangle(60, 1325, e.width + 76, 104); c.fill()
    c.set_source_rgb(*L.GOLD); c.rectangle(60, 1325, 16, 104); c.fill(); c.set_source_rgb(*L.INK); c.move_to(100 - e.x_bearing, 1398); c.show_text(text); s.flush(); a = np.ndarray((1920, 1080, 4), np.uint8, s.get_data()).copy()
    b = cv2.imread(H + "/src_img/ruby_paid/band.png", -1); b[a[..., 3] > 0] = a[a[..., 3] > 0]; return b


if __name__ == "__main__":
    print("same as the old one:", int(np.abs(cap("And now, the weather.").astype(int) - cv2.imread(H + "/src_img/ruby_paid/cap_weather.png", -1)).max())); cv2.imwrite(H + "/src_img/ruby_paid/cap_mentioned.png", cap("We mentioned Don."))
