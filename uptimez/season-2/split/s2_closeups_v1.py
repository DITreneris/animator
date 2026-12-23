"""Season 2 hall close-ups v1 (E02 shot list v2; camera map E2-39): H-RCU, the robot's screen (RESTORED ✔, then
RECORDING ●), and H-PCU, Mom's close-up (the twist device's notice and judgment). Canon room (split hall D), our rigs.
The robot is drawn without its HR card (D81: no badges in season 2) through the rig's own `badge=False`; nothing
shared is edited. Its screen states are drawn over the rig's screen (the rig returns its centre).
  python3 s2_closeups_v1.py <out dir>
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/s2_closeups"
STILL = os.path.join(HERE, "..", "runway", "p5_key_gemini_v1.png")
sys.argv = [sys.argv[0], STILL, OUT]
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
import office_s2_v2 as OF                                  # import order as set_sheets_s2
import split_s2_v1 as SP
import bp_set as bs
import robot_ps as rp
import cv2, numpy as np

ROBOT = (236, bs.MID, 0.48)                                # the hall D mark
MOM = (150, 500, 0.58)                                     # mark 1, 8 px left of the stand-in (the ficus off her head)
CAMS = {"H-RCU": (241, 350, 7.24),   # v1b: x1.13 on the review; the ficus mostly out, the antenna kept
        "H-PCU": (172, 352, 5.25)}   # v1b: her face +9 %, whole; the robot's screen edge as a clean slice (D83)
SCREENS = {"RESTORED": ("RESTORED", "✔", (0.45, 0.95, 0.65)), "RECORDING": ("RECORDING", "●", (1.0, 0.25, 0.25))}


def robot(state=None, look=(-0.6, -0.4)):
    """the S2 robot (no card); state None: its eager face; else a status screen"""
    def draw(k):
        x, f, s = ROBOT
        SP.R.contact(k, x, f, 26 * s / 0.48)
        o = rp.dq.rm.robot(k, x, f, s, (0.0, 0, 0, (-8, 0), (22, 50)), "eager", look, 1, badge=False,
                           head_rot=rp.HEAD_ROT[0])
        if state:
            word, mark, col = SCREENS[state]
            sx, sy = o["screen"]
            r = 50 * s
            c = k.c
            c.save(); c.translate(sx, sy); c.scale(1.0, 0.86)
            c.arc(0, 0, r * 0.98, 0, 6.2832); c.restore()
            c.set_source_rgb(0.08, 0.10, 0.18); c.fill()                                       # the screen, cleared
            c.select_font_face("DejaVu Sans", 0, 1)
            c.set_font_size(r * 0.30); e = c.text_extents(word)
            c.set_source_rgb(*col); c.move_to(sx - e.width / 2 - e.x_bearing, sy - r * 0.02); c.show_text(word)
            c.set_font_size(r * 0.42); e = c.text_extents(mark)
            c.move_to(sx - e.width / 2 - e.x_bearing, sy + r * 0.44); c.show_text(mark)
    return draw


def mom(k):
    bs.mom(k, *MOM)


def draw(out=OUT):
    os.makedirs(out, exist_ok=True)
    tv = SP.LAYOUTS["D"]["tv"]
    files = {}
    for st in ("RESTORED", "RECORDING"):
        files["H-RCU_" + st] = SP.render(CAMS["H-RCU"], tv, [robot(st)])
    files["H-PCU"] = SP.render(CAMS["H-PCU"], tv, [robot(None), mom])
    for n, im in files.items():
        cv2.imwrite(os.path.join(out, "cam_%s.png" % n), im)
    return files


if __name__ == "__main__":
    f = draw()
    tiles = [cv2.resize(f[n], (360, 640)) for n in ("H-RCU_RESTORED", "H-RCU_RECORDING", "H-PCU")]
    cv2.imwrite(os.path.join(OUT, "s2_closeups_v1.png"), np.hstack(tiles))
    print("wrote", OUT)
