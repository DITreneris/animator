"""Follow the Money v2 (Tomas 24 Dec): Ruby's show is the spine. The beats:
  1 Ruby's show, full frame: Suzan "My husband wants a world record!" · "In marriage?" · "In shaking hands." · the
    montage, the counter climbing, held on 4,999.
  2 out of the TV into the CEO office (the dad-report move backwards): Father and the Client watch Cain at 4,999;
    "Meet him." · "Be polite." (the office TV holds 4,999 on all three shots; "Talk to him." cut 24 Dec).
  3 the hall: Mom "RECORD!" (the verb), the robot RECORDING, the Client walks out with the bag.
  4 the street: to the poster; the hidden hand and his hand pump the bag's handle (the 5,000th handshake); Cain walks
    off with the bag (the kiosk and Zoe moved to the next episode, Tomas 24 Dec).
  5 the club report: the club TV runs the show from the montage, the zoom in lands on 5,000 and confetti, then holds;
    "He was polite." ... "Very polite." · "Good."
  6 Ruby's show, full frame: Suzan "He never shakes mine."
v1 (`ftm_insert_v1.py`) is unchanged. Picture changes go out as stills first: `python3 ftm_insert_v2.py --board`.
  KOKORO_DIR=... python3 ftm_insert_v2.py out.mp4"""
import os, sys, subprocess, cv2, numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "club")); sys.path.insert(0, os.path.join(HERE, "street"))
sys.path.insert(0, os.path.join(HERE, "hall")); sys.path.insert(0, os.path.join(HERE, "office"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "running-gags"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "..", "src"))
import ftm_insert_v1 as V1, ftm_ruby_v1 as R, ftm_handle_shake_v1 as HS, ftm_bubbles_v1 as B
BAG_CLIP = os.environ.get("FTM_BAG_CLIP", "1") == "1"   # 27 Dec: Tomas's own handshake / give-wait / bag clips + Cain's legs
if BAG_CLIP:
    import ftm_bag_clip_v1 as BC
import ftm_walkers_v1 as WK, ftm_blinks_v1 as BL, robot_screen as RS, ftm_mom_alive_v1 as MA, ftm_alive_v2 as AV
import ftm_suzan_end_v1 as SE
SUZAN_END = os.environ.get("FTM_SUZAN_END", "1") == "1"   # 0 = the v5 ending
V7_CUTS = os.environ.get("FTM_V7_CUTS", "1") == "1"
RUBY_STILL = os.environ.get("FTM_RUBY_STILL", "1") == "1"   # 0 = the clip's own swaying Ruby
import ftm_ruby_still_v1 as RS2   # 27 Dec grill: Gemini poses cut on action (0 = the v6 office/club)
import ftm_v7_cuts as V7
import ftm_mom_beats_v1 as MB
ALIVE = os.environ.get("FTM_ALIVE", "1") == "1"     # 25 Dec grill A/A/A: the glass, Father's look at 5,000, the office
WALK_V2 = os.environ.get("FTM_WALK_V2", "1") == "1"     # 25 Dec: the Client's walks on the Runway cycles
if WALK_V2:
    import ftm_walkers_v2 as WK2

# the bubbles (rules-bubbles places measured 25 Dec on the stills, 1080 px; see ftm_bubbles_v1)
TV_RECT = (154, 264, 926, 699)
BUB = {
    "office/ftm08_take5.jpg": dict(head=(200, 975, 110), mouth=(237, 1029), place="below", chin=(240, 1052),
                                   avoid=[(340, 780, 460, 900), (20, 1260, 290, 1400), TV_RECT], others=[(540, 940, 100)]),
    "office/02_be_polite_lifted.png": dict(head=(190, 1010, 110), mouth=(221, 1062), place="below", chin=(225, 1086),
                                   avoid=[(300, 1170, 430, 1280), (120, 1280, 200, 1345), (190, 1290, 460, 1400), TV_RECT],
                                   others=[(540, 950, 100)]),
    "hall/hall_0_mom_record_picked.png": dict(head=(460, 1220, 95), mouth=(498, 1264), place="below", chin=(500, 1300),
                                   avoid=[(130, 240, 950, 730), (260, 1430, 360, 1520), (600, 1070, 660, 1130),
                                          (700, 1150, 860, 1480)], others=[(780, 1280, 75)]),
    "good": dict(head=(670, 770, 145), mouth=(700, 890), place="below", chin=(700, 900),
                 avoid=[(400, 1020, 600, 1380), (520, 1150, 800, 1290), (320, 680, 560, 980)],
                 others=[(200, 820, 100), (1040, 740, 90)]),
    "club": dict(head=(200, 1110, 95), mouth=(220, 1182), place="below", chin=(220, 1190),
                 avoid=[(330, 1250, 470, 1400), (130, 1320, 420, 1400), (150, 250, 1010, 710)],
                 others=[(600, 1090, 95), (880, 1080, 95)]),
}
FAULTS = {}

