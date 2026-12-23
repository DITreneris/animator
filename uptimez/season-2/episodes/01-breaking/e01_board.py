"""E01 Breaking, stage 4-5: the board, one key per shot, built from the locked stage 3 assets (production plan §8).
Every studio frame goes through e01_screen (no "RUBY LOOKS AMAZING TODAY"); every TV in the office and the hall shows
the P5 studio (one Ruby). Keys are stills: motion, mouths and timing are for the motion tests.
  python3 e01_board.py   -> /home/claude/out/e01_board/<shot>.png (1080x1920) and /home/claude/out/e01_board_v1.png
Sources not in git (Tomas attached them): /home/claude/p4/p5_studio_v2_1080.mp4 (P5 in the studio),
/home/claude/p4/p4_cut_v1_1080.mp4 (P4), /home/claude/e01_src/bb_talkboard_v4.mp4 (E17)."""
import os
import sys
import numpy as np
import cv2
import cairo

HERE = os.path.dirname(os.path.abspath(__file__))
S2 = os.path.join(HERE, "../..")
sys.path.insert(0, HERE)
sys.argv = ["x", "/tmp/gem/p5_start_clean.png", "/tmp/offr"]
import e01_office_don as D          # first: its office import runs rv_poses (da_arms before hands_v4)
import e01_office_props as P
import e01_screen as SC

OUT = "/home/claude/out/e01_board"
P5 = "/home/claude/p4/p5_studio_v2_1080.mp4"
P4 = "/home/claude/p4/p4_cut_v1_1080.mp4"
E17 = "/home/claude/e01_src/bb_talkboard_v4.mp4"
KEY3 = os.path.join(S2, "runway/e01_wipe_key_gemini_v1.png")
KEY5 = os.path.join(S2, "runway/e01_sadly_key_gemini_v1.png")
HALL = os.path.join(S2, "split/gemini/e01_hall_sofia_s2_gemini_v1.png")
HALL_SMIRK = os.path.join(S2, "split/gemini/e01_hall_sofia_smirk_gemini_v1.png")   # v4: Gemini face only, pasted on HALL
KEY_REAL = os.path.join(S2, "runway/e01_realsmile_key_gemini_v2.png")              # v5: Ruby real smile, face on KEY3, colour matched (gemini_match)
OFFICE_TV = (154, 264, 772, 434)          # office TV picture (px): e01_office_props.TV_PIC x2
HALL_TV = (164, 274, 751, 422)            # hall TV picture (px): split D tv (57.7, 58.3, 214.6) through cam (165, 254.2, 1.75)


def frame(path, t):
    cap = cv2.VideoCapture(path); cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000)
    ok, f = cap.read()
    assert ok, (path, t)
    return f


def studio(img, kind="breaking", picture=None):
    """the studio wall screen in one of its states (e01_screen), always over the P5 frame's own box."""
    return SC.screen(kind, img, picture=picture)


def tv_pic(studio_frame, y0=240):
    return studio_frame[y0:y0 + 608]          # 16:9, the screen box and the two women (a TV shows the broadcast)


def tv_obit(studio_frame):
    """the broadcast as the office sees it in beats 6-7: the portrait box and Ruby's sad face, big enough to read on
    a phone (lesson 25): a 16:9 crop round the box and her face (the full width, y 272-880)."""
    return studio_frame[272:880, 0:1080]


def insert(pic, zoom_to=None):
    """the call screen as an insert, filling the frame (concept 9a: "Studio, the call screen"): the office through its
    call camera, big, with the LIVE CALL band; zoom_to (x0, y0, x1, y1) crops inside the picture (9b, the crop)."""
    p = pic if zoom_to is None else pic[zoom_to[1]:zoom_to[3], zoom_to[0]:zoom_to[2]]
    img = np.full((1920, 1080, 3), (34, 28, 26), np.uint8)
    h = int(1080 * p.shape[0] / p.shape[1])
    y = (1920 - h) // 2
    img[y:y + h] = cv2.resize(p, (1080, h), interpolation=cv2.INTER_AREA)
    return live_call(img, 40, y + 30)


