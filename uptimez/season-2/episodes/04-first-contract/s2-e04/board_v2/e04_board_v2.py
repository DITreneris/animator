"""E04 board v2 (23 Dec): one still per shot (sub-states a/b/c where a shot moves), from the takes and stills Tomas
picked, in shot-list order; shots not made yet are grey cards. Review sheets only (not committed).
Reads only; writes into this folder (board_v2/). Beat 9 frames come from e04_motion_test_v5's frame builders
(imported, no video written); the end still from e04_pov_benny_final_v1 run into a temp dir.
    python3 e04_board_v2.py [pov_end_dir=/tmp/e04_cache]"""
import os, sys, cv2, numpy as np
from PIL import Image

OUTD = os.path.dirname(os.path.abspath(__file__))
EP = os.path.normpath(os.path.join(OUTD, "..", ".."))
S2 = os.path.normpath(os.path.join(EP, "..", ".."))
sys.path.insert(0, EP)
G = os.path.join(EP, "set", "set_gemini")
SS = os.path.join(EP, "s2-e04")
POV_END = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] != "hands" else "/tmp/e04_cache"
W, H = 1080, 1920

# (id, seconds on screen, source, note)  source: path, or a callable key
SHOTS = [
    ("1.1", 0.7, f"{G}/pov/pov_1_1_camera.png", "Zoe POV camera"),
    ("1.2", 1.0, f"{G}/pov/pov_1_2_result.png", "0 RESULTS"),
    ("1.3", 1.6, "walkby", "Zoe walks past"),
    ("2.1", 1.8, f"{SS}/21_want_found.png", "Want to be found?"),
    ("4.1a", 0.6, f"{SS}/41_empty.png", "bubble empty"),
    ("4.1b", 0.7, f"{SS}/41_found.png", "magnifier finds"),
    ("4.1c", 0.45, f"{SS}/41_queue.png", "queue"),
    ("4.1d", 0.85, f"{SS}/41_word.png", "word of mouth"),
    ("4.1e", 0.6, f"{SS}/41_pop.png", "POP"),
    ("4.2", 0.8, f"{SS}/42_benny_mcu_f11.png", "Benny eyes wide"),
    ("4.3", 1.6, f"{G}/frame0/30b7_frame0_bagels_wrap.jpg", "shoes wrapped"),
    ("4.4", 1.4, f"{G}/ic/40_take2.jpg", "pen offered (raw take)"),
    ("5.1", 1.0, f"{SS}/51_sign_insert.png", "Benny signs"),
    ("5.2a", 0.45, f"{SS}/52a_don_exits.png", "Don exits"),
    ("5.2b", 0.45, f"{SS}/52b_strip_slides.png", "strip slides"),
    ("5.2c", 0.4, f"{SS}/52c_end_going.png", "end going"),
    ("5.3", 0.7, f"{SS}/53_benny_alone.png", "Benny alone"),
    ("6.1a", 0.45, f"{SS}/61_a_start.png", "strip at door"),
    ("6.1b", 0.5, f"{SS}/61_b_mid.png", ""),
    ("6.1c", 0.45, f"{SS}/61_c_gap.png", "under the door"),
    ("6.2", 1.6, f"{SS}/62_office_final.png", "office, Ruby on TV"),
    ("7.1a", 0.9, f"{SS}/71_take_0.3s.png", "P10 0.3s"),
    ("7.1b", 0.7, f"{SS}/71_take_1.9s.png", "P10 1.9s grip"),
    ("7.1c", 0.6, f"{SS}/71_take_2.5s.png", "P10 2.5s"),
    ("7.2a", 0.5, f"{SS}/72_sign_f00.png", "P1 stroke start"),
    ("7.2b", 0.5, f"{SS}/72_sign_f29.png", "P1 flourish end"),
    ("7.3", 1.0, None, "INSERT G4: Don's fingertip on APPROVE"),
    ("7.4", 1.0, None, "Client hands page back blind"),
    ("8.1", 0.8, None, "FIND sticker slapped on sign"),
    ("8.2", 0.7, None, "sales sheet 0 -> 1"),
    ("8.3", 0.5, None, "laptop MENTIONS 0"),
    ("9.1", 1.9, "b9:48", "Sofia flicks (motion test v5)"),
    ("9.2", 0.65, "b9:72", "Father notices"),
    ("9.3", 0.8, "b9:88", "the splash, his eyeline"),
    ("9.4", 1.15, "b9:130", "Father judges"),
    ("10.1", 1.3, "zoecup", "Zoe back with a cup"),
    ("10.2", 1.4, f"{G}/benny_self/35_benny_self_fixed.png", "Benny's own phone"),
    ("10.3", 1.3, f"{POV_END}/38_benny_pov_final.png", "END: his POV, 0 RESULTS"),
]


