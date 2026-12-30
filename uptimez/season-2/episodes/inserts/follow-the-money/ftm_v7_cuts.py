"""FtM v7 (26-27 Dec /grill-me: Gemini poses + cutting on action, version A for the office and the club).

The office: out of the TV onto 16a (Father points at Cain, "Visit him."), the Client's eyes (16b), "Be polite." (16c),
the handshake insert (16d), the bag pushed and grabbed (16e), the Client rises (16f), stands (16g), walks out (16h).
The club A part (the report, before the zoom into the TV): "He was polite." (17a), Father's counting (17b) under the
start of "Very polite.", the rest of the line on 17d (the mimed handshake), then the counting stops (17c).
"Good." is 17f (the clink). Shot sizes change at every cut; spoken shots swap three painted mouths by viseme.
Crops are 9:16 regions at 1080 (x, y, w, h); the board ftm_v7_board.py shows the same shots."""
import numpy as np, cv2
import gemini_talk as GT
import ftm_bubbles_v1 as B
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "running-gags"))
import client_walks as CW
import ftm_alive_v3 as A3

FPS, SR, W, H = 30, 48000, 1080, 1920
O, C = "office/ftm16/", "club/ftm17/"
TV_RECT = (154, 264, 926, 699)
OPEN, HALF = set("AO"), set("CEU")              # viseme -> painted mouth; rest, M, F -> closed


def reg(x, y, w):
    """a 9:16 crop from fractions of the frame (y clamped so the crop stays inside)."""
    cw, ch = int(w * W), int(w * H)
    return (int(x * W), min(int(y * H), H - ch), cw, ch)


FULL = (0, 0, W, H)
# office: (id, closed, half, open or None, region, seconds, line, bubble)
OFFICE = [
    ("16a", O + "16a_mouth_closed.jpg", O + "16a_mouth_half.jpg", O + "16a_mouth_open.jpg", FULL, 1.5, "LINE1",
     dict(head=(185, 1002, 100), mouth=(205, 1046), place="below", chin=(210, 1072),
          avoid=[(250, 780, 420, 1000), (20, 1260, 300, 1400), TV_RECT], others=[(540, 960, 100)])),
    ("16b", O + "16a_pick.jpg", None, None, reg(0.33, 0.36, 0.36), 0.5, None, None),
    ("16c", O + "16c_mouth_closed.jpg", O + "16c_mouth_half.jpg", O + "16c_mouth_open.jpg", reg(0.0, 0.32, 0.75), 1.3,
     "Be polite.", dict(head=(181, 1002, 100), mouth=(201, 1048), place="below", chin=(206, 1076),
                        avoid=[(290, 1150, 560, 1300), (120, 1280, 460, 1400), TV_RECT], others=[(540, 950, 100)])),
    ("16d", O + "16d_pick.jpg", None, None, FULL, 0.6, None, None),
]
SFX = []          # (base, t, kind, arg): base "office" | "club" | "good" | "cu", t in s from that base (27 Dec sound pass)
LINE_AT = 0.35                                   # the line starts this far into its shot
# 27 Dec, Tomas's D/E takes: Father's arm rises and jabs on "VI-sit", the handshake pumps on "Be polite."
# (t0, t1, file, whole): whole=True shows the take as drawn (no line then); otherwise only where it differs from the
# shot's own drawing, Father's face (and its talking mouth) kept.
DAD_FACE = (110, 920, 275, 1105)
BEATS = {"16a": [(0.00, 0.20, "16a_D1_take2.jpg", False), (0.38, 0.62, "16a_D2_take1.jpg", False)],
         "16c": [(0.00, 0.27, "16c_E1_take1_lean.jpg", True), (0.55, 0.75, "16c_E2_take1.jpg", False),
                 (0.95, 1.15, "16c_E2_take1.jpg", False)]}
# 27 Dec (Tomas: "Dad and the Client shake hands twice in 0.5 s"): ONE handshake. The lean-in clasp at the start and
# the clasp-release-clasp on "Be polite." made three; now the hands reach (the shot's own drawing), clasp once at
# 0.55 s and hold it into the hands insert (16d), which carries the same clasp.
if os.environ.get("FTM_RHYTHM", "1") == "1":
    BEATS["16c"] = [(0.55, 9.0, "16c_E2_take1.jpg", False)]
    # 27 Dec (Tomas: "why is the office still 43 % frozen?"): after "Visit him." the shot held Father's raised arm
    # and the Client looking up for 0.5 s with only breathing. Now Father lowers his arm and the Client turns his
    # eyes from the TV to him (his D1 drawing), as a beat, not a hold.
    BEATS["16a"] = BEATS["16a"] + [(1.02, 9.0, "16a_D1_take2.jpg", False)]
