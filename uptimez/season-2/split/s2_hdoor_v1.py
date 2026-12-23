"""Season 2 camera H-DOOR v1 (concept E02 v6, E2-35/39): the hall looking through the CEO office glass, Mom's eyeline in
the twist device (notice -> EVIDENCE -> judgment). The canon room (pt_room / bp_set) with the office blinds raised
(bp_set.BLINDS "raised", opt-in) and the season-2 office behind the glass (bp_set.INSIDE, opt-in): seen from the hall the
CEO chair's back is to the glass (canon office_inside draws it so), the Client's head over it, Father's back at the
left, the desk from behind with its kneehole, and the bodyguard sliding the sports bag in under it at the Client's feet.
Mom's shoulder and the back of her head in the foreground left: the piece of the watcher (eyes plan section 9).
Cast are labelled silhouettes (planning). Nothing shared is edited: the two module flags are set here and restored.
  python3 s2_hdoor_v1.py <out dir>
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/s2_hdoor"
STILL = os.path.join(HERE, "..", "runway", "p5_key_gemini_v1.png")
sys.argv = [sys.argv[0], STILL, OUT]
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
import office_s2_v2 as OF                                  # import order as set_sheets_s2 (rv_poses, then split_s2_v1)
import split_s2_v1 as SP
import bp_set as bs
import cairo, cv2, numpy as np

CAM = (748, 284, 3.10)                                     # on the office glass (650-856, 166-314), Mom's side
INK = (0.13, 0.11, 0.12)


def _ell(c, x, y, rx, ry):
    c.save(); c.translate(x, y); c.scale(rx, ry); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()


def inside_s2(k):
    """the season-2 CEO office from the hall (world units, inside the glass rect)"""
    c = k.c
    x, y, w, h = bs.OFFICE_GLASS
    c.set_source_rgb(*[v * 0.62 for v in bs.WALL]); c.rectangle(x, y, w, h); c.fill()            # its back wall, lights low
    c.set_source_rgb(0.33, 0.22, 0.15); c.rectangle(x, y + h - 34, w, 34); c.fill()                # the desk from behind
    c.set_source_rgb(0.18, 0.12, 0.08); c.rectangle(x + 78, y + h - 30, 52, 30); c.fill()          # its kneehole
    # Father's back (left): grey hair, the burgundy coat
    c.set_source_rgb(0.42, 0.08, 0.12); c.move_to(x + 22, y + h - 34); c.curve_to(x + 24, y + 70, x + 64, y + 70, x + 66, y + h - 34); c.fill()
    c.set_source_rgb(0.62, 0.62, 0.64); _ell(c, x + 44, y + 64, 15, 17); c.fill()
    # the CEO chair's back, the Client's head over it
    c.set_source_rgb(0.16, 0.15, 0.15); c.move_to(x + 80, y + h - 30); c.line_to(x + 82, y + 66); c.curve_to(x + 92, y + 52, x + 116, y + 52, x + 126, y + 66)
    c.line_to(x + 128, y + h - 30); c.close_path(); c.fill()
    c.set_source_rgb(0.20, 0.14, 0.10); _ell(c, x + 104, y + 48, 16, 18); c.fill()
    # the bodyguard (right) bending, sliding the bag in under the desk at the Client's feet
    c.set_source_rgb(0.10, 0.10, 0.12); c.move_to(x + 150, y + h - 4); c.curve_to(x + 146, y + 80, x + 190, y + 70, x + 200, y + 96)
    c.line_to(x + 198, y + h - 4); c.close_path(); c.fill()
    _ell(c, x + 176, y + 76, 13, 14); c.fill()
    c.set_source_rgb(0.12, 0.32, 0.20); c.rectangle(x + 106, y + h - 22, 44, 20); c.fill()           # the bag, half in the kneehole
    c.set_source_rgb(0.86, 0.78, 0.48)
    for dx in (114, 126, 138):                                                                        # banded bundles at the zip
        c.rectangle(x + dx, y + h - 24, 9, 5); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(1.2); c.rectangle(x + 106, y + h - 22, 44, 20); c.stroke()


def mom_shoulder(k):
    """the watcher's piece: the back of Mom's head and her shoulder at the left edge, cut by the frame (world units)"""
    c = k.c
    c.set_source_rgba(0.20, 0.22, 0.28, 0.92)
    c.move_to(640, 440); c.curve_to(640, 372, 676, 360, 700, 384); c.line_to(708, 440); c.close_path(); c.fill()
    _ell(c, 662, 346, 22, 26); c.fill()
    c.set_source_rgb(1, 1, 1); c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(9); c.move_to(652, 350); c.show_text("MOM")


def draw(out=OUT):
    keep = bs.BLINDS[0], bs.INSIDE[0]
    bs.BLINDS[0], bs.INSIDE[0] = "raised", inside_s2
    try:
        img = SP.render(CAM, SP.LAYOUTS["D"]["tv"], [mom_shoulder])
    finally:
        bs.BLINDS[0], bs.INSIDE[0] = keep
    os.makedirs(out, exist_ok=True)
    cv2.imwrite(os.path.join(out, "cam_H-DOOR.png"), img)
    return img


if __name__ == "__main__":
    draw()
    print("wrote", OUT)