def _walkby():
    import e04_ic_walkby_v1 as WB
    return WB.compose(2, 990, 1000)[0]


def _zoecup(frame=2, cx=700):           # same as e04_board_v1.zoe_cup_on_plate (that module runs on import)
    import e04_ic_walkby_v1 as WB
    plate = cv2.resize(cv2.imread(os.path.join(G, "bagel_kiosk_gemini_picked.jpg")), (1449, 2576))
    w = cv2.cvtColor(np.array(Image.open(os.path.join(S2, "characters/npc_walkers/waitress",
                                                     f"cup_walk_R_{frame:02d}.png")).convert("RGBA")), cv2.COLOR_RGBA2BGRA)
    s = 1000 / 566; w = cv2.resize(w, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
    h, ww = w.shape[:2]; x0, y0 = cx - ww // 2, WB.FOOT_Y - h
    a = w[..., 3:4] / 255.; roi = plate[y0:y0 + h, x0:x0 + ww]
    plate[y0:y0 + h, x0:x0 + ww] = (w[..., :3] * a + roi * (1 - a)).astype(np.uint8)
    return plate


_B9 = None


def _b9(k):
    global _B9
    if _B9 is None:
        argv = sys.argv; sys.argv = ["x", "/tmp/e04_cache/b9_unused"]
        import e04_motion_test_v5 as T
        sys.argv = argv
        M, V = T.M, T.V
        fr = M.shot1()
        fr += T.close_frames([(T.ON, T.ON, T.LID_ON, T.LID_ON, 11), (T.ON, T.TO, T.LID_ON, 7.3, 4), (T.TO, T.TO, 7.3, 7.3, 5)])
        fr += [V.pov()] * 24
        fr += T.close_frames([(T.TO, T.TO, 7.3, 7.3, 11), (T.TO, T.BACK, 7.3, T.LID_ON, 4),
                              (T.BACK, T.BACK, T.LID_ON, T.LID_JUDGE, 4), (T.BACK, T.BACK, T.LID_JUDGE, T.LID_JUDGE, 16)])
        _B9 = fr
    return _B9[min(k, len(_B9) - 1)]


def load(src):
    if src is None:
        return None
    if src == "walkby": im = _walkby()
    elif src == "zoecup": im = _zoecup()
    elif src.startswith("b9:"): im = _b9(int(src[3:]))
    else: im = cv2.imread(src)
    return cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA)


def mock(im540):
    """A plain short-video app over a 540x960 frame: top bar, button rail, caption block."""
    o = im540.copy()
    cv2.rectangle(o, (0, 0), (539, 95), (20, 20, 20), -1)
    for i, t in enumerate(["Following", "For You"]):
        cv2.putText(o, t, (150 + i * 140, 62), 0, 0.7, (235, 235, 235), 2)
    for k, y in enumerate([420, 500, 580, 660, 740, 820]):
        cv2.circle(o, (505, y), 24, (30, 30, 30), -1); cv2.circle(o, (505, y), 24, (235, 235, 235), 2)
    cv2.rectangle(o, (0, 721), (470, 959), (20, 20, 20), -1)
    for k, t in enumerate(["@uptimez", "The First Contract #comedy #ai", "original sound"]):
        cv2.putText(o, t, (18, 770 + 40 * k), 0, 0.62, (235, 235, 235), 2 if k == 0 else 1)
    return cv2.addWeighted(o, 0.55, im540, 0.45, 0)


def grey(note, w, h):
    im = np.full((h, w, 3), 70, np.uint8)
    words, lines, cur = note.split(), [], ""
    for wd in words:
        if len(cur) + len(wd) > 18: lines.append(cur); cur = wd
        else: cur = (cur + " " + wd).strip()
    lines.append(cur)
    sc = w / 400
    cv2.putText(im, "NOT MADE", (int(14 * sc), int(h * 0.4)), 0, 1.0 * sc, (90, 200, 255), max(1, int(2 * sc)))
    for k, ln in enumerate(lines):
        cv2.putText(im, ln, (int(14 * sc), int(h * 0.4 + (40 + 34 * k) * sc)), 0, 0.75 * sc, (235, 235, 235), 1)
    return im


