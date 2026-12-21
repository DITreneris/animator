"""E01 Breaking: the studio wall screen (top left of the P5 studio, the box that reads BREAKING NEWS / RUBY LOOKS AMAZING
TODAY on P5's frames). One prop, one place (lessons 104, 110): every state is drawn into that same box.
Reuses HERO SAVES TWO's Don portrait (ruby_tv_hero_lib.don_portrait, acts_ob.don) and its fonts; the lib is not changed.
States:
  breaking   beat 2: the set's own picture kept, the strip reads BREAKING NEWS / UPTIMEZ HQ EXPLODES (script v2, picked)
  missing    beat 5 start: Don's portrait, DON · CEO, the tag MISSING
  deceased   beat 5 flip: the same, the tag DECEASED
  python3 e01_screen.py sheet  -> /home/claude/out/e01_screen_sheet_v1.png (each state on the beat 5 key, full and 270 px)
"""
import os
import sys
import numpy as np
import cv2
import cairo

HERE = os.path.dirname(os.path.abspath(__file__))
S2 = os.path.join(HERE, "../..")
sys.path.insert(0, os.path.join(S2, "ruby-tv"))
import ruby_tv_hero_lib as L

BOX = (38, 272, 415, 493)          # x0, y0, x1, y1 inside the black frame, at 1080x1920 (measured on the P5 keys)
STRIP_Y = 0.71                     # the set's red band starts at 71 % of the box height (as P5's own screen)
RED = (0.78, 0.10, 0.16)


def _text(c, s, size, face, bold, x0, x1, y, rgb):
    L.font(c, size, face, bold)
    e = c.text_extents(s)
    while e.width > (x1 - x0) * 0.92:
        size *= 0.95; L.font(c, size, face, bold); e = c.text_extents(s)
    c.set_source_rgb(*rgb); c.move_to(x0 + (x1 - x0 - e.width) / 2 - e.x_bearing, y); c.show_text(s)


def portrait():
    """Don head and shoulders (the canon rig, acts_ob.don, as HERO SAVES TWO's portrait), cropped tighter for this box."""
    import acts_ob
    from kit import Ctx
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, 800, 1600); c = cairo.Context(S)
    c.set_source_rgb(0.86, 0.88, 0.92); c.paint()
    acts_ob.don(Ctx(c, 0), 400, 1560, 2.0)
    a = L.bgra(S, 800, 1600)[..., :3]
    g = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY)
    ys = np.nonzero((g < 200).any(1))[0]
    top = ys.min() - 20
    return a[top:top + 330, 400 - 245:400 + 245]


def screen(kind, base, picture=None):
    """The box's picture for one state, drawn over its own place in `base` (a 1080x1920 BGR frame)."""
    x0, y0, x1, y1 = BOX
    w, h = x1 - x0, y1 - y0
    out = base.copy()
    pic = out[y0:y1, x0:x1].copy()
    sy = int(h * STRIP_Y)
    if picture is not None:                    # footage on the screen (E17's talkboard, Tomas 21 Dec): fill above the strip
        ph, pw = picture.shape[:2]
        k = max(w / pw, sy / ph)
        r = cv2.resize(picture, (int(pw * k + 0.5), int(ph * k + 0.5)), interpolation=cv2.INTER_AREA)
        oy, ox = (r.shape[0] - sy) // 2, (r.shape[1] - w) // 2
        pic[:sy] = r[oy:oy + sy, ox:ox + w]
    if kind in ("missing", "deceased"):
        pw = int(w * 0.62)
        p = cv2.resize(portrait(), (pw, sy), interpolation=cv2.INTER_AREA)
        pic[:sy] = (60, 40, 36)
        px = (w - pw) // 2
        pic[:sy, px:px + pw] = p
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(s)
    # the set's two-row strip: red band with the slug, white band under it (P5's own screen layout)
    c.set_source_rgb(*RED); c.rectangle(0, sy, w, (h - sy) * 0.52); c.fill()
    c.set_source_rgb(1, 1, 1); c.rectangle(0, sy + (h - sy) * 0.52, w, (h - sy) * 0.48); c.fill()
    top = {"breaking": "BREAKING NEWS", "missing": "MISSING", "deceased": "DECEASED", "live": "LIVE"}[kind]
    low = {"breaking": "UPTIMEZ HQ EXPLODES", "missing": "DON · CEO", "deceased": "DON · CEO", "live": "UPTIMEZ HQ"}[kind]   # live: 21 Dec, the going-live insert
    hb = (h - sy) * 0.52
    _text(c, top, hb * 0.80, "Lilita One", 0, 0, w, sy + hb * 0.82, (1, 1, 1))
    _text(c, low, (h - sy - hb) * 0.66, "Inter", 1, 0, w, sy + hb + (h - sy - hb) * 0.78, L.INK)
    lay = L.bgra(s, w, h)
    pic = L.over(pic, lay)
    out[y0:y1, x0:x1] = pic
    return out


def sheet():
    k5 = cv2.imread(os.path.join(S2, "runway/e01_sadly_key_gemini_v1.png"))
    k3 = cv2.imread(os.path.join(S2, "runway/e01_wipe_key_gemini_v1.png"))
    frames = [("2 breaking (recap)", screen("breaking", k3)), ("5 missing", screen("missing", k5)),
              ("5 deceased", screen("deceased", k5))]
    W, H = 540, 960
    full = np.hstack([cv2.resize(f, (W, H), interpolation=cv2.INTER_AREA) for _, f in frames])
    x0, y0, x1, y1 = BOX
    close = np.hstack([cv2.resize(f[y0 - 30:y1 + 30, 0:x1 + 40], (W, int(W * (y1 - y0 + 60) / (x1 + 40)))) for _, f in frames])
    small = np.hstack([np.pad(cv2.resize(f, (270, 480), interpolation=cv2.INTER_AREA), ((0, 0), (135, 135), (0, 0)),
                              constant_values=40) for _, f in frames])
    lab = np.full((56, 3 * W, 3), 40, np.uint8)
    for i, (t, _) in enumerate(frames):
        cv2.putText(lab, t, (10 + i * W, 38), 0, 0.85, (255, 255, 255), 2)
    os.makedirs("/home/claude/out", exist_ok=True)
    cv2.imwrite("/home/claude/out/e01_screen_sheet_v1.png", np.vstack([lab, full, close, small]))


if __name__ == "__main__":
    sheet()