def on_tv(img, box, pic):
    x, y, w, h = box
    out = img.copy()
    out[y:y + h, x:x + w] = cv2.resize(pic, (w, h), interpolation=cv2.INTER_AREA)
    return out


def card(img, text, x, y, size=34, bg=(0.99, 0.96, 0.88), fg=(0.10, 0.08, 0.08), bar=(0.80, 0.10, 0.16)):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920); c = cairo.Context(s)
    c.select_font_face("Inter", 0, 1); c.set_font_size(size)
    e = c.text_extents(text)
    c.set_source_rgb(*bg); c.rectangle(x, y, e.width + 44, size * 1.55); c.fill()
    c.set_source_rgb(*bar); c.rectangle(x, y, 9, size * 1.55); c.fill()
    c.set_source_rgb(*fg); c.move_to(x + 26, y + size * 1.12); c.show_text(text)
    a = np.ndarray((1920, 1080, 4), np.uint8, s.get_data()).astype(np.float32)
    al = a[..., 3:4] / 255.0
    return np.clip(img * (1 - al) + a[..., :3], 0, 255).astype(np.uint8)


def live_call(img, x=300, y=560):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920); c = cairo.Context(s)
    c.set_source_rgb(0.85, 0.08, 0.12); c.rectangle(x, y, 200, 46); c.fill()
    c.arc(x + 24, y + 23, 8, 0, 6.3); c.set_source_rgb(1, 1, 1); c.fill()
    c.select_font_face("Inter", 0, 1); c.set_font_size(26); c.move_to(x + 42, y + 33); c.show_text("LIVE CALL")
    a = np.ndarray((1920, 1080, 4), np.uint8, s.get_data()).astype(np.float32)
    al = a[..., 3:4] / 255.0
    return np.clip(img * (1 - al) + a[..., :3], 0, 255).astype(np.uint8)


# ---- v2 (21 Dec, cold test + R6): one picture depth. A TV never shows a frame that holds another screen ----------
def broadcast(studio_frame, y0=560, h=608, bug="LIVE"):
    """BROADCAST_FEED: the show as a TV carries it, a 16:9 cut of the two women below the studio wall screen (the
    screen ends at y ~500), chest up, with a small bug. Never the whole 9:16 master."""
    pic = studio_frame[y0:y0 + h].copy()
    return bug_mark(pic, bug)


def bug_mark(pic, text):
    if not text:
        return pic
    H, W = pic.shape[:2]
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    sz = H * 0.07
    c.select_font_face("Inter", 0, 1); c.set_font_size(sz)
    e = c.text_extents(text)
    x, y = W * 0.03, H * 0.05
    c.set_source_rgb(0.85, 0.08, 0.12); c.rectangle(x, y, e.width + sz * 1.6, sz * 1.5); c.fill()
    c.arc(x + sz * 0.5, y + sz * 0.75, sz * 0.22, 0, 6.3); c.set_source_rgb(1, 1, 1); c.fill()
    c.move_to(x + sz * 0.9, y + sz * 1.1); c.show_text(text)
    a = np.ndarray((H, W, 4), np.uint8, s.get_data()).astype(np.float32)
    al = a[..., 3:4] / 255.0
    return np.clip(pic * (1 - al) + a[..., :3], 0, 255).astype(np.uint8)