def tile(im, sid, t0, s, note, w, withmock=False):
    h = int(w * 16 / 9)
    if im is None:
        body = grey(note, w, h)
    else:
        s540 = cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA)
        if withmock: s540 = mock(s540)
        body = cv2.resize(s540, (w, h), interpolation=cv2.INTER_AREA)
    hh = max(30, int(w * 0.11))
    head = np.full((hh, w, 3), 255, np.uint8)
    fs = w / 560
    cv2.putText(head, f"{sid}  {t0:4.1f}s (+{s:.2f})", (6, int(hh * 0.72)), 0, fs, (0, 0, 0), max(1, int(2 * fs)))
    return cv2.copyMakeBorder(np.vstack([head, body]), 4, 4, 4, 4, cv2.BORDER_CONSTANT, value=(255, 255, 255))


def sheet(tiles, cols):
    while len(tiles) % cols: tiles.append(np.full_like(tiles[0], 255))
    return np.vstack([np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)])


if __name__ == "__main__" and not (len(sys.argv) > 1 and sys.argv[1] == "hands"):
    ims, t, rows = [], 0.0, []
    for sid, s, src, note in SHOTS:
        im = load(src); ims.append(im); rows.append((sid, t, s, src, note)); t += s
        if im is not None:
            cv2.imwrite(os.path.join(OUTD, "frames", f"{sid}.png"), im) if os.path.isdir(os.path.join(OUTD, "frames")) else None
    split = [r[0] for r in rows].index("6.2")
    big = [tile(im, sid, t0, s, note, 400) for im, (sid, t0, s, src, note) in zip(ims, rows)]
    cv2.imwrite(os.path.join(OUTD, "board_v2_a.png"), sheet(big[:split], 7))
    cv2.imwrite(os.path.join(OUTD, "board_v2_b.png"), sheet(big[split:], 7))
    ph = [tile(im, sid, t0, s, note, 270) for im, (sid, t0, s, src, note) in zip(ims, rows)]
    cv2.imwrite(os.path.join(OUTD, "board_v2_phone.png"), sheet(ph, 10))
    mk = [tile(im, sid, t0, s, note, 270, withmock=True) for im, (sid, t0, s, src, note) in zip(ims, rows)]
    cv2.imwrite(os.path.join(OUTD, "board_v2_mock.png"), sheet(mk, 10))
    print(f"total {t:.2f} s; tiles {len(rows)}; not made {sum(1 for i in ims if i is None)}")
    for sid, t0, s, src, note in rows:
        print(f"{sid:6s} {t0:5.2f} {s:.2f}  {os.path.relpath(src, S2) if src and os.path.sep in src else src}")


# ---- hands and faces against the Gemini libraries (Tomas 23 Dec) ------------------------------------------------
#     python3 e04_board_v2.py hands      (needs frames/ from a board run)
CH = os.path.join(S2, "characters")
CANON = "/home/claude/uptimez/the-blueprint/rough_work/pic_hands"


def grid(path, n_rows, n_cols, r, c, pad=0):
    im = cv2.imread(path); h, w = im.shape[:2]; ch, cw = h / n_rows, w / n_cols
    return im[int(r * ch) + pad:int((r + 1) * ch) - pad, int(c * cw) + pad:int((c + 1) * cw) - pad]


