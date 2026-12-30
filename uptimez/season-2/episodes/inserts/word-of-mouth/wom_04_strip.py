"""The Official Photo: the news strip along the top of the glass: what the programme asks, and, live, who it was."""
import cairo, numpy as np
G = (60, 262, 817, 1330); H = 78
def strip(o, text, live=False, dot=True, pop=1.):
    x0, y0, x1, _ = G; c0 = np.dstack([o, np.full(o.shape[:2], 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(c0, cairo.FORMAT_ARGB32, o.shape[1], o.shape[0]); c = cairo.Context(s); c.rectangle(x0, y0, x1 - x0, H); c.clip(); c.set_source_rgb(.10, .07, .09); c.paint(); a = x0
    if live:
        a = x0 + 186; c.rectangle(x0, y0, 186, H); c.set_source_rgb(.86, .10, .12); c.fill(); c.select_font_face("Lilita One"); c.set_font_size(54); c.set_source_rgb(1, 1, 1)
        if dot: c.arc(x0 + 30, y0 + H / 2, 12, 0, 7); c.fill()
        e = c.text_extents("LIVE"); c.move_to(x0 + 54 - e.x_bearing, y0 + H / 2 - e.height / 2 - e.y_bearing); c.show_text("LIVE")
    c.select_font_face("Lilita One"); z = 62.
    while True:
        c.set_font_size(z); e = c.text_extents(text)
        if e.width <= x1 - a - 36: break
        z -= 1
    c.set_font_size(z * pop); e = c.text_extents(text); c.move_to((a + x1) / 2 - e.width / 2 - e.x_bearing, y0 + H / 2 - e.height / 2 - e.y_bearing); c.set_source_rgb(1, .84, .25); c.show_text(text); c.reset_clip(); c.rectangle(x0, y0 + H, x1 - x0, 5); c.set_source_rgb(.86, .10, .12); c.fill(); s.flush(); o[:] = c0[..., :3]; return o