def obit_card(kind="DECEASED", W=1280, H=720):
    """6a's TV: only Don's obituary, a broadcast graphic of its own (R6 P0): black, the big portrait, white type."""
    img = np.full((H, W, 3), 14, np.uint8)
    por = SC.portrait()
    pw = int(W * 0.46); ph = int(por.shape[0] * pw / por.shape[1])
    px, py = int(W * 0.05), (H - ph) // 2
    img[py:py + ph, px:px + pw] = cv2.resize(por, (pw, ph), interpolation=cv2.INTER_AREA)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    x0 = px + pw + W * 0.05
    c.select_font_face("Inter", 0, 1)
    c.set_source_rgb(0.80, 0.08, 0.14); c.rectangle(x0, H * 0.30, W - x0 - W * 0.05, H * 0.22); c.fill()
    c.set_source_rgb(1, 1, 1); c.set_font_size(H * 0.11); c.move_to(x0 + W * 0.025, H * 0.455); c.show_text(kind)
    c.set_font_size(H * 0.10); c.move_to(x0 + W * 0.025, H * 0.67); c.show_text("DON · CEO")
    a = np.ndarray((H, W, 4), np.uint8, s.get_data()).astype(np.float32)
    al = a[..., 3:4] / 255.0
    return np.clip(img * (1 - al) + a[..., :3], 0, 255).astype(np.uint8)


def obit_full(kind="DECEASED", strike=None):
    """5b (Tomas 21 Dec "darom 5b"): the obituary as its own 9:16 insert, the same card as the office TV (6a), so
    the cut to the office reads as the same picture over a living Don. strike: the word crossed out above (MISSING)."""
    W, H = 1080, 1920
    img = np.full((H, W, 3), 14, np.uint8)
    por = SC.portrait()
    pw = 800; ph = int(por.shape[0] * pw / por.shape[1])
    px, py = (W - pw) // 2, 200                       # v7: all of it above y 1440 (G3: the bottom quarter is captions)
    img[py:py + ph, px:px + pw] = cv2.resize(por, (pw, ph), interpolation=cv2.INTER_CUBIC)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    c.select_font_face("Inter", 0, 1)
    c.set_source_rgb(1, 1, 1); c.set_line_width(6); c.rectangle(px, py, pw, ph); c.stroke()
    y = py + ph + 70
    if strike:
        c.set_font_size(64); e = c.text_extents(strike)
        c.set_source_rgb(0.6, 0.6, 0.6); c.move_to((W - e.width) / 2, y + 60); c.show_text(strike)
        c.set_source_rgb(0.80, 0.08, 0.14); c.set_line_width(9)
        c.move_to((W - e.width) / 2 - 16, y + 38); c.line_to((W + e.width) / 2 + 16, y + 30); c.stroke()
        y += 110
    c.set_font_size(130); e = c.text_extents(kind)
    c.set_source_rgb(0.80, 0.08, 0.14); c.rectangle((W - e.width) / 2 - 40, y, e.width + 80, 190); c.fill()
    c.set_source_rgb(1, 1, 1); c.move_to((W - e.width) / 2 - e.x_bearing, y + 145); c.show_text(kind)
    c.set_font_size(84); e = c.text_extents("DON · CEO")
    c.move_to((W - e.width) / 2 - e.x_bearing, y + 330); c.show_text("DON · CEO")
    a = np.ndarray((H, W, 4), np.uint8, s.get_data()).astype(np.float32)
    al = a[..., 3:4] / 255.0
    return np.clip(img * (1 - al) + a[..., :3], 0, 255).astype(np.uint8)


def push(img, box):
    """a camera push on a rendered frame (no prop moves): box (x0, y0, x1, y1) at 9:16, scaled to 1080x1920."""
    x0, y0, x1, y1 = box
    return cv2.resize(img[y0:y1, x0:x1], (1080, 1920), interpolation=cv2.INTER_CUBIC)


def split_call(top, call):
    """CALL on Ruby's show as a TV news split (R6: no black bands, no studio TV in the call): the show above
    (1080x800), the office call below (1080x1120)."""
    img = np.zeros((1920, 1080, 3), np.uint8)
    img[:800] = cv2.resize(top, (1080, 800), interpolation=cv2.INTER_AREA)
    img[800:] = cv2.resize(call, (1080, 1120), interpolation=cv2.INTER_AREA)
    img[796:804] = (245, 245, 245)
    return live_call(img, 40, 830)