FPS, SR, W, H = 30, 48000, 1080, 1920
P = lambda f: os.path.join(HERE, f)
L = V1.L
TV_PIC_T = 24.95                                         # the office TV holds this frame: Cain at 4,999
CLUB_TV_T0, CLUB_TV_LEN = 21.9, 4.4                      # club TV: the montage from 21.9 s, 5,000 at 25.6 s lands
                                                         # 0.3 s after the zoom fills the frame, then holds

# office and hall/street shots: (still, seconds, events), as v1 except where noted
# Father's first line: "Meet him." does not come out clean in the voice (Tomas 25 Dec); the pick from
# father_line_options.mp4: he picked option 3.
LINE1 = os.environ.get("FTM_LINE1", "Visit him.")           # Tomas 25 Dec: "visit him"
PUSH_T, LINE_T = 0.45, 0.5                               # the push in, then the line (the box is measured on a still frame)
OFFICE = [
    ("office/ftm08_take1.jpg", 1.2, []),                 # the zoom out lands here (0.6 s move + 0.6 s hold)
    ("office/ftm08_take5.jpg", 2.3, [(LINE_T, "father", LINE1)]),     # 2.3: the slower voice (1.56 s line); TIGHT below
    # "Talk to him." cut (Tomas 24 Dec, "trumpinam")
    ("office/02_be_polite_lifted.png", 2.3, [(LINE_T, "father", "Be polite.")]),
    # 25 Dec grill: "handshake -> bag": he shakes the Client's hand, then pushes the bag into that hand (FTM-08, the
    # still of the cut "Talk to him." line); same camera and push as "Be polite."
    ("office/08_talk_to_him_picked.png", 0.8, []),
]
# 25 Dec, outside review + Tomas "proceed": the office was 90 % still for 5 s; with his own lines (1.41 / 1.21 s) the
# shots no longer need the Kokoro length. FTM_TIGHT=1: office -1.2 s, the hall walk +0.9 s (he reaches the door side),
# the hall pushed in ~25 % with a punch on Mom's shout, and a 0.4 s cold open on the counter before Suzan.
TIGHT = os.environ.get("FTM_TIGHT", "1") == "1"
if TIGHT:
    OFFICE[0] = ("office/ftm08_take1.jpg", 0.9, [])      # 0.6 s move + 0.3 s hold
    OFFICE[1] = ("office/ftm08_take5.jpg", 2.0, [(LINE_T, "father", LINE1)])
    OFFICE[2] = ("office/02_be_polite_lifted.png", 1.8, [(LINE_T, "father", "Be polite.")])
HALL_REG = (100, 240, 900, 1600)                         # the hall at 1.2x: Mom, the robot, the whole TV, the door side
MOM_REG = (90, 576, 756, 1344)                           # Mom's shout at 1.43x
PUNCH_T = (0.10, 0.20)                                   # the punch lands as RECORD! starts (0.2 s)
COLD_T, COLD_LEN = 21.4, 0.4                             # the cold open: the montage with its counter, double speed
if os.environ.get("FTM_CAIN_PUMP", "0") == "1":     # review gag: Cain walks off, his free hand still pumps a handshake
    WK.WALK["work/04_walk_picked.jpg"]["pump"] = dict(at=(432, 1226), amp=34, n=3, sigma=62)


# 25 Dec (Tomas "A"): the hall TV plays the show too, not a painted still: Cain's hand still out on 4,999, slowly,
# through Mom's shout and the walk (the show does not reach 5,000 before the bag does).
HALL_TV = (166, 276, 750, 420)                           # the screen inside the hall plate's TV frame (1080)
HALL_TV_T0, HALL_TV_RATE = R.T_4999, 0.15                # clip time = T0 + 0.15 x hall time: 4.1 s of hall reach 25.42 s, 5,000 is at 25.6
_hall_tv_cache = {}


def hall_tv_pic(th):
    """the show's frame for hall time th, fitted to the hall TV: the portrait picture in the middle, blurred wings."""
    k = int(round((HALL_TV_T0 + HALL_TV_RATE * th) * FPS))
    if k not in _hall_tv_cache:
        pic = R.frame_at(k / FPS)
        x, y, w, h = HALL_TV
        wing = cv2.resize(pic, (w, int(round(pic.shape[0] * w / pic.shape[1]))), interpolation=cv2.INTER_AREA)
        y0 = (wing.shape[0] - h) // 2
        bg = cv2.GaussianBlur(wing[y0:y0 + h], (0, 0), 9)
        mid = cv2.resize(pic, (int(round(pic.shape[1] * h / pic.shape[0])), h), interpolation=cv2.INTER_AREA)
        x0 = (w - mid.shape[1]) // 2
        bg[:, x0:x0 + mid.shape[1]] = mid
        sheen = np.zeros((h, w), np.float32)               # a soft diagonal sheen, as a screen under room light
        cv2.line(sheen, (int(w * 0.55), 0), (int(w * 0.25), h), 1.0, int(w * 0.10))
        sheen = cv2.GaussianBlur(sheen, (0, 0), 25)[..., None] * 22
        _hall_tv_cache[k] = np.clip(bg.astype(np.float32) + sheen, 0, 255).astype(np.uint8)
    return _hall_tv_cache[k]


