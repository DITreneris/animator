"""E01 Breaking: the CEO office props (production plan §3, item 3), drawn over office_hands_s2.render_gemini("V1"),
which is not changed. Prop sheet first (Tomas 10 Dec): the thing, its black silhouette, in the shot at full size and 270 px.
  nameplate   the CEO card on the desk in front of the Client: the series' folded card (bc_set_v3.nameplate: a cream
              card, marker letters), the word CEO; it is tapped in beat 7
  call cam    a small black webcam on top of the office TV's bezel, centred, a red light when LIVE (concept §6)
  break-up    the TV picture breaking into shifted blocks (beat 8), drawn on the picture area only
  remote      not drawn here: it is the Runway P4 take's own remote (black stick, green button), Tomas: P4 stays
  python3 e01_office_props.py   -> /home/claude/out/e01_office_props_sheet_v2.png
Frame units are 540x960 (the render is 2x)."""
import os
import sys
import numpy as np
import cv2
import cairo

HERE = os.path.dirname(os.path.abspath(__file__))
SPLIT = os.path.join(HERE, "../../split")
SRC = os.path.join(HERE, "../../../src")

NAMEPLATE = (278, 688)            # on the desk's top plane (652-712), in front of the Client (mark 278), y < 720
CAM = (270, 125)                  # on the TV bezel's top edge, centred (TV_OUT 70, 125, 400)
TV_PIC = (77, 132, 386, 217)      # the picture inside the bezel: x, y, w, h (pic_w = 400 - 14, 9:16)
INK = (0.17, 0.11, 0.08)
MARKER = (0.10, 0.10, 0.14)


def _surf():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920); c = cairo.Context(s); c.scale(2, 2)
    return s, c


def _over(img, s):
    a = np.ndarray((1920, 1080, 4), np.uint8, s.get_data()).astype(np.float32)
    al = a[..., 3:4] / 255.0
    out = img.astype(np.float32) * (1 - al) + a[..., :3]          # premultiplied
    return np.clip(out, 0, 255).astype(np.uint8)


def nameplate(c, x, y):
    """the folded card, as bc_set_v3.nameplate (trapezoid, cream, marker). R4 (21 Dec, improve): 30 % wider, 20 % taller,
    the letters heavier (a marker stroke over the fill); still the series' card, not a new brass plate."""
    hw, h = 60, 34
    c.set_source_rgba(0, 0, 0, 0.24)
    c.move_to(x - hw + 6, y + 4); c.line_to(x + hw + 8, y + 4); c.line_to(x + hw + 4, y - 2); c.line_to(x - hw + 10, y - 2)
    c.close_path(); c.fill()
    c.move_to(x - hw, y); c.line_to(x + hw, y); c.line_to(x + hw - 6, y - h); c.line_to(x - hw + 6, y - h); c.close_path()
    c.set_source_rgb(0.99, 0.99, 0.97); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(2.0); c.stroke()
    c.select_font_face("Permanent Marker"); c.set_font_size(25)
    e = c.text_extents("CEO")
    c.move_to(x - e.width / 2 - e.x_bearing, y - 8); c.text_path("CEO")
    c.set_source_rgb(*MARKER); c.fill_preserve(); c.set_line_width(1.1); c.stroke()


def call_cam(c, x, y, live=True):
    """a small webcam clipped on the bezel's top. R4 (improve): the body 35 % bigger, the LED 70 % bigger, one larger
    white reflection, a visible clip that lifts it off the screen's edge. The LED stays steady through the break-up."""
    k = 1.35
    c.set_source_rgb(0.10, 0.10, 0.12)
    c.rectangle(x - 9, y - 6, 18, 9); c.fill()                                # the clip on the bezel
    c.set_source_rgb(0.30, 0.30, 0.33); c.rectangle(x - 4, y - 10, 8, 5); c.fill()   # its neck, a lighter grey
    w, h, r = 34 * k, 16 * k, 6 * k
    top = y - 9 - h
    c.new_sub_path(); c.arc(x - w / 2 + r, top + r, r, 3.14, 4.71); c.arc(x + w / 2 - r, top + r, r, 4.71, 0)
    c.arc(x + w / 2 - r, top + h - r, r, 0, 1.57); c.arc(x - w / 2 + r, top + h - r, r, 1.57, 3.14); c.close_path()
    c.set_source_rgb(0.12, 0.12, 0.14); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.8); c.stroke()
    cy = top + h / 2
    c.arc(x - 2, cy, 5.5 * k, 0, 6.3); c.set_source_rgb(0.30, 0.30, 0.34); c.fill()
    c.arc(x - 2, cy, 3.2 * k, 0, 6.3); c.set_source_rgb(0.25, 0.45, 0.70); c.fill()
    c.arc(x - 4, cy - 2, 1.9, 0, 6.3); c.set_source_rgb(1, 1, 1); c.fill()
    c.arc(x + 15, cy, 2.0 * 1.7, 0, 6.3); c.set_source_rgb(*((0.98, 0.12, 0.12) if live else (0.35, 0.33, 0.33))); c.fill()


def props(img, live=True, plate=True, cam=True):
    s, c = _surf()
    if plate:
        nameplate(c, *NAMEPLATE)
    if cam:
        call_cam(c, *CAM, live=live)
    return _over(img, s)


