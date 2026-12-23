"""Season 2 studio set page sheet v1 (S-STUDIO lock, asset plan build step 1): Ruby's studio at DOWNTIME, the approved
studio v3 "C" + the gold sun panel, drawn as the hall and the office were locked: the clean set with its zones, the
marks (Ruby's chair, the guest chair), the cameras ST-W / ST-C / ST-1 / ST-2 as boxes on the wide, each crop with the
two seated stand-ins (planning only, lesson 145), and the checks, measured:
  - signs (the screens and the title band, found by drawing the studio with and without them): whole or out per crop;
  - faces (the stand-ins' heads): out of the caption zone (y > 720) and the button rail (x > 470, y 380-860);
  - the halo: the guest's head centre on the sun's centre.
  python3 studio_set_sheet_v1.py <out dir>
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
ARGS = list(sys.argv)
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
import s2_cams as C                                        # import order as the camera map (it sets the canon up)
import studio_sun_panel_v1 as SUN
import studio_downtime_s2 as SD
import cairo, cv2, numpy as np, kit

OUT = ARGS[1] if len(ARGS) > 1 else "/tmp/s2_studio_set"
MARKS = {"1 Ruby (host chair)": (122, SUN.SUN[1]), "2 guest chair (Don in E02)": (418, SUN.SUN[1])}   # head centres
HEAD_R = 24
TITLE = (0, 0, 540, 96)                                   # the show's title band, GOOD MORNING, RUBY! (always drawn)
CAMS = {k: C.SETUPS[k][1] for k in ("ST-W", "ST-C", "ST-1")}
CAMS["ST-2"] = (122, 560, 2.00)                            # Ruby single (the mirror of ST-1; clamps to the frame's left)


def surface(screens=True, sun=True, stand_ins=True):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1920)
    c = cairo.Context(s); c.scale(2, 2); k = kit.Ctx(c, 0)
    SD.V3[0] = True
    SD.studio(k, "C", screens=screens, furniture=False)
    if sun:
        SUN.sun_panel(k)
    SD.interview_v3(k)
    if stand_ins:
        for i, (lab, (x, hy)) in enumerate(MARKS.items()):
            f = 1 if i == 0 else -1
            c.set_source_rgba(0.20, 0.22, 0.28, 0.86)
            c.arc(x, hy, HEAD_R, 0, 2 * math.pi); c.fill()
            c.move_to(x - 30, SD.SEAT_Y); c.curve_to(x - 34, hy + 30, x - 20, hy + HEAD_R + 4, x, hy + HEAD_R + 4)
            c.curve_to(x + 20, hy + HEAD_R + 4, x + 34, hy + 30, x + 30, SD.SEAT_Y); c.close_path(); c.fill()
            c.rectangle(min(x, x + f * 70), SD.SEAT_Y - 18, 70, 18); c.fill()
            c.set_source_rgb(1, 1, 1); c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(11)
            nm = "RUBY" if i == 0 else "GUEST"
            e = c.text_extents(nm); c.move_to(x - e.width / 2, hy + 4); c.show_text(nm)
    s.flush()
    return np.ndarray((1920, 1080, 4), np.uint8, s.get_data())[..., :3].copy()


def signs():
    """the sign boxes (frame units): the parts that change when the screens are drawn, plus the title band"""
    a, b = surface(True, False, False), surface(False, False, False)
    m = (cv2.absdiff(a, b).max(2) > 12).astype(np.uint8)
    m = cv2.dilate(m, np.ones((15, 15), np.uint8))
    n, _, st, _ = cv2.connectedComponentsWithStats(m)
    boxes = [tuple(v / 2 for v in st[i, :4]) for i in range(1, n) if st[i, 4] > 400]
    return boxes + [TITLE]


def crop_box(cam):
    _, box = C.frame_units_crop(np.zeros((1920, 1080, 3), np.uint8), *cam)
    return box                                             # x0, y0, w, h in frame units


def checks(cam, sboxes):
    x0, y0, w, h = crop_box(cam)
    z = 540 / w
    out = []
    for (bx, by, bw, bh) in sboxes:
        ix = max(0, min(bx + bw, x0 + w) - max(bx, x0)); iy = max(0, min(by + bh, y0 + h) - max(by, y0))
        part = ix * iy / (bw * bh)
        if 0.02 < part < 0.98:
            out.append("sign cut %.0f%% at (%d,%d)" % (part * 100, bx, by))
    for lab, (hx, hy) in MARKS.items():
        fx, fy = (hx - x0) * z, (hy - y0) * z
        if not (0 <= fx <= 540 and 0 <= fy <= 960):
            continue
        r = HEAD_R * z
        if fy + r > 720:
            out.append("face in captions: " + lab.split()[1])
        if fx + r > 470 and fy + r > 380 and fy - r < 860:
            out.append("face in the rail: " + lab.split()[1])
    return out


def label(img, txt, col=(0, 0, 0)):
    img = cv2.copyMakeBorder(img, 44, 6, 6, 6, cv2.BORDER_CONSTANT, value=(255, 255, 255))
    cv2.putText(img, txt, (8, 32), cv2.FONT_HERSHEY_SIMPLEX, 0.8, col, 2)
    return img


def sheet():
    full = surface()
    sboxes = signs()
    zones = full.copy()
    for (bx, by, bw, bh) in sboxes:
        cv2.rectangle(zones, (int(bx * 2), int(by * 2)), (int((bx + bw) * 2), int((by + bh) * 2)), (0, 0, 220), 5)
    cv2.rectangle(zones, (0, 1440), (1080, 1920), (40, 40, 40), 6)
    cv2.putText(zones, "captions y > 720", (20, 1500), 0, 1.4, (255, 255, 255), 3)
    cv2.rectangle(zones, (940, 760), (1080, 1720), (255, 255, 255), 5)
    cv2.putText(zones, "rail", (950, 740), 0, 1.2, (255, 255, 255), 3)
    sx, sy, sr = SUN.SUN
    cv2.circle(zones, (sx * 2, sy * 2), sr * 2 + 8, (0, 200, 255), 5)
    cv2.putText(zones, "sun = guest's halo", (sx * 2 - 300, sy * 2 - sr * 2 - 24), 0, 1.2, (0, 140, 255), 3)
    cams = full.copy()
    cols = {"ST-W": (90, 90, 90), "ST-C": (0, 0, 255), "ST-1": (0, 150, 0), "ST-2": (200, 0, 160)}
    for i, (n, cam) in enumerate(CAMS.items()):
        x0, y0, w, h = [v * 2 for v in crop_box(cam)]
        d = 6 * i
        cv2.rectangle(cams, (int(x0) + d, int(y0) + d), (int(x0 + w) - d, int(y0 + h) - d), cols[n], 8)
        cv2.putText(cams, n, (int(x0) + 24 + d, int(y0 + h) - 40 - 50 * i), 0, 2.0, cols[n], 6)
    t = lambda im: cv2.resize(im, (405, 720))
    row1 = [label(t(zones), "clean set: signs, halo, zones"), label(t(cams), "cameras on the wide")]
    report = []
    for n, cam in CAMS.items():
        im = C.frame_units_crop(full, *cam)[0]
        bad = checks(cam, sboxes)
        report.append((n, cam, bad))
        row1.append(label(t(im), "%s %s" % (n, "OK" if not bad else "FAIL"), (0, 130, 0) if not bad else (0, 0, 220)))
    bts = os.path.join(OUT, "cam_ST-BTS_v2.png")
    if os.path.exists(bts):
        row1.append(label(t(cv2.imread(bts)), "ST-BTS (s2_bts_v2)"))
    gx, gy = MARKS["2 guest chair (Don in E02)"]
    halo = math.hypot(gx - SUN.SUN[0], gy - SUN.SUN[1])
    return np.hstack(row1), report, halo, sboxes


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    img, report, halo, sboxes = sheet()
    cv2.imwrite(os.path.join(OUT, "set_s2_studio_sheet_v1.png"), img)
    print("signs:", [tuple(int(v) for v in b) for b in sboxes])
    for n, cam, bad in report:
        print(n, cam, "OK" if not bad else bad)
    print("halo offset (frame units): %.1f" % halo)
    sys.exit(1 if any(b for _, _, b in report) else 0)