def with_hall_tv(img, th):
    x, y, w, h = HALL_TV
    out = img.copy(); out[y:y + h, x:x + w] = hall_tv_pic(th)
    return out


def _tight_rest():
    if TIGHT:
        for k, (f, sec, ev) in enumerate(REST):
            if f == "hall/hall_1_client_leaves_picked.png":
                REST[k] = (f, 2.2, ev)
BLINKS = {"office/ftm08_take5.jpg": 1.25, "office/02_be_polite_lifted.png": 1.05}   # the Client, while Father speaks
REC_DOT = (412, 929, 111, 111)                           # (the old painted close-up; replaced 25 Dec, see below)
ROBOT_FACE_T = 0.2                                       # 25 Dec: his smile 0.2 s, then RECORDING with the dot blinking
                                                         # (running-gags/robot_screen.py on the Gemini blank screen)                           # the robot's REC dot in hall_0b: on/off every 0.2 s
LAMP_WIDE, LAMP_MS = (340, 1220, 480, 1400), (300, 1000, 560, 1180)
# 25 Dec (Tomas: "zoom in when dad talking", bubbles): push-in regions (x, y, w, h at 1080, 1.35x) and bubbles
PUSH = {"office/ftm08_take5.jpg": (0, 160, 800, 1422), "office/02_be_polite_lifted.png": (0, 280, 800, 1422),
        "office/08_talk_to_him_picked.png": (0, 280, 800, 1422)}
CLUB_PUSH = (0, 533, 771, 1371)
GOOD_REG = (40, 150, 1000, 1778)                        # the lamp medium shot, the TV's old picture cropped off                          # 1.4x on the Client for his two lines, then into the TV
TICK_GAIN = 0.35
REST = [
    ("hall/hall_0_mom_record_picked.png", 1.2, [(0.2, "mom", "RECORD!")]),     # the hall cut to 3.2 s (was 4.5)
    ("hall/hall_0b_recording.png", 0.7, [(ROBOT_FACE_T, "beep", None)]),   # the beep on the switch to REC
    ("hall/hall_1_client_leaves_picked.png", 1.3, []),
    ("work/06a_client_walk_picked.png", 1.0, []),        # street trimmed 25 Dec (was 1.5 / 1.0 / 1.5)
    ("work/06b_client_at_poster_picked.png", 0.6, []),
    ("work/03_handle_v2_grip.png", None, []),            # the handle shake (code) and the release: HS.frames
    ("work/04_walk_picked.jpg", 1.0, []),
    # the kiosk (Cain at Benny's counter, the bag on the pavement) and Zoe's photo go to the next episode
    # (Tomas 24 Dec: "Zoe viską perkeliam į kitą seriją"); the walk-off ends the street here
]
_tight_rest()
ZOOM_N = 18