def led_glow(img):
    g = img.copy()
    m = (img[..., 1] > 150) & (img[..., 0] < 120) & (img[..., 2] < 120)
    ys, xs = np.nonzero(m[1000:1500, 200:900])
    if len(xs):
        cx, cy = int(xs.mean()) + 200, int(ys.mean()) + 1000
        glow = np.zeros_like(g); cv2.circle(glow, (cx, cy), 40, (90, 255, 120), -1)
        g = cv2.add(g, (cv2.GaussianBlur(glow, (81, 81), 0) * 0.8).astype(np.uint8))
        cv2.circle(g, (cx, cy), 13, (150, 255, 170), -1)
    return g


def office(pose):
    return P.props(D.composite(pose)), P


def build():
    os.makedirs(OUT, exist_ok=True)
    k3, k5 = cv2.imread(KEY3), cv2.imread(KEY5)
    p5_hit = frame(P5, 1.4)
    p5_end = frame(P5, 3.9)
    p5_f0 = frame(P5, 0.0)
    e17 = frame(E17, 47.4)[250:567]
    keys = []
    keys.append(("1a", "0:01 Pam fires at the steam", studio(p5_hit)))
    hall_tv = on_tv(cv2.imread(HALL), HALL_TV, tv_pic(studio(p5_end)))
    keys.append(("1b", "the hall: \"Eww.\"", hall_tv))
    keys.append(("2a", "recap on Ruby's screen (E17)", studio(k3, "breaking", picture=e17)))
    k3m = studio(k3, "missing")
    keys.append(("3a", "\"Pam, how did you save two lives?\" / \"It was on my way out.\"", card(k3m, "PAM · OFFICE MANAGER", 560, 1290, 30)))
    keys.append(("4a", "the hall: \"Next week she'll want a raise.\" (the smirk)", on_tv(cv2.imread(HALL), HALL_TV, tv_pic(k3m))))
    k5d = studio(k5, "deceased")
    keys.append(("5a", "SADLY: MISSING -> DECEASED, \"Who could replace him?\"", k5d))
    o_wave, P = office("wave")
    keys.append(("6a", "the reveal: Don waves at his own obituary", on_tv(o_wave, OFFICE_TV, tv_obit(k5d))))
    o_open, _ = office("open")
    keys.append(("7a", "\"You can keep my chair.\" (the nameplate tap)", on_tv(o_open, OFFICE_TV, tv_obit(k5d))))
    o_stand, _ = office("stand")
    keys.append(("7b", "\"You're welcome.\" (the glance at Father)", on_tv(o_stand, OFFICE_TV, tv_obit(k5d))))
    keys.append(("8a", "\"Joining us live...\" the office TV breaks up", P.break_up(on_tv(o_stand, OFFICE_TV, tv_pic(k3m)), 1.0)))
    keys.append(("8b", "the remote fix (Runway P4): \"Now.\"", frame(P4, 0.6)))
    call = o_wave[560:1700, 0:1080]                       # the office through its call camera: Don leans in, waving
    keys.append(("9a", "the call screen: Don leans in, \"Hi, Dad!\"; Pam freezes", insert(call, (0, 0, 920, 1140))))
    keys.append(("9b", "\"A little tighter, please.\" the call zooms: Don is out", insert(call, (330, 60, 1010, 1000))))
    rc = cv2.resize(k3[520:1180, 0:560], (1080, 1273), interpolation=cv2.INTER_CUBIC)
    r9 = np.full((1920, 1080, 3), 40, np.uint8); r9[323:323 + 1273] = rc
    keys.append(("9c", "Ruby, close: the sweet smile, \"Perfect.\"", r9))
    tight = cv2.resize(call[120:900, 300:1060], (1080, 1108))[200:808]
    keys.append(("9d", "the office TV: only the Client; Father watches the TV", on_tv(o_stand, OFFICE_TV, tight)))
    keys.append(("10a", "the loop: clean Ruby lifts the mug = frame 0", studio(p5_f0)))
    for sid, _, img in keys:
        cv2.imwrite(f"{OUT}/{sid}.png", img)
    W, H = 270, 480
    tiles = []
    for sid, lab, img in keys:
        t = cv2.resize(img, (W, H), interpolation=cv2.INTER_AREA)
        b = np.full((64, W, 3), 255, np.uint8)
        cv2.putText(b, sid, (6, 22), 0, 0.65, (0, 0, 0), 2)
        words, line, yy = lab.split(" "), "", 42
        for w in words:
            if len(line + w) > 36:
                cv2.putText(b, line, (6, yy), 0, 0.38, (40, 40, 40), 1); line = ""; yy += 16
            line += w + " "
        cv2.putText(b, line, (6, yy), 0, 0.38, (40, 40, 40), 1)
        tiles.append(np.vstack([b, t]))
    while len(tiles) % 5:
        tiles.append(np.full_like(tiles[0], 240))
    rows = [np.hstack(tiles[i:i + 5]) for i in range(0, len(tiles), 5)]
    cv2.imwrite("/home/claude/out/e01_board_v1.png", np.vstack(rows))
    return keys


