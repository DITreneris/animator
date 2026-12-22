"""Season 2 set sheets for the lock (Tomas 20 Dec: "make the office and cabinet sheets so we can lock them"):
  HALL     the canon room's split shot D (split_s2_v1.LAYOUTS["D"]): the TV over the glass door, four watcher marks
  CABINET  the CEO office from inside, V1 (office_s2_v2): The Double Agent's S8 office, the TV hung in front of the glass
Each sheet: the clean set, the marks and measurements, the cast on the marks, the dead zones, the feed size (270 px).
  python3 set_sheets_s2.py <ruby still png> <out dir>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
STILL, OUT = sys.argv[1], sys.argv[2]
sys.argv = [sys.argv[0], STILL, OUT]
sys.path.insert(0, HERE)
import office_s2_v2 as OF                                  # imports rv_poses first, then split_s2_v1 (CE.setup)
import split_s2_v1 as SP
import bp_set as bs
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont

F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 18)
FB = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 24)
TW, TH = 432, 768


def bezel(img):
    g = img.max(2) < 40
    rows = np.where(g[:960, 300:800].mean(1) > 0.5)[0]; cols = np.where(g[300:700].mean(0) > 0.5)[0]   # top half only (the desk is dark too)
    return int(cols.min()), int(rows.min()), int(cols.max()), int(rows.max())


def marks_layer(img, marks, tv):
    o = img.copy()
    x0, y0, x1, y1 = tv
    cv2.rectangle(o, (x0, y0), (x1, y1), (0, 200, 255), 4)
    for n, (name, (px, py)) in enumerate(marks.items(), 1):
        cv2.ellipse(o, (int(px), int(py)), (60, 18), 0, 0, 360, (40, 40, 220), 5)
        cv2.circle(o, (int(px), int(py) - 70), 34, (40, 40, 220), -1)
        cv2.putText(o, str(n), (int(px) - 14, int(py) - 56), 0, 1.4, (255, 255, 255), 4)
    return o


def sheet(name, clean, cast_img, marks, rows, out):
    tv = bezel(cast_img)
    W, H = 1080, 1920
    tiles = [("clean set", clean), ("marks + TV frame", marks_layer(clean, marks, tv)), ("cast on the marks", cast_img),
             ("dead zones", SP.checks(cast_img))]
    S = Image.new("RGB", (20 + 5 * (TW + 20), 60 + TH + 40 + 28 * (len(rows) + 4)), (246, 244, 238))
    d = ImageDraw.Draw(S)
    d.text((20, 16), name, fill=(0, 0, 0), font=FB)
    for i, (t, im) in enumerate(tiles):
        x = 20 + i * (TW + 20)
        S.paste(Image.fromarray(cv2.cvtColor(cv2.resize(im, (TW, TH), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2RGB)), (x, 60))
        d.text((x, 60 + TH + 6), t, fill=(0, 0, 0), font=F)
    small = cv2.resize(cast_img, (270, 480), interpolation=cv2.INTER_AREA)
    x = 20 + 4 * (TW + 20)
    S.paste(Image.fromarray(cv2.cvtColor(small, cv2.COLOR_BGR2RGB)), (x, 60))
    d.text((x, 60 + 486), "feed, 270 px", fill=(0, 0, 0), font=F)
    y = 60 + TH + 40
    d.text((20, y), "TV outer frame at 1080x1920: x %d-%d (%.0f %% wide), y %d-%d (top %.1f %%, bottom %.1f %%)" % (
        tv[0], tv[2], 100 * (tv[2] - tv[0]) / W, tv[1], tv[3], 100 * tv[1] / H, 100 * tv[3] / H), fill=(0, 0, 0), font=F)
    for j, r in enumerate(rows):
        d.text((20, y + 28 * (j + 1)), r, fill=(30, 30, 30), font=F)
    S.save(out)
    return tv


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    L = SP.LAYOUTS["D"]
    cx, cy, z = L["cam"]
    px = lambda x, y: (540 + (x - cx) * 2 * z, 960 + (y - cy) * 2 * z)
    hall_clean = SP.render(L["cam"], L["tv"], [], ())
    hall = SP.render(L["cam"], L["tv"], L["cast"], L.get("behind", ()))
    hall_marks = {"Don": px(158, 500), "Pam": px(128, bs.BACK), "Sofia": px(70, bs.MID), "robot": px(236, bs.MID)}
    sheet("SEASON 2 · HALL split (D): the canon room, the TV over the glass door · sheet v1 for the lock", hall_clean, hall,
          hall_marks, ["Camera: centre (165, 254.2) world, zoom 1.75 (frame 540x960 at 2x); the canon room is not changed.",
                       "TV picture (world): x 57.7, y 58.3, w 214.6 (16:9); its bottom above the glass door's head (186).",
                       "Marks (world x, feet, scale): 1 Don (158, 500, 0.60) · 2 Pam (128, BACK 418, 0.62) · "
                       "3 Sofia (70, MID 458, 0.47) · 4 robot (236, MID 458, 0.48)",
                       "Any rig may stand on any mark; faces in y 960-1440 at 1080, clear of the rail (x > 940)."],
          os.path.join(OUT, "set_s2_hall_sheet_v1.png"))
    cab_clean = OF.render("V1", cast=False)
    cab = OF.render("V1")
    cab_marks = {k: (v[0] * 2, OF.S8.DESK_TOP_Y * 2 - 30) for k, v in (("Client", OF.MARKS["client"]),
                 ("Father", OF.MARKS["father"]), ("visitor", OF.MARKS["sofia"]))}
    sheet("SEASON 2 · CABINET (the CEO office from inside), V1 blinds up: The Double Agent's S8 office · sheet v1 for the lock",
          cab_clean, cab, cab_marks,
          ["Frame units 540x960 at 2x (as da_s8): the wall, the glass with jambs, sill and blinds (cords 70 %), the brown "
           "chair D, the desk with two drawers: all The Double Agent's.",
           "TV outer frame (frame units): x 70-470, top 125, hung on two rods from the ceiling in front of the glass.",
           "Marks behind the desk (frame x, feet, scale): 1 the Client in the CEO chair (278, 748, 0.76; chair top 400) · "
           "2 Father (102, 748, 0.84) · 3 a visitor (434, 760; Sofia 0.74)",
           "Marked on the desk's top edge: the feet are behind the desk (da_s8.seated)."],
          os.path.join(OUT, "set_s2_cabinet_sheet_v1.png"))
    print("wrote", OUT)