TV_SHOTS = {"16a", "16b", "16c", "16e", "16f", "16g", "16h"}
# measured on /tmp/faces_grid.png (27 Dec): the Client's face, Father's face, the hands/lamp/money under them
CLUB_BUB = dict(head=(214, 1111, 120), mouth=(228, 1159), place="below", chin=(232, 1189),
                avoid=[(330, 1250, 470, 1400), (130, 1320, 420, 1400)], others=[(499, 1100, 120)])
CLUB_BUB_D = dict(head=(203, 1111, 120), mouth=(215, 1165), place="below", chin=(220, 1205),
                  avoid=[(330, 1250, 470, 1400)], others=[(488, 1100, 120)])
GOOD_BUB = dict(head=(530, 1111, 120), mouth=(538, 1189), place="below", chin=(540, 1205),
                avoid=[(575, 1300, 800, 1420)], others=[(197, 1111, 120)])
# the people sit at y 900-1450 of the 1920 stills: crops tighter than the board's, so faces fill the frame
R17A = (0, 520, 700, 1244)
R17D = reg(0.0, 0.42, 0.50)
R17C = FULL
R17F = (100, 640, 640, 1138)


def mouth_of(code):
    return 2 if code in OPEN else (1 if code in HALF else 0)


def office(L, office_with, zoom_out, tv, father_line, line1, zoom_n):
    """frames, events [(t, 'father', text)], faults {text: faults}."""
    frames, events, faults = [], [], {}
    t0 = 0.0
    SFX[:] = [e for e in SFX if e[0] != "office"]
    for k, (sid, fc, fh, fo, region, sec, line, bub) in enumerate(OFFICE):
        n = int(round(sec * FPS))
        pics = [L(p) for p in (fc, fh, fo) if p]
        if sid in TV_SHOTS:
            pics = [office_with(p, tv) for p in pics]
        beats = [(a, b, L(O + f), w) for a, b, f, w in BEATS.get(sid, [])]
        if k == 0:                                   # out of the TV, landing on Father pointing at it
            first = next((im for a, b, im, w in beats if a == 0.0), L(fc))
            out = zoom_out(first, tv, zoom_n, 0)
            frames += out; t0 += len(out) / FPS
        if line:
            txt = line1 if line == "LINE1" else line
            take = np.asarray(father_line(txt), np.float64)
            codes = GT.viseme_codes(take, txt, LINE_AT, n)
            ln = B.Line(txt, **bub); t_off = LINE_AT + len(take) / SR + 1 / FPS
            bcache = {}
            for i, c in enumerate(codes):
                pic, tt = pics[mouth_of(c)], i / FPS
                for bi, (a, b, im, whole) in enumerate(beats):
                    if a <= tt < b:
                        key = (bi, mouth_of(c))
                        if key not in bcache:
                            imt = office_with(im, tv) if sid in TV_SHOTS else im
                            bcache[key] = imt if whole else over_plate(pic, imt, keep=DAD_FACE)
                        pic = bcache[key]
                pic = A3.alive(pic, "office", t0 + i / FPS, nods=(t0 + LINE_AT + 0.1,))   # breathing, sway, his nod
                fr = B.push(pic, region, 1.0)
                if LINE_AT <= i / FPS <= t_off:
                    fr = ln.draw(fr, region, 1.0)
                frames.append(fr)
            events.append((t0 + LINE_AT, "father", txt)); faults[txt] = ln.faults
        else:
            if A3.ON and sid != "16d":                   # the held wide (16b) breathes too; 16d is the hands insert
                frames += [B.push(A3.alive(pics[0], "office", t0 + i / FPS), region, 1.0) for i in range(n)]
            elif A3.ON and sid == "16d":                 # the one handshake: the clasped hands pump down and up once
                frames += [B.push(A3.pump(pics[0], (540, 990, 330, 170), 16.0, i / max(1, n - 1)), region, 1.0)
                           for i in range(n)]
            else:
                fr = B.push(pics[0], region, 1.0)
                frames += [fr] * n
            if sid == "16d":
                SFX.append(("office", t0 + 0.04, "slap", None))
        t0 += n / FPS
    a_t = [0.0]
    for _, k in ACTION:
        a_t.append(a_t[-1] + k / FPS)
    SFX.append(("office", t0 + a_t[0] + 0.03, "push", None))      # the bag slides across the desk
    SFX.append(("office", t0 + a_t[1] + 0.02, "grab", None))      # his fist on the handle
    SFX.append(("office", t0 + a_t[2] + 0.05, "chair", None))     # the chair as he rises
    walk0 = t0 + a_t[-1]
    for ft in walk_footfalls(EXIT_N):
        SFX.append(("office", walk0 + ft, "step", None))
    frames += action(L, office_with, tv)               # 27 Dec: push, grab, rise, walk out as one animated shot
    return frames, events, faults