MOUTH = (180, 392, 300, 470)     # Ruby's smile in the TV picture (render px): it survives the break-up (R4)


def break_up(img, amount=1.0, seed=7):
    """beat 8: the TV picture breaks up. R4 (improve): horizontal tearing 30 % stronger, the coloured blocks 60 % fewer,
    a few frozen blocks (a strip repeated from higher up), a brief red/blue split; the bezel and Ruby's smile untouched.
    amount 0..1 (0 = clean). Picture area only."""
    out = img.copy()
    x, y, w, h = [v * 2 for v in TV_PIC]
    keep = out[MOUTH[1]:MOUTH[3], MOUTH[0]:MOUTH[2]].copy()
    pic = out[y:y + h, x:x + w].copy()
    rng = np.random.default_rng(seed)
    B = 24
    for by in range(0, h - B + 1, B):
        if rng.random() < 0.72 * amount:
            dx = int(rng.integers(-80, 80) * amount)
            pic[by:by + B] = np.roll(pic[by:by + B], dx, axis=1)
    for by in range(B * 2, h - B + 1, B):
        if rng.random() < 0.12 * amount:                                     # frozen: the strip above, held
            bx = int(rng.integers(0, w - 4 * B)); pic[by:by + B, bx:bx + 4 * B] = pic[by - 2 * B:by - B, bx:bx + 4 * B]
    for by in range(0, h - B + 1, B):
        for bx in range(0, w - B + 1, B):
            r = rng.random()
            if r < 0.04 * amount:
                pic[by:by + B, bx:bx + B] = pic[by:by + B, bx:bx + B].mean((0, 1))
            elif r < 0.052 * amount:
                pic[by:by + B, bx:bx + B] = (200, 40, 220) if rng.random() < 0.5 else (60, 220, 90)
    if amount > 0.6:                                                         # the brief colour split
        sh = int(6 * amount)
        pic[..., 2] = np.roll(pic[..., 2], sh, axis=1); pic[..., 0] = np.roll(pic[..., 0], -sh, axis=1)
    out[y:y + h, x:x + w] = pic
    out[MOUTH[1]:MOUTH[3], MOUTH[0]:MOUTH[2]] = keep
    return out


def _silhouette(img, base):
    d = np.abs(img.astype(int) - base.astype(int)).sum(2) > 30
    m = np.full(img.shape[:2], 255, np.uint8); m[d] = 0
    return cv2.cvtColor(m, cv2.COLOR_GRAY2BGR)


def sheet():
    sys.argv = ["x", "/tmp/gem/p5_start_clean.png", "/tmp/offr"]
    sys.path.insert(0, SPLIT)
    import office_hands_s2 as OH
    base = OH.render_gemini("V1")
    a = props(base)
    b = break_up(a, 1.0)
    W, H = 540, 960
    row = np.hstack([cv2.resize(x, (W, H), interpolation=cv2.INTER_AREA) for x in (a, b)] +
                    [cv2.resize(_silhouette(props(base), base), (W, H), interpolation=cv2.INTER_AREA)])
    # close-ups at full 1080 scale
    cl_plate = a[2 * (NAMEPLATE[1] - 70):2 * (NAMEPLATE[1] + 20), 2 * (NAMEPLATE[0] - 120):2 * (NAMEPLATE[0] + 120)]
    cl_cam = a[2 * (CAM[1] - 60):2 * (CAM[1] + 40), 2 * (CAM[0] - 120):2 * (CAM[0] + 120)]
    p4 = cv2.imread("/home/claude/p4/p4_key_gemini_v1.png")
    cl_rem = p4[1050:1400, 250:1000] if p4 is not None else np.zeros((360, 760, 3), np.uint8)
    cls = [cv2.resize(x, (W, int(W * x.shape[0] / x.shape[1]))) for x in (cl_plate, cl_cam, cl_rem)]
    hh = max(x.shape[0] for x in cls)
    cls = np.hstack([np.pad(x, ((0, hh - x.shape[0]), (0, 0), (0, 0)), constant_values=40) for x in cls])
    small = np.hstack([np.pad(cv2.resize(x, (270, 480), interpolation=cv2.INTER_AREA), ((0, 0), (135, 135), (0, 0)),
                              constant_values=40) for x in (a, b, a)])
    lab = np.full((50, 3 * W, 3), 40, np.uint8)
    for i, t in enumerate(["nameplate CEO + call cam", "beat 8: the TV breaks up", "silhouette (what was added)"]):
        cv2.putText(lab, t, (10 + i * W, 34), 0, 0.8, (255, 255, 255), 2)
    lab2 = np.full((44, 3 * W, 3), 40, np.uint8)
    for i, t in enumerate(["the nameplate", "the call cam (LIVE light)", "the remote: Runway P4's own"]):
        cv2.putText(lab2, t, (10 + i * W, 30), 0, 0.75, (255, 255, 255), 2)
    os.makedirs("/home/claude/out", exist_ok=True)
    cv2.imwrite("/home/claude/out/e01_office_props_sheet_v2.png", np.vstack([lab, row, lab2, cls, small]))


if __name__ == "__main__":
    sheet()