def tick():
    """a mechanical counter's click: a 2.4 kHz ping on a short noise burst, 35 ms."""
    n = int(0.035 * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(5)
    return (np.sin(2 * np.pi * 2400 * t) * np.exp(-t / 0.008) + 0.6 * rng.normal(0, 1, n) * np.exp(-t / 0.003))


def flicker(img, rect, k):
    """the lit lamp: its warm, bright pixels breathe a few per cent (k: frame index); the shade and its glow only."""
    x0, y0, x1, y1 = rect
    reg = img[y0:y1, x0:x1].astype(np.float32)
    warm = (reg[..., 2] > reg[..., 1]) & (reg[..., 1] > reg[..., 0]) & (reg.sum(2) > 420)
    f = 1 + 0.05 * np.sin(k * 1.9) + 0.03 * np.sin(k * 4.7 + 1.0)
    out = img.copy()
    reg[warm] = np.clip(reg[warm] * f, 0, 255)
    out[y0:y1, x0:x1] = reg.astype(np.uint8)
    return out


def rec_dot(img, on):
    if on:
        return img
    x, y, w, h = REC_DOT
    out = img.copy(); reg = out[y:y + h, x:x + w].astype(np.float32)
    red = (reg[..., 2] > 180) & (reg[..., 1] < 100)
    reg[red] *= 0.35
    out[y:y + h, x:x + w] = reg.astype(np.uint8)
    return out


def put(mix, a, t, g=1.0):
    s = int(round(t * SR)); e = min(len(mix), s + len(a))
    if 0 <= s < len(mix):
        mix[s:e] += a[:e - s] * g


def dull(a):
    return np.convolve(a, np.ones(24) / 24, "same")


def build(sink):
    """sink(frame) gets every frame in order (they are not kept: ~1000 full frames do not fit in memory)."""
    import sound_bc as bc, dh_voices as dv, ftm_report_anim_v1 as RA
    # Father's voice for this insert (25 Dec, Tomas "choose the best voice"): version 2 of father_voices.mp4, his
    # Daddy's Home voice B slower and lower (speed 0.84 -> 0.76, -3 -> -4 semitones). Set here, in this process only:
    # dh_voices and every earlier film keep B as it was.
    dv.FATHER["B2"] = (dv.FATHER["B"][0], 0.76, -4.0, "B slower and lower (FtM v2)")
    dv.FATHER_VOICE = "B2"
    if os.environ.get("FTM_FATHER_REC", "0") == "1":     # 25 Dec: Tomas recorded Father himself (office/father_rec/)
        import ftm_father_rec as FR
        FR.install(dv)
    elif os.environ.get("FTM_FATHER_KOKORO", "1") == "1":  # 26 Dec: back to his series voice B, lowered without slowing
        import ftm_father_kokoro_v1 as FK
        FK.install(dv)
    import ftm_mom_talk_v1 as MT, gemini_talk as GT, ftm_father_talk_v1 as FT, ftm_street_sfx_v1 as SX
    FSHOT = {"office/ftm08_take5.jpg": "take5", "office/08_talk_to_him_picked.png": "talk",
             "office/02_be_polite_lifted.png": "polite"}
    events, starts, marks = [], {}, []
    cnt = [0]

    def emit(fr):
        for f in fr:
            sink(f); cnt[0] += 1
    tv = R.frame_at(TV_PIC_T)

    # 1 Ruby's show
    op, op_snd = R.opening()
    if RUBY_STILL:                                       # 27 Dec: "In marriage?" on a still body, face alive
        i0 = int(round((RS2.T0 - R.T_PROMISE) * FPS)); i1 = i0 + 10
        g = lambda f: cv2.cvtColor(cv2.resize(f, (135, 240)), cv2.COLOR_BGR2GRAY).astype(np.int16)
        while i1 < len(op) - 1 and np.abs(g(op[i1 + 1]) - g(op[i1])).mean() < 25:
            i1 += 1
        i1 += 1                                          # op[i1] is Suzan again
        spf = SR // FPS
        op[i0:i1] = RS2.frames(i1 - i0, op_snd[i0 * spf:i1 * spf])
    cold_snd = None
    if TIGHT:                                            # 0:00 a counter and handshakes, then Suzan's promise
        cold = R.clip_frames(COLD_T, COLD_T + 2 * COLD_LEN)[::2]
        cold_snd = R.clip_audio(COLD_T, COLD_T + COLD_LEN)
        f8 = int(0.008 * SR); cold_snd = cold_snd.copy(); cold_snd[-f8:] *= np.linspace(1, 0, f8)
        emit(cold); marks.append(("1 cold open: the counter", 0))
    t_op = cnt[0] / FPS
    marks.append(("1 Ruby: the promise", 0)); marks.append(("1 Ruby: In shaking hands", int(3.5 * FPS)))
    marks.append(("1 Ruby: 4,999", len(op) - 1))
    emit(op); del op
    t_office = cnt[0] / FPS

    # 2 the office: out of the TV, then the three lines; the TV holds 4,999
    if V7_CUTS:
        ofr, oev, oflt = V7.office(L, R.office_with, R.zoom_out, tv, dv.father_line, LINE1, ZOOM_N)
        events += [(t_office + t, k, x) for t, k, x in oev]; FAULTS.update(oflt)
        marks.append(("2 out of the TV", cnt[0] + ZOOM_N // 2)); marks.append(("2 Visit him (16a)", cnt[0] + ZOOM_N + 20))
        marks.append(("2 Be polite (16c)", cnt[0] + ZOOM_N + 80)); marks.append(("2 bag (16e)", cnt[0] + ZOOM_N + 130))
        emit(ofr); del ofr
    for k, (f, sec, ev) in enumerate([] if V7_CUTS else OFFICE):
        starts[f] = cnt[0] / FPS
        img = R.office_with(L(f), tv); n = int(round(sec * FPS))
        if k == 0:
            shot = R.zoom_out(L(f), tv, ZOOM_N, n - ZOOM_N)
            marks.append(("2 out of the TV", cnt[0] + ZOOM_N // 2)); marks.append(("2 office, watching", cnt[0] + n - 1))
        elif f in PUSH and not ev:                       # the bag push: held on the "Be polite." push
            shot = [B.push(FT.mouth_v2(img, "talk", "M"), PUSH[f], 1.0)] * n
            marks.append(("2 the bag into his hand", cnt[0] + n // 2))
        else:
            shot = [img] * n
        for t, kind, txt in ev:
            events.append((starts[f] + t, kind, txt))
            if kind == "father" and f in FSHOT:
                take = np.asarray(dv.father_line(txt), np.float64)
                codes = GT.viseme_codes(take, txt, t, n)
                reg, ln = PUSH[f], B.Line(txt, **BUB[f])
                t_off = t + len(take) / SR + 1 / FPS
                bl = BL.Blink(img, None, BLINKS[f], BL.EYES[f]) if f in BLINKS else None
                shot = []
                for i, c in enumerate(codes):            # push in (0-0.45 s), then the line with its bubble
                    base = FT.mouth_v2(img, FSHOT[f], c)
                    if bl:                               # the Client blinks while Father speaks
                        base = bl.apply(base, i / FPS)
                    if ALIVE:                            # both breathe; the Client nods / looks at the bag
                        base = AV.office(base, FSHOT[f], i / FPS, t)
                    fr = B.push(base, reg, (i / FPS) / PUSH_T)
                    if t <= i / FPS <= t_off:
                        fr = ln.draw(fr, reg, 1.0)
                    shot.append(fr)
                FAULTS[txt] = ln.faults
                marks.append(("2 " + txt, cnt[0] + int(round((t + 0.3) * FPS))))
        emit(shot)
    t_hall = cnt[0] / FPS
    starts["hall_leave_len"] = 2.2 if TIGHT else 1.3

    # 3-4 the hall and the street
    for f, sec, ev in REST:
        starts[f] = cnt[0] / FPS
        img = L(f)
        if sec is None and BAG_CLIP:
            shot = BC.frames()
            starts["bag_clip_t"] = starts[f]
            starts[f] = starts["bag_clip_t"] + BC.GRAB_T                          # Cain takes the bag
            starts["work/03_handle_v2_picked.png"] = starts["bag_clip_t"] + BC.PULL_T   # it goes behind the poster
            marks.append(("4 the handshake", cnt[0] + 12)); marks.append(("4 Cain takes it", cnt[0] + int(BC.GRAB_T * FPS)))
        elif sec is None:
            shot = HS.frames(img, L("work/03_handle_v2_picked.png"))
            starts["work/03_handle_v2_picked.png"] = starts[f] + HS.PUMPS * HS.PUMP_T
            marks.append(("4 the handle shake", cnt[0] + 2)); marks.append(("4 released", cnt[0] + len(shot) - 1))
        else:
            n = int(round(sec * FPS))
            if WALK_V2 and f in WK2.WALK:                # the Runway walk cycles, footsteps on their footfalls
                shot = WK2.frames(L, f, n)
                if V7_CUTS and f == MB.SHOT:             # 27 Dec: Mom's M takes, no warp bounce
                    t_in = starts[f] - starts["hall/hall_0_mom_record_picked.png"]
                    m_sw = [int(round(bt * FPS)) for bt, bf in MB.BEATS if bt > 0]   # 27 Dec: the camera nudges as
                    mfr = MB.frames(n, plate_fx=lambda pl, tt: V7.A3.alive(pl, "mom", t_in + tt))
                    shot = [B.push(with_hall_tv(fr, t_in + i / FPS), V7.nudge(HALL_REG, i, m_sw), 1.0)
                            for i, fr in enumerate(mfr)]
                elif TIGHT and f.startswith("hall"):
                    t_in = starts[f] - starts["hall/hall_0_mom_record_picked.png"]
                    plate = L("hall/hall_0_mom_record_picked.png")
                    a0 = starts[f] - starts["mom_alive_t0"]
                    shot = [B.push(with_hall_tv(MA.alive(fr, plate, a0 + i / FPS), t_in + i / FPS), HALL_REG, 1.0)
                            for i, fr in enumerate(shot)]
                key = "hall_steps" if f.startswith("hall") else ("cain_steps" if "04_walk" in f else "client_steps")
                starts[key] = WK2.footfalls(f, n)
            elif f in WK.WALK:                           # 25 Dec grill: the walkers slide with a step bob
                shot = WK.frames(L, f, n)
            elif f == "hall/hall_0b_recording.png":      # he sees the Client and switches to REC; the dot blinks
                rec_on, rec_off = RS.frame("RECORDING", dot=True), RS.frame("RECORDING", dot=False)
                nf = int(round(ROBOT_FACE_T * FPS))
                shot = [RS.face()] * nf + [rec_on if ((i - nf) // 6) % 2 == 0 else rec_off for i in range(nf, n)]
                shot = [V7.A3.alive(fr, "robot", i / FPS) for i, fr in enumerate(shot)]   # 27 Dec: never dead still
            else:
                shot = [img] * n
            marks.append((os.path.basename(f), cnt[0] + n // 2))
            if BAG_CLIP and f in ("work/06a_client_walk_picked.png", "work/06b_client_at_poster_picked.png"):
                shot = [BC.LEGS.wide(fr) for fr in shot]  # Cain's legs under the poster in the wides too
        for t, kind, txt in ev:
            events.append((starts[f] + t, kind, txt))
            if kind == "mom":
                take = np.asarray(V1.mom_line(txt), np.float64)
                codes = GT.viseme_codes(take, txt, t, len(shot), V1.IPA.get(txt))
                ln = B.Line(txt, **BUB[f]); t_off = t + len(take) / SR + 1 / FPS
                if TIGHT:                                # the hall at 1.25x, a punch to Mom on the shout, a short shake
                    shot = []
                    for i, c in enumerate(codes):
                        tt = i / FPS
                        u = B.ease(np.clip((tt - PUNCH_T[0]) / (PUNCH_T[1] - PUNCH_T[0]), 0, 1))
                        reg = tuple(a + (b - a) * u for a, b in zip(HALL_REG, MOM_REG))
                        if PUNCH_T[1] <= tt < PUNCH_T[1] + 0.25:
                            k = (tt - PUNCH_T[1]) / 0.25
                            reg = (reg[0] + 7 * (1 - k) * np.sin(tt * 90), reg[1] + 5 * (1 - k) * np.cos(tt * 110), reg[2], reg[3])
                        mo = V7.A3.alive(MT.mouth(img, c), "hall0", tt)
                        if tt > t_off:                   # after the line she keeps going (an excited bounce)
                            mo = MA.alive(mo, mo, tt - t_off)
                        fr = B.push(with_hall_tv(mo, tt), reg, 1.0)
                        if t <= tt <= t_off:
                            fr = ln.draw(fr, reg, 1.0)
                        shot.append(fr)
                    starts["mom_alive_t0"] = starts[f] + t_off
                else:
                    shot = [ln.draw(MT.mouth(img, c)) if t <= i / FPS <= t_off else MT.mouth(img, c)
                            for i, c in enumerate(codes)]
                FAULTS[txt] = ln.faults
        emit(shot)

    # 5 the club report, Ruby's show on the club TV
    t_rep = cnt[0] / FPS
    starts["street_end"] = t_rep
    starts["city_gain"] = 2.0
    rep, rep_mix, rinfo = RA.build(tv_src=R.CLIP, tv_t0=CLUB_TV_T0, tv_len=CLUB_TV_LEN)
    n_a = int(round(RA.TIMING["a"] * FPS)); n_zi = int(round(RA.TIMING["zin"] * FPS)); n_tv = int(round(RA.TIMING["tv"] * FPS))
    c1, c2, _f1 = RA.takes()
    club_lines = [(B.Line("He was polite.", **BUB["club"]), rinfo["t_c1"], rinfo["t_c1"] + len(c1) / SR + 1 / FPS),
                  (B.Line("Very polite.", **BUB["club"]), rinfo["t_c2"], rinfo["t_c2"] + len(c2) / SR + 1 / FPS)]
    n_zo = int(round(RA.TIMING["zout"] * FPS)); i_b = n_a + n_zi + n_tv + n_zo
    fbl = BL.Blink(L("club/05_report_picked.png"), None, 1.5, BL.EYES["club/05_report_picked.png"])   # Father, listening
    cbl = BL.Blink(L("club/06_good_glass_picked.png"), None, i_b / FPS + 0.02, BL.EYES["club/06_good_glass_picked.png"])
    for i in range(len(rep)):
        if i < n_a:
            rep[i] = flicker(fbl.apply(rep[i], i / FPS), LAMP_WIDE, i)
        elif i >= i_b:
            rep[i] = flicker(cbl.apply(rep[i], i / FPS), LAMP_WIDE, i)
    for i in range(len(rep)):                            # push in on the Client for his lines; the zoom into the TV
        tt = i / FPS                                     # starts from there (one move), so the push ends with it
        u = min(1.0, tt / 0.35) if i < n_a else (1 - (i - n_a + 1) / n_zi if i < n_a + n_zi else 0.0)
        if u > 0:
            rep[i] = B.push(rep[i], CLUB_PUSH, u)
        for ln, a, b in club_lines:
            if a <= tt <= b and i < n_a:
                rep[i] = ln.draw(rep[i], CLUB_PUSH, 1.0)
    # "Good." (Tomas 25 Dec "make a bubble good"): the wide has no place for it (glass, money, the bodyguard), so a cut
    # to the medium shot at the lamp (FTM-12 take 8, unused elsewhere; his painted mouth is the round "oo"), cropped
    # under the TV's old picture; rules-bubbles `below`, the head measured on the frame
    ms = B.push(L("club/closeups/ms_table_lamp_father_oo.jpg"), GOOD_REG, 1.0)
    gl = B.Line("Good.", **BUB["good"])
    ms_b = gl.draw(ms, GOOD_REG, 1.0); FAULTS["Good."] = gl.faults
    t_f1 = rinfo["t_f1"]; f_end = t_f1 + len(_f1) / SR + 1 / FPS
    ms_raw = L("club/closeups/ms_table_lamp_father_oo.jpg")
    i0 = int((t_f1 - 0.15) * FPS); dur_ms = (len(rep) - i0) / FPS
    for i in range(i0, len(rep)):
        if ALIVE:                                        # the toast: the glass up on the word, a slow push in
            src = AV.glass(flicker(ms_raw, LAMP_MS, i), i / FPS, t_f1)
            reg = AV.good_region(GOOD_REG, (i - i0) / FPS, dur_ms)
        else:
            src, reg = flicker(ms_raw, LAMP_MS, i), GOOD_REG
        lit = B.push(src, reg, 1.0)
        rep[i] = gl.draw(lit, reg, 1.0) if t_f1 <= i / FPS <= f_end else lit
    if V7_CUTS:                                          # 27 Dec: the A part and "Good." on the Gemini poses
        afr, aflt = V7.club_a(L, n_a, c1, c2, rinfo["t_c1"], rinfo["t_c2"])
        rep[:n_a] = afr; FAULTS.update(aflt); club_lines = []
        i_zo = i_b - n_zo                                # the old zoom out of the TV becomes a cut to 17f
        gfr, gflt = V7.good(L, len(rep) - i_zo, t_f1 - i_zo / FPS, len(_f1) / SR)
        rep[i_zo:] = gfr; FAULTS["Good."] = gflt; starts["v7_good_t"] = i_zo / FPS
    if ALIVE:                                            # 5,000 lands, then Father's look (0.4 s), back to the confetti
        cu = L(AV.CU); k0 = int(round((R.T_5000 - CLUB_TV_T0 + AV.CU_AT) * FPS)); nk = int(round(AV.CU_LEN * FPS))
        if V7_CUTS:
            V7.SFX.append(("cu", 0.0, "slosh", nk / FPS)); starts["v7_cu_t"] = k0 / FPS
        for j in range(nk):
            cuj = V7.wine_slosh(cu, j / FPS) if V7_CUTS else cu
            rep[k0 + j] = B.push(cuj, (40, 60, 1000, 1778), 0.3 + 0.7 * j / max(1, nk - 1))
        starts["clink_t"] = t_f1 + AV.RAISE_T
    for ln, _, _ in club_lines:
        FAULTS[ln.text] = ln.faults
    starts["cain_walk_len"] = 1.0; starts["client_walk_len"] = 1.0
    marks += [("5 club: He was polite", cnt[0] + 25), ("5 club TV: 5,000", cnt[0] + n_a + n_zi + 9),
              ("5 Good.", cnt[0] + len(rep) - 12)]
    emit(rep); n_rep = len(rep); del rep

    # 6 Ruby's show: "He never shakes mine."
    t_end = cnt[0] / FPS
    if SUZAN_END:                                        # "Shaking hands. Never mine." from her own words (26 Dec)
        end = SE.frames(); marks.append(("6 Shaking hands. Never mine.", cnt[0] + 30))
    else:
        end = R.clip_frames(R.T_SHAKES_MINE, R.T_END)
        marks.append(("6 He never shakes mine", cnt[0] + 30))
    emit(end); del end

    # --- the mix --------------------------------------------------------------------------------------------------
    N = int(cnt[0] / FPS * SR) + SR
    mix = np.zeros(N)
    if cold_snd is not None:
        put(mix, cold_snd, 0.0, 0.9)
    put(mix, op_snd, t_op, 0.9)                                           # the show, full frame: its own sound
    room_tv = dull(R.clip_audio(R.T_MONTAGE, R.T_MONTAGE + (t_hall - t_office)))  # the office TV, low and dull
    voice = np.zeros(N)
    for t, kind, txt in events:
        if kind == "father":
            put(voice, np.asarray(dv.father_line(txt), np.float64), t, 1.6)
        elif kind == "mom":
            put(voice, np.asarray(V1.mom_line(txt), np.float64), t, 1.3)
        elif kind == "beep":
            put(mix, V1.beep(), t)
        elif kind == "shutter":
            put(mix, V1.shutter(), t)
    duck = np.convolve((np.abs(voice) > 0.01).astype(float), np.ones(int(0.15 * SR)) / int(0.15 * SR), "same")
    tvbed = np.zeros(N); put(tvbed, room_tv, t_office, 0.35)   # 25 Dec: 0.12 measured -37 dB, the show dropped out
    fade = int(0.3 * SR); s = int(t_office * SR); tvbed[s:s + fade] *= np.linspace(3.0, 1.0, fade)   # out of the TV: it drops
    mix += tvbed * (1 - 0.6 * np.clip(duck * 3, 0, 1)) + voice
    # 25 Dec: the show's montage music (no words) as a score under the hall and the street, rising to the shake
    mus = R.clip_audio(R.T_MONTAGE, R.T_4999)
    span = t_rep - t_hall; n_s = int(span * SR); xf = int(0.3 * SR)
    score = np.zeros(n_s + len(mus))
    pos = 0
    while pos < n_s:
        seg = mus.copy(); seg[:xf] *= np.linspace(0, 1, xf); seg[-xf:] *= np.linspace(1, 0, xf)
        score[pos:pos + len(seg)] += seg; pos += len(seg) - xf
    score = score[:n_s]
    tt = np.arange(n_s) / SR
    t_shake = (starts["bag_clip_t"] if BAG_CLIP else starts["work/03_handle_v2_grip.png"]) - t_hall; t_rel = starts["work/03_handle_v2_picked.png"] - t_hall
    gain = np.interp(tt, [0, t_shake, t_rel, t_rel + 0.3, span - 0.25, span], [0.22, 0.45, 0.5, 0.28, 0.28, 0.0])
    sc_bed = np.zeros(N); put(sc_bed, score * gain, t_hall)
    mix += sc_bed * (1 - 0.65 * np.clip(duck * 3, 0, 1))
    if BAG_CLIP:                                         # the counter clicks on Tomas's handshake drawings
        for tk in BC.TICKS:
            put(mix, tick(), starts["bag_clip_t"] + tk, TICK_GAIN)
    else:
        for k in range(HS.PUMPS):                        # a counter's click at the top of each pump (synthesised)
            put(mix, tick(), starts["work/03_handle_v2_grip.png"] + k * HS.PUMP_T + HS.PUMP_T / 4, TICK_GAIN)
    put(mix, rep_mix, t_rep)
    if ALIVE and "clink_t" in starts:
        put(mix, AV.clink(), t_rep + starts["clink_t"], 0.35)
    t_freeze = t_rep + CLUB_TV_LEN                       # the club TV stops: the club's own bed carries on (was silence)
    bed = dull(R.clip_audio(R.T_MONTAGE, R.T_MONTAGE + (t_end - t_freeze) + 0.3))
    f_in = int(0.25 * SR); bed[:f_in] *= np.linspace(0, 1, f_in); bed[-f_in:] *= np.linspace(1, 0, f_in)
    put(mix, bed, t_freeze - 0.15, 0.22)
    put(mix, SE.audio() if SUZAN_END else R.clip_audio(R.T_SHAKES_MINE, R.T_END), t_end, 0.9)
    if os.environ.get("FTM_SFX", "1") == "1":
        mix += SX.layer(N, starts)
        if V7_CUTS and os.environ.get("FTM_V7_SFX", "1") == "1":   # 27 Dec: sounds for the new movement
            import ftm_v7_sfx as V7S
            base = dict(office=t_office, club=t_rep, good=t_rep + starts.get("v7_good_t", 0), cu=t_rep + starts.get("v7_cu_t", 0))
            mix += V7S.layer(N, [(base[b] + t, k, a) for b, t, k, a in V7.SFX])
    mix += np.random.default_rng(11).normal(0, 0.002, N)
    return marks, mix[:int(cnt[0] / FPS * SR)], dict(t_office=t_office, t_hall=t_hall, t_rep=t_rep, t_end=t_end, faults=FAULTS)


def board_sheet(out):
    thumbs = []
    marks, mix, info = build(lambda f: thumbs.append(cv2.resize(f, (270, 480), interpolation=cv2.INTER_AREA)))
    tiles = []
    for name, i in marks:
        i = min(i, len(thumbs) - 1)
        t = cv2.copyMakeBorder(thumbs[i], 34, 0, 0, 0, cv2.BORDER_CONSTANT, value=(30, 30, 30))
        cv2.putText(t, "%.1fs" % (i / FPS), (4, 14), cv2.FONT_HERSHEY_SIMPLEX, 0.42, (255, 255, 255), 1, cv2.LINE_AA)
        cv2.putText(t, name[:34], (4, 29), cv2.FONT_HERSHEY_SIMPLEX, 0.38, (200, 220, 255), 1, cv2.LINE_AA)
        tiles.append(t)
    cols = 6
    while len(tiles) % cols:
        tiles.append(np.zeros_like(tiles[0]))
    rows = [np.hstack(tiles[r:r + cols]) for r in range(0, len(tiles), cols)]
    cv2.imwrite(out, np.vstack(rows)); print("board", out, len(thumbs), "frames %.1f s" % (len(thumbs) / FPS), info)
    return mix


if __name__ == "__main__":
    if sys.argv[1] == "--board":
        board_sheet(sys.argv[2] if len(sys.argv) > 2 else "/home/claude/review/ftm_v2_board.png"); sys.exit()
    out = sys.argv[1]
    vid = "/tmp/ftm_v2_video.mp4"
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H), "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                          "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", vid], stdin=subprocess.PIPE)
    marks, mix, info = build(lambda f: p.stdin.write(cv2.cvtColor(f, cv2.COLOR_BGR2RGB).tobytes()))
    p.stdin.close(); p.wait(); print(info)
    wav = "/tmp/ftm_v2_mix.wav"; sf.write(wav, mix, SR)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", vid, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", "volume=-3dB,loudnorm=I=-15:TP=-2.5:LRA=11,alimiter=limit=0.7:level=false",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", out], check=True)
    print("wrote", out)