def build_v2():
    """board v2: cold test (21 Dec, 3 viewers) + R6, Tomas "improve"."""
    os.makedirs(OUT + "_v2", exist_ok=True)
    k3, k5 = cv2.imread(KEY3), cv2.imread(KEY5)
    p5_hit, p5_f0 = frame(P5, 1.4), frame(P5, 0.0)
    e17 = frame(E17, 47.4)[250:567]
    hall = cv2.imread(HALL)
    keys = []
    keys.append(("1a", "0:01 Pam fires at the steam", studio(p5_hit)))
    keys.append(("1b", "the hall TV (broadcast cut, no screen in it): \"Eww.\"", on_tv(hall, HALL_TV, broadcast(p5_hit))))
    keys.append(("2a", "recap on Ruby's screen (E17)", studio(k3, "breaking", picture=e17)))
    k3m = studio(k3, "missing")
    keys.append(("3a", "\"Pam, how did you save two lives?\" (strap under Pam)", card(k3m, "PAM · OFFICE MANAGER", 470, 1388, 28)))
    keys.append(("4a", "the hall: \"Next week she'll want a raise.\" (the smirk)", on_tv(cv2.imread(HALL_SMIRK), HALL_TV, broadcast(k3))))
    k5d = studio(k5, "deceased")
    keys.append(("5a", "SADLY: MISSING -> DECEASED, \"Who could replace him?\"", k5d))
    keys.append(("5b", "CUT: the obituary, full screen (0.6 s; MISSING struck, DECEASED)", obit_full(strike="MISSING")))
    import dh_cast as dc
    D.FATHER_LOOK[0] = (-1.0, -2.8)                    # Father's eyes up at the TV (v1, v2: 0/3; motion re-test: v3 higher)
    dc.FATHER_LID[0] = 3                               # the lids up, so the pupils show the look on a phone
    o_wave, P = office("wave")
    o_open, _ = office("open")
    o_stand, _ = office("stand")
    obit = obit_card()
    keys.append(("6a", "the reveal: the TV holds only his obituary; Don waves under it", on_tv(o_wave, OFFICE_TV, obit)))
    CLOSE = (0, 576, 756, 1920)                         # 7a: 1.43x on Don and the Client; Father out (G3 rail) and the TV text out (G3: signs whole or out):
    #                                                   G3, his face would sit in the button rail); nameplate in
    keys.append(("7a", "\"You can keep my chair.\" closer: the nameplate tap", push(on_tv(o_open, OFFICE_TV, obit), CLOSE)))
    keys.append(("7b", "\"You're welcome.\" the glance; Father watches the TV (wide: a push puts Father in the rail)", on_tv(o_stand, OFFICE_TV, obit)))
    keys.append(("8a", "\"Joining us live...\" the TV's obituary breaks up", P.break_up(on_tv(o_stand, OFFICE_TV, obit), 1.0)))
    r9 = cv2.resize(studio(k3)[520:1409, 0:500], (1080, 1920), interpolation=cv2.INTER_CUBIC)   # Ruby close, below the box
    keys.append(("8b", "Ruby asks: \"Is everything under control?\" (motion test: the question gets its own shot)", r9))
    keys.append(("8c", "the Client opens the remote (P4 at its own speed, 1.2 s)", frame(P4, 0.3)))
    keys.append(("8d", "click: \"Now.\" the remote's light comes on (P4 end)", led_glow(frame(P4, 1.0))))
    o_live = on_tv(o_stand, OFFICE_TV, broadcast(p5_f0, bug="LIVE CALL"))
    keys.append(("8e", "...and the office TV is back: Ruby, LIVE CALL", o_live))
    kr = studio(cv2.imread(KEY_REAL))
    keys.append(("8f", "Ruby, close: the real smile (\"Now.\" -> the new CEO is on)", cv2.resize(kr[520:1409, 0:500], (1080, 1920), interpolation=cv2.INTER_CUBIC)))
    show = broadcast(k3, y0=520, h=800, bug=None)       # the show above the call (Pam freezes)
    call = o_wave[720:1840]                             # the office through its call camera, below the TV
    keys.append(("9a", "the call on the show: Don leans in, \"Hi, Dad!\"; Pam freezes", split_call(show, call)))
    keys.append(("9b", "Ruby asks: \"A little tighter, please.\" (she is the cause)", r9))
    keys.append(("9c", "the call pushes in: Don out, his hand last (Tomas: no half hand at the end)", split_call(show, o_wave[790:1443, 450:1080])))
    keys.append(("9d", "Ruby, close: the sweet smile, \"Perfect.\"", r9))
    client_only = bug_mark(o_stand[790:1026, 330:750].copy(), "LIVE CALL")
    keys.append(("9e", "the office TV: only the Client; Don waves, Father watches", on_tv(o_wave, OFFICE_TV, client_only)))
    keys.append(("10a", "the loop: clean Ruby lifts the mug = frame 0", studio(p5_f0)))
    D.FATHER_LOOK[0] = None; dc.FATHER_LID[0] = None
    for sid, _, img in keys:
        cv2.imwrite(f"{OUT}_v2/{sid}.png", img)
    sheet(keys, "/home/claude/out/e01_board_v8.png")
    sm = [np.pad(cv2.resize(img, (150, 267), interpolation=cv2.INTER_AREA), ((20, 4), (4, 4), (0, 0)), constant_values=255)
          for _, _, img in keys]
    for i, (sid, _, _) in enumerate(keys):
        cv2.putText(sm[i], sid, (6, 15), 0, 0.45, (0, 0, 0), 1)
    while len(sm) % 10:
        sm.append(np.full_like(sm[0], 240))
    cv2.imwrite("/home/claude/out/e01_board_v8_150.png", np.vstack([np.hstack(sm[i:i + 10]) for i in range(0, len(sm), 10)]))
    return keys


def sheet(keys, path):
    W, H = 270, 480
    tiles = []
    for sid, lab, img in keys:
        t = cv2.resize(img, (W, H), interpolation=cv2.INTER_AREA)
        b = np.full((64, W, 3), 255, np.uint8)
        cv2.putText(b, sid, (6, 22), 0, 0.65, (0, 0, 0), 2)
        words, line, yy = lab.split(" "), "", 42
        for w in words:
            if len(line + w) > 36:
                cv2.putText(b, line, (6, yy), 0, 0.38, (40, 40, 40), 1); line = ""; yy += 16
            line += w + " "
        cv2.putText(b, line, (6, yy), 0, 0.38, (40, 40, 40), 1)
        tiles.append(np.vstack([b, t]))
    while len(tiles) % 5:
        tiles.append(np.full_like(tiles[0], 240))
    cv2.imwrite(path, np.vstack([np.hstack(tiles[i:i + 5]) for i in range(0, len(tiles), 5)]))


if __name__ == "__main__":
    build_v2() if "v1" not in sys.argv[1:] else build()
