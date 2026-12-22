"""Bloopers: 16:9 keys for Runway, a start and an end per take (2 files a take). 1920x1080, camera still.
take A: the robot pushes Pam to the right; take B: Pam pushes the seated robot to the left.  python3 blp_runway_keys.py <canon>"""
import blp_board as B
import os, cairo, cv2, numpy as np, kit
OUT = os.path.join(B.OUT, "runway"); os.makedirs(OUT, exist_ok=True)


def key(name, x, back):
    pl = cv2.resize(cv2.imread(B.PLATE), (1920, 1080), interpolation=cv2.INTER_CUBIC)
    buf = np.ascontiguousarray(cv2.cvtColor(pl, cv2.COLOR_BGR2BGRA)); s = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_RGB24, 1920, 1080)
    c = cairo.Context(s); k = kit.Ctx(c, 0); c.scale(2, 2)
    B.ride_back(k, x, 512, .66) if back else B.ride(k, x, 512, .66)
    s.flush(); cv2.imwrite(os.path.join(OUT, name), buf[..., :3])


def flat(name, back, last=False):
    """the riders alone on pure green, big, rolling in place: one loop serves the hall, the TV and the window."""
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1920, 1080); c = cairo.Context(s); c.set_source_rgb(0, 1, 0); c.paint(); Z = 3.35; c.scale(Z, Z); k = kit.Ctx(c, 0)
    B.SHADOW[0] = False
    B.ride_back(k, 960 / Z - 42, 1015 / Z, .60) if back else B.ride(k, 960 / Z + 34, 1000 / Z, .60)
    B.SHADOW[0] = True; s.flush()
    im = np.ndarray((1080, 1920, 4), np.uint8, s.get_data())[..., :3].copy()
    for n, q in ((name + "_first.png", 3), (name + "_last.png", 8)): cv2.imwrite(os.path.join(OUT, n), im, [cv2.IMWRITE_PNG_COMPRESSION, q])


for f in os.listdir(OUT): os.remove(os.path.join(OUT, f))
key("room_A_robot_pushes_pam.png", 400, False); key("room_B_pam_pushes_robot.png", 440, True)
flat("A_robot_pushes_pam", False); flat("B_pam_pushes_robot", True)
