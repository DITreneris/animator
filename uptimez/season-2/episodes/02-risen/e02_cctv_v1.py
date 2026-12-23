"""The robot's recording of the bag handover: a season 2 asset, NOT in E02 (Tomas 23 Dec). E02 loads it (RECORDING), and the robot shows it to Don
in E04 or E05: the office's ceiling camera, CAM 06, about 1.7 s.      python3 e02_cctv_v1.py <out.png>      cctv(u, e02_bag_shot_v1) -> 720x1280"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont


def cctv(u, room):
    """what the robot recorded (Tomas 23 Dec: "parodyti ... kaip CCTV, kaip perduodami pinigai"): the same handover from the office's ceiling camera"""
    v = int(u * 10) / 10; q, a = room.motion(v + .10); im = room.room(q, a).clip(0, 255).astype(np.uint8); g = np.random.default_rng(int(u * 24))
    M = cv2.getPerspectiveTransform(np.float32([(0, 420), (1080, 420), (1080, 1760), (0, 1760)]), np.float32([(-150, 130), (1200, 40), (1010, 1960), (120, 1870)])); im = cv2.warpPerspective(im, M, (1080, 1920), borderMode=cv2.BORDER_REPLICATE)
    y = cv2.GaussianBlur(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), (0, 0), 1.6).astype(np.float32); y = np.clip((y - 90) * 1.25 + 108, 0, 255); yy, xx = np.mgrid[0:1920, 0:1080]; y *= 1 - .42 * (((xx - 540) / 760) ** 2 + ((yy - 960) / 1250) ** 2)
    y += g.normal(0, 9, (960, 540)).repeat(2, 0).repeat(2, 1); y[::6] *= .80; y[1::6] *= .80; b = int(1920 * ((u * .55) % 1)); y[b:b + 90] *= 1.14
    o = np.dstack([y * .86, y * 1.02, y * .80]).clip(0, 255).astype(np.uint8); o = cv2.resize(o, (720, 1280), interpolation=cv2.INTER_AREA); P = Image.fromarray(o[..., ::-1]); d = ImageDraw.Draw(P); f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 34); w = (235, 245, 235)
    d.text((40, 60), "CAM 06  OFFICE", font=f, fill=w)
    if int(u * 3) % 2 == 0: d.ellipse((552, 64, 580, 92), fill=(235, 40, 40))
    d.text((592, 60), "REC", font=f, fill=w); d.text((40, 1180), "06:59:%02d" % (41 + int(u)), font=f, fill=w)
    if u > .95:                                               # it marks what it saw: the bag
        (x0, y0), (x1, y1) = cv2.perspectiveTransform(np.float32([[(292, 1330), (846, 1650)]]), M)[0] / 1.5; z = 1 + .22 * max(0, 1 - (u - .95) / .15); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; hw, hh = (x1 - x0) / 2 * z, (y1 - y0) / 2 * z
        for sx in (-1, 1):
            for sy in (-1, 1): d.line([(cx + sx * hw, cy + sy * (hh - 46)), (cx + sx * hw, cy + sy * hh), (cx + sx * (hw - 46), cy + sy * hh)], fill=w, width=7)
    return np.array(P)[..., ::-1].copy()


if __name__ == "__main__":
    out = sys.argv[1]; sys.argv = [sys.argv[0], "/tmp/e2/bag"]
    import e02_bag_shot_v1 as BS
    cv2.imwrite(out, np.hstack([cctv(u, BS) for u in (0.0, .5, 1.5)]))