def benny_body(n):
    sheet = "benny_01-08.jpg" if n <= 8 else "benny_09-16.jpg"; k = (n - 1) % 8
    return grid(os.path.join(CH, "new_faces_library/bodies_v2", sheet), 2, 4, k // 4, k % 4)


def png(path):
    im = cv2.imread(path, cv2.IMREAD_UNCHANGED)
    if im.ndim == 3 and im.shape[2] == 4:
        a = im[..., 3:4] / 255.; im = (im[..., :3] * a + 245 * (1 - a)).astype(np.uint8)
    return im


GH = lambda f, r, c: grid(os.path.join(CH, "gemini_hand_examples", f), 4, 4, r - 1, c - 1)
BF = lambda n: png(os.path.join(CH, "new_faces_library/benny", f"{n:02d}.png"))
DF = lambda n: png(os.path.join(CANON, "don_gemini/library_v2/faces/cut", f"{n}.png"))
ZOE = lambda: cv2.imread(os.path.join(CH, "npc_walkers/waitress/sheet_32a_picked.jpg"))[1000:1449, 1340:1700]
NONE = None

# (shot, frame, crop at 1080, who / job, library image or None, library label, verdict, note)
HF = [
    ("1.1", "1.1", (500, 860, 720, 1080), "Benny R hand: wave", lambda: benny_body(9), "benny body 9 (wave)", "OK", "5 fingers, open palm"),
    ("1.1", "1.1", (740, 780, 980, 1060), "Benny face: hopeful smile at us", lambda: BF(10), "benny face 10/11", "OK", "brows up, smile"),
    ("1.2", "1.2", (160, 880, 600, 1500), "Zoe hand (POV): phone_grip", NONE, "no Zoe hand cell", "NO ROW", "reads right (4 tips on bezel, thumb behind); needs a Gemini order for a POV phone cell"),
    ("1.3", "1.3", (330, 730, 580, 1140), "Don R hand: phone held up to show", lambda: GH("don_E_ceo.png", 1, 4), "don_E r1c4 (phone at ear)", "NO ROW", "grip reads (4 fingers, thumb); no 'phone shown at arm's length' cell"),
    ("1.3", "1.3", (560, 860, 840, 1200), "Zoe face: eyes on phone", ZOE, "waitress sheet 32a faces", "OK", "walk library is a Gemini cut-out"),
    ("2.1", "2.1", (540, 720, 780, 980), "Benny face: turns to Don", lambda: BF(2), "benny face 02", "OK", ""),
    ("4.2", "4.2", (300, 620, 880, 1100), "Benny face: eyes wide (pasted face 11)", lambda: BF(11), "benny face 11", "OK", "is the library cell"),
    ("4.3", "4.3", (160, 420, 900, 720), "Don both hands hanging", lambda: GH("don_D_basic.png", 1, 1), "don_D r1c1 (rest)", "OK", "5 fingers each"),
    ("4.4", "4.4", (440, 1060, 700, 1280), "Don R hand: offers pen (pinch)", lambda: GH("don_S_signing.png", 2, 4), "don_S r2c4 (hand over)", "OK", "pen between thumb and fingers"),
    ("4.4", "4.4", (300, 1700, 620, 1920), "Don L hand: card + strip", lambda: GH("don_S_signing.png", 4, 2), "don_S r4c2 (sheet held)", "OK", "in caption zone (y>720)"),
    ("4.4", "4.4", (560, 720, 780, 980), "Benny face: 'o', looks down", lambda: BF(23), "benny face 23", "OK", ""),
    ("5.1", "5.1", (0, 120, 1080, 1000), "Benny both hands: sign + hold paper", NONE, "no Benny signing cell", "MISMATCH", "long rolled sleeves (order asked short sleeve); same hands as 7.2: not Benny's; needs a Gemini order"),
    ("5.2a", "5.2a", (60, 700, 340, 1000), "Don face (profile) walking off", lambda: DF(64), "don face 64 WHISTLE (season plan)", "MISMATCH", "flat mouth, eye looks back (shot list: ahead); no profile cells in library"),
    ("5.2a", "5.2a", (260, 1160, 520, 1420), "Don R hand: card + strip", lambda: GH("don_W_walk.png", 3, 1), "don_W r3c1 (walk, carry)", "OK", ""),
    ("5.3", "5.3", (380, 320, 700, 660), "Benny face: watches strip go", lambda: BF(3), "benny face 03", "OK", ""),
    ("5.3", "5.3", (380, 700, 760, 900), "Benny hands on counter", lambda: benny_body(1), "benny body 1 (rest)", "NO ROW", "reads OK; no 'hands on a counter' cell (Don has one)"),
    ("6.2", "6.2", (380, 780, 620, 1000), "Client face: up at the TV", NONE, "no Client face library", "FLAG 305", "brows down to the nose, mouth down: reads cross, not absorbed; needs a Gemini face order"),
    ("6.2", "6.2", (300, 1120, 800, 1320), "Client hands on armrests", lambda: GH("client_D_basic.png", 1, 1), "client_D r1c1 (rest)", "OK", ""),
    ("6.2", "6.2", (600, 1240, 800, 1440), "Don both hands: roll", lambda: GH("don_S_signing.png", 4, 2), "don_S r4c2", "OK", ""),
    ("6.2", "6.2", (700, 1040, 900, 1240), "Don face: pleased at Client", lambda: DF(97), "don face 97 PLEASED", "PARTIAL", "not in the season table for E04; painted, not a library cut"),
    ("7.1", "7.1b", (260, 240, 800, 760), "Client face: eyes on TV (P10 all span)", NONE, "no Client face library", "FLAG 305", "same scowl on every frame 0.3-2.5 s"),
    ("7.1", "7.1b", (480, 1020, 920, 1440), "Client L hand takes pen; Don R hand holds end", lambda: GH("client_don_H_handover.png", 2, 1), "handover r2c1 (pen)", "PARTIAL", "Client covers the barrel palm-down, thumb hidden 1.7-2.5 s; Don's pinch OK"),
    ("7.1", "7.1b", (900, 1440, 1080, 1760), "Don L hand at frame edge", NONE, "-", "MISMATCH", "fingers alone at the right edge, rail + captions: reads as a hand on the desk with no arm"),
    ("7.2", "7.2b", (0, 120, 1080, 1000), "Client: signs + holds paper (P1 1.45-2.85 s)", lambda: GH("client_S_signing.png", 1, 4), "client_S r1c4", "PARTIAL", "fingers stable every 0.2 s; rolled long sleeves vs his T-shirt in 7.1; no ring/cuff (lesson 58)"),
    ("9.1", "9.1", (440, 780, 760, 1340), "Sofia face + spoon hand (code rig)", lambda: grid(os.path.join(CANON, "sofia_gemini/library_v1/sofia_mug_gemini_v1.png"), 1, 1, 0, 0), "sofia_mug (nearest)", "NO ROW", "code drawing; no spoon-flick Gemini row; style jump from the painted shots"),
    ("9.2", "9.2", (160, 560, 920, 1240), "Father face ON (code eyes)", lambda: grid(os.path.join(CANON, "father_gemini/library_v1/father_library_D_basic.png"), 4, 4, 0, 0), "father_D r1c1", "NO ROW", "code face by D79 pick 4 (watchers' pupils travel); conflicts with the 23 Dec rule"),
    ("9.3", "9.3", (840, 140, 1080, 500), "Sofia hand: spoon (code mitten)", lambda: png(os.path.join(CANON, "sofia_gemini/sofia_hands_cut.png")), "sofia_hands cut", "MISMATCH", "mitten, no fingers; Gemini Sofia hands exist"),
    ("10.2", "10.2", (400, 560, 1000, 1140), "Benny R hand: phone; L on chest; face", lambda: benny_body(6), "benny body 6 (bagel up)", "PARTIAL", "hands OK; his eyes look down at his chest, not at the phone"),
    ("10.3", "10.3", (140, 880, 700, 1500), "Benny hand (POV): phone_grip", NONE, "no Benny hand cell", "NO ROW", "reads right; cuff is a long sleeve (Benny short)"),
]


def put(im, text, x, y, w_chars, sc=0.55, col=(0, 0, 0), th=1):
    words, line, k = text.split(), "", 0
    for wd in words + [None]:
        if wd is None or len(line) + len(wd) + 1 > w_chars:
            cv2.putText(im, line, (x, y + 24 * k), 0, sc, col, th); k += 1; line = wd or ""
        else:
            line = (line + " " + wd).strip()


def fit(im, h, wmax):
    s = min(h / im.shape[0], wmax / im.shape[1]); im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
    out = np.full((h, wmax, 3), 255, np.uint8); y0, x0 = (h - im.shape[0]) // 2, (wmax - im.shape[1]) // 2
    out[y0:y0 + im.shape[0], x0:x0 + im.shape[1]] = im; return out


def hands_sheet():
    RH, rows = 240, []
    vc = {"OK": (40, 140, 40), "PARTIAL": (0, 140, 220), "MISMATCH": (0, 0, 210), "FLAG 305": (0, 0, 210), "NO ROW": (160, 60, 160)}
    head = np.full((60, 1660, 3), 255, np.uint8)
    cv2.putText(head, "E04 hands & faces vs Gemini libraries  |  shot / who-job | crop (full size) | library | verdict", (10, 40), 0, 0.8, (0, 0, 0), 2)
    rows.append(head)
    for sid, fr, b, who, lib, libl, ver, note in HF:
        im = cv2.imread(os.path.join(OUTD, "frames", f"{fr}.png"))
        txt = np.full((RH, 330, 3), 255, np.uint8)
        cv2.putText(txt, sid, (10, 40), 0, 1.1, (0, 0, 0), 2); put(txt, who, 10, 80, 26)
        crop = fit(im[b[1]:b[3], b[0]:b[2]], RH, 420)
        lim = fit(lib(), RH, 360) if lib else np.full((RH, 360, 3), 225, np.uint8)
        put(lim, libl, 8, RH - 30, 30, 0.5, (80, 80, 80))
        vt = np.full((RH, 550, 3), 255, np.uint8)
        cv2.putText(vt, ver, (10, 45), 0, 1.0, vc[ver], 2); put(vt, note, 10, 90, 42)
        row = np.hstack([txt, crop, lim, vt]); cv2.line(row, (0, RH - 1), (row.shape[1], RH - 1), (180, 180, 180), 1)
        rows.append(row)
    cv2.imwrite(os.path.join(OUTD, "hands_faces_v2.png"), np.vstack(rows))
    print("rows", len(HF))


if len(sys.argv) > 1 and sys.argv[1] == "hands" and __name__ == "__main__":
    hands_sheet()