CLIENT_FACE = (120, 1000, 320, 1215)
# 27 Dec (Tomas: "0:27 the Client's frames doubled"): keeping only his face from the talking drawing let the gesture
# takes bring their own head, hair and ear around it, a little off: two heads. Now his whole head, body and the
# table left of x 370 stay the talking drawing's; the takes bring only the gesturing arm and hand on the right.
CLIENT_KEEP = (0, 0, 370, 1920)     # his face in 17a/17d: the talking mouths stay, his arm comes from the takes
GESTURE = ["17a_take1", "17a_take3", "17a_take4", "17a_take3"]   # his hand while he reports, a drawing every 5 frames
COUNT = ["17b_take2", "17b_take1", "17b_take3", "17b_take1"]     # Father counting: a drawing every 4 frames


def reg_to(ref, img):
    """register img to ref by translation (17b take1/take3 were drawn a few px off)."""
    a = cv2.cvtColor(ref, cv2.COLOR_BGR2GRAY).astype(np.float32); b = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32)
    w = np.eye(2, 3, dtype=np.float32)
    try:
        _, w = cv2.findTransformECC(a, b, w, cv2.MOTION_TRANSLATION, (3, 100, 1e-5), None, 5)
    except cv2.error:
        return img
    return cv2.warpAffine(img, w, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)


GEST_SEQ = [(0, 12), (1, 3), (2, 12), (1, 3)]   # RHYTHM: (gesture drawing, frames): keys held, the turns on 3s
NUDGE = 7                                        # px: the camera nudges as the drawing changes (alternating sides)


def gest_index(i):
    if not RHYTHM:
        return (i // 5) % len(GESTURE), False
    cyc = sum(k for _, k in GEST_SEQ); j = i % cyc
    for g, k in GEST_SEQ:
        if j < k:
            return g, False
        j -= k


def swaps_of(n, idx):
    """frames where the drawing index changes."""
    return [i for i in range(1, n) if idx(i) != idx(i - 1)]


def nudge(region, i, swaps):
    """shift the crop a few px around each change, eased over 4 frames centred on it, alternating left and right."""
    if not RHYTHM:
        return region
    dx = 0.0
    for k, sw in enumerate(swaps):
        u = max(0.0, min(1.0, (i - sw + 2) / 4)); u = u * u * (3 - 2 * u)
        dx += (NUDGE if k % 2 == 0 else -NUDGE) * u
    return (int(round(region[0] + dx)),) + tuple(region[1:])


_FLICK = {}


def count_flick(img, i, i0, i1):
    """RHYTHM: Father counting on one held painting: a slow push in, and the hands with the bills flick up and down
    on 3s (a vertical displacement, full on the hands, fading to nothing at the frame's edges and the lamp)."""
    if "w" not in _FLICK:
        w = np.zeros((H, W), np.float32)
        cv2.ellipse(w, (540, 1000), (400, 340), 0, 0, 360, 1.0, -1)
        _FLICK["w"] = cv2.GaussianBlur(w, (0, 0), 60)
        _FLICK["yy"], _FLICK["xx"] = np.mgrid[0:H, 0:W].astype(np.float32)
    k = (i - i0) // 3
    dy = (7.0 if k % 2 == 0 else -3.0) * _FLICK["w"]
    fr = cv2.remap(img, _FLICK["xx"], _FLICK["yy"] + dy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    u = (i - i0) / max(1, i1 - i0)
    z = 1.0 + 0.05 * u
    cw, ch = W / z, H / z
    reg = (int((W - cw) / 2), int((H - ch) * 0.6), int(cw), int(ch))
    return B.push(fr, reg, 1.0)


def club_a(L, n_a, c1, c2, t_c1, t_c2):
    """the club report before the zoom into the TV: n_a frames, and the two lines' faults."""
    p17a = [L(C + f) for f in ("17a_mouth_closed.jpg", "17a_mouth_half.jpg", "17a_mouth_open.jpg")]
    p17d = [L(C + f) for f in ("17d_mouth_closed.jpg", "17d_mouth_half.jpg", "17d_mouth_open.jpg")]
    gest = [L(C + f + ".jpg") for f in GESTURE]
    cnt_ref = L(C + "17b_take2.jpg")
    count = [over_plate(cnt_ref, reg_to(cnt_ref, L(C + f + ".jpg"))) for f in COUNT]
    cu_stop = over_plate(cnt_ref, L(C + "17c_take1.jpg"))
    e1, e2 = t_c1 + len(c1) / SR, t_c2 + len(c2) / SR
    cut1 = e1 + 0.12                                 # 17a -> 17b (the counting) after his first line
    cut2 = t_c2 + 0.25                               # 17b -> 17d under "Very polite."
    cut3 = min(e2 + 0.15, n_a / FPS - 0.35)          # 17d -> 17c (the counting stops)
    k1 = GT.viseme_codes(c1, "He was polite.", t_c1, n_a)
    k2 = GT.viseme_codes(c2, "Very polite.", t_c2, n_a)
    l1, l2 = B.Line("He was polite.", **CLUB_BUB), B.Line("Very polite.", **CLUB_BUB_D)
    SFX[:] = [e for e in SFX if e[0] not in ("club", "good", "cu")]
    SFX.append(("club", cut1, "riffle", cut2 - cut1))
    SFX.append(("club", cut3 + 0.03, "tap", None))                  # the counting stops: the stack set down
    out, cache = [], {}
    # no nudge while his bubble is up: the box must stay still for the whole line
    g_swaps = [sw for sw in swaps_of(n_a, lambda i: gest_index(i)[0])
               if sw / FPS < cut1 and not (t_c1 - 0.1 <= sw / FPS <= e1 + 0.1)]
    for i in range(n_a):
        t = i / FPS
        if t < cut1:                                 # he talks and his hand works: mouths x gesture drawings
            mk, gk = mouth_of(k1[i]), gest_index(i)[0]
            if (mk, gk) not in cache:
                cache[(mk, gk)] = over_plate(p17a[mk], gest[gk], keep=CLIENT_KEEP)
            rg = nudge(R17A, i, g_swaps)
            fr = B.push(A3.alive(cache[(mk, gk)], "club_a", t), rg, 1.0)
            if t_c1 <= t <= e1 + 1 / FPS:
                fr = l1.draw(fr, rg, 1.0)
        elif t < cut2:
            if RHYTHM:                               # one painting held (the three takes are framed differently:
                fr = count_flick(count[0], i, int(cut1 * FPS), int(cut2 * FPS))   # swapping them strobed)
            else:
                fr = count[(i // 4) % len(count)]
        elif t < cut3:
            fr = B.push(A3.alive(p17d[mouth_of(k2[i])], "club_d", t, nods=(t_c2 + 0.1,), nod_who=1), R17D, 1.0)
            if t <= e2 + 1 / FPS:
                fr = l2.draw(fr, R17D, 1.0)
        else:
            fr = cu_stop
        out.append(fr)
    return out, {"He was polite.": l1.faults, "Very polite.": l2.faults}


SIP_RECT = (352, 860, 730, 1430)


def paste_rect(base, src, rect, feather=10):
    x0, y0, x1, y1 = rect
    m = np.zeros(base.shape[:2], np.float32); m[y0:y1, x0:x1] = 1
    m = cv2.GaussianBlur(m, (0, 0), feather)[..., None]
    return (src * m + base * (1 - m)).astype(np.uint8)


def good(L, n, t_line, line_len, push_t=0.8):
    """'Good.' and the clink (17f), n frames from the cut out of the TV: a push from the whole booth in to the two
    faces (0-push_t s), held while the line is spoken so the box stays still."""
    raw = L(C + "17f_pick.jpg"); pre = over_plate(raw, L(C + "17f_take2.jpg"))   # the glasses meet on the word
    # 27 Dec, Tomas's F takes: after "Good." Father lifts the glass (F1) and sips (F2, from his two-panel sheet,
    # scaled onto the base by ECC); only Father's part of each picture is taken
    sip1 = paste_rect(raw, L(C + "17f_F1_take1.jpg"), SIP_RECT)
    sip2 = paste_rect(raw, L(C + "17f_F2_from_sheet.png"), SIP_RECT)
    gl = B.Line("Good.", **GOOD_BUB)
    SFX.append(("good", t_line + line_len + 0.40, "sip", None))
    out = []
    for i in range(n):
        t = i / FPS; u = min(1.0, t / push_t); u = u * u * (3 - 2 * u)
        rg = tuple(int(round(a + (b - a) * u)) for a, b in zip(FULL, R17F))
        e = t_line + line_len
        pic = pre if t < t_line + 0.35 else (raw if t < e + 0.12 else (sip1 if t < e + 0.37 else sip2))
        fr = B.push(A3.alive(pic, "good", t), rg, 1.0)
        if t_line <= t <= t_line + line_len + 1 / FPS:
            fr = gl.draw(fr, R17F, 1.0)
        out.append(fr)
    return out, gl.faults


# 27 Dec (Tomas: "a presentation, not animation"): the push, grab, rise and exit as ONE shot drawn from his takes.
# The takes register to 16c within 0.3 px, so every drawing is laid over the 16c plate only where it differs from it
# (the Client, the bag, Father's arm): the room, the TV and the desk never boil. Drawings change on 4-6 frames, the
# camera pulls out from the medium shot as he rises so the walk out stays in frame.
ACTION = [("16e_take1", 6), ("16e_take2", 5), ("16f_take4", 5), ("16f_take7", 4), ("16f_take3", 4),
          ("16f_take6", 6), ("16f_take2", 6), ("16h_exit_pick", 4)]
# 27 Dec (Tomas: "lauzyti kadrai", picks 1 + 2): one rhythm. Key poses held >= 0.4 s, the action between them on 3s
# (as his own street clips), and the camera moves fast exactly while the drawings change, so the eye reads motion
# instead of jumps. FTM_RHYTHM=0 draws as before.
RHYTHM = os.environ.get("FTM_RHYTHM", "1") == "1"
if RHYTHM:
    ACTION = [("16e_take1", 12), ("16e_take2", 3), ("16f_take4", 3), ("16f_take7", 3), ("16f_take3", 3),
              ("16f_take6", 3), ("16f_take2", 3), ("16h_exit_pick", 3)]   # (27 Dec: no freeze before the walk)
ACTION_CAM = (11, 34) if RHYTHM else None   # the pull-out runs over the drawing changes, not over the whole shot
EXIT_N = 40                      # then he walks out on the right on the side cycle
WALK_START, WALK_H, DESK_Y = (815, 1450), 655, 1280   # 16h: head 150 px wide (cycle 170 at 742 tall); belt at 1160 as 16f take6 (Tomas: he walked raised over the desk at 1400)
EMPTY_RECT = (560, 600, 1080, 1280)   # the empty room above the desk: 16f_take5's chair + 16c's bare wall
ACTION_REG0, ACTION_REG1 = reg(0.05, 0.33, 0.80), FULL


def over_plate(plate, img, thr=18, grow=9, keep=None):
    """img laid over plate only where it differs (keep: a rect (x0,y0,x1,y1) that stays the plate's)."""
    d = cv2.absdiff(cv2.GaussianBlur(plate, (5, 5), 0), cv2.GaussianBlur(img, (5, 5), 0)).max(2)
    m = (d > thr).astype(np.uint8) * 255
    if keep:
        m[keep[1]:keep[3], keep[0]:keep[2]] = 0
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    m = cv2.dilate(m, np.ones((grow, grow), np.uint8))
    a = cv2.GaussianBlur(m, (0, 0), 4).astype(np.float32)[..., None] / 255.0
    return (img * a + plate * (1 - a)).astype(np.uint8)


def action(L, office_with, tv):
    plate = office_with(L(O + "16c_pick.jpg"), tv)
    draws, n = [], sum(k for _, k in ACTION)
    for f, k in ACTION:
        im = over_plate(plate, office_with(L(O + f + ".jpg"), tv))
        draws += [im] * k
    # the walk out: the 16h figure (where 16h differs from an empty room) slides right over the empty room
    x0, y0, x1, y1 = EMPTY_RECT
    last = draws[-1]; empty = last.copy()
    empty[y0:y1, x0:800] = office_with(L(O + "16f_take5.jpg"), tv)[y0:y1, x0:800]   # the empty chair
    empty[y0:1330, 800:x1] = plate[y0:1330, 800:x1]       # (to 1330: 16h's bag hangs over the desk edge)           # right of the chair: 16c has bare wall there (take5's
                                                          # foreground walker stands in it)
    # the desk's own top outline per column (1301 at 1080; Tomas 27 Dec: a straight cut at 1280 left him sliced
    # off in the air above the desk)
    g = cv2.cvtColor(empty, cv2.COLOR_BGR2GRAY)[1288:1322]
    top = np.full(W, 1301)
    for x in range(W):
        dk = np.where(g[:, x] < 80)[0]
        if len(dk):
            top[x] = 1288 + dk[0]
    desk = (np.arange(H)[:, None] >= top[None, :]).astype(np.float32)[..., None]
    for j in range(EXIT_N):                              # Tomas 27 Dec: his reusable walk (running-gags/client_walks,
        img = empty.copy(); t = j / FPS                  # side cycle), behind the desk: the desk front goes back over
        foot = CW.path("side", t, WALK_START, WALK_H)
        CW.over(img, "side", t, foot, WALK_H)
        img = (img * (1 - desk) + empty * desk).astype(np.uint8)
        draws.append(img)
    n = len(draws)
    out = []
    for i, im in enumerate(draws):
        if i < ACTION[0][1]:                             # 27 Dec: the first key pose breathes while it is held
            im = A3.alive(im, "office", i / FPS)
        if ACTION_CAM:
            u = max(0.0, min(1.0, (i - ACTION_CAM[0]) / (ACTION_CAM[1] - ACTION_CAM[0])))
        else:
            u = max(0.0, min(1.0, (i - 10) / (n - 22)))
        u = u * u * (3 - 2 * u)
        rg = tuple(int(round(a + (b - a) * u)) for a, b in zip(ACTION_REG0, ACTION_REG1))
        out.append(B.push(im, rg, 1.0))
    return out


# 27 Dec: the wine in 17e (Father's glass close-up) rocks after the 5,000 lands: the surface tilts and settles.
# Only the glass's flat fills change (the empty bowl, the wine, the white surface line); outlines, hand and the
# wine's highlight streak stay as painted. Colours measured on the still (BGR).
WINE_ROI = (360, 315, 722, 645)
EMPTY_C, WINE_C, SURF_C = np.array([165, 156, 198]), np.array([22, 2, 100]), np.array([240, 234, 240])
SURF_Y, SURF_HALF = 442, 7


def wine_slosh(img, t, amp=16.0, period=0.45, decay=0.6):
    x0, y0, x1, y1 = WINE_ROI
    roi = img[y0:y1, x0:x1].astype(np.int16)
    near = lambda c, tol=28: (np.abs(roi - c).max(2) <= tol)
    fill = near(EMPTY_C) | near(WINE_C) | (near(SURF_C, 20) & (np.abs(np.arange(y0, y1) - SURF_Y) <= 14)[:, None])
    # the old surface band (white line and its dark anti-aliased edge): every pixel between the bowl's inner walls
    ew = near(EMPTY_C) | near(WINE_C)
    for yb in range(SURF_Y - 18, SURF_Y + 19):
        r = yb - y0
        cols = np.where(ew[max(0, r - 24)] | ew[min(ew.shape[0] - 1, r + 24)])[0]
        if len(cols):
            fill[r, cols.min() + 1:cols.max()] = True
    wine_now = near(WINE_C) | near(np.array([68, 49, 143]), 25)
    tilt = amp * np.sin(2 * np.pi * t / period) * np.exp(-t / decay)
    xs = np.arange(x0, x1); ys = np.arange(y0, y1)[:, None]
    ysurf = SURF_Y + tilt * (xs - (x0 + x1) / 2) / ((x1 - x0) / 2)
    d = ys - ysurf[None, :]
    out = roi.copy()
    m_e = fill & (d < -SURF_HALF); m_w = fill & (d > SURF_HALF) & ~wine_now; m_s = fill & (np.abs(d) <= SURF_HALF)
    out[m_e] = EMPTY_C; out[m_w] = WINE_C; out[m_s] = SURF_C
    res = img.copy(); res[y0:y1, x0:x1] = out.astype(np.uint8)
    return res


def walk_footfalls(n):
    """footfall times (s) of the side walk cycle over n frames (where its lowest point jumps to the other shoe)."""
    fr = CW.frames("side"); low = []
    for im in fr:
        ys, xs = np.where(im[..., 3] > 128); sel = ys > ys.max() - 20
        low.append(xs[sel][np.argmax(ys[sel])])
    k = len(low)
    hits = [i for i in range(k) if abs(int(low[i]) - int(low[i - 1])) > 40]
    out = []
    for c in range(int(n / FPS * CW.FPS / k) + 2):
        for h in hits:
            t = (c * k + h) / CW.FPS
            if t < n / FPS - 0.05:
                out.append(round(t, 3))
    return sorted(out)
