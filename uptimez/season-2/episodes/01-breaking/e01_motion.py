"""E01 Breaking, stage 6: motion tests of the four hard moments (production plan §4), at film rate with the voices.
Built from the board's own pieces (e01_board) and the scene file's times (e01_scenes.SHOTS); stills are the stage 3
keys, motion is: Runway takes at their own rate (P4 at half speed, 15 drawings/s), poses switched on twos, camera crops
eased. These are tests, not the animation (stage 7): no mouths, no breathing.
  python3 e01_motion.py [reveal|remote|crop|seam]  -> /home/claude/out/e01_motion/<test>.mp4 and <test>_8fps.png
"""
import os
import sys
import subprocess
import json
import math
import numpy as np
import cv2

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ARGS = sys.argv[1:]
import e01_board as B                     # sets sys.argv for the office modules; imports D, P, SC in the right order
import dh_cast as dc

OUT = "/home/claude/out/e01_motion"
FPS = 30
T = json.load(open(os.path.join(HERE, "e01_timing.json")))
LINES = {l["id"]: l for l in T["lines"]}
VOICES = os.path.join(HERE, "voices")


def ease(u):
    u = min(max(u, 0.0), 1.0)
    return u * u * (3 - 2 * u)


def office(pose, father_up):
    B.D.FATHER_LOOK[0] = (-1.0, -2.8) if father_up else None     # v3: higher, at the TV (re-test: read as "at the Client")
    dc.FATHER_LID[0] = 3 if father_up else None
    try:
        return B.office(pose)[0]
    finally:
        B.D.FATHER_LOOK[0] = None; dc.FATHER_LID[0] = None


_PLATE = []


def plate():
    """the office V1 without Father (his head turns over it)."""
    if not _PLATE:
        B.D.FATHER_HIDE[0] = True
        try:
            _PLATE.append(B.D.render("stand"))
        finally:
            B.D.FATHER_HIDE[0] = False
    return _PLATE[0]


def father_turn(img, u, pl, ang=7.0, lift=10.0):
    """Father's head tilts up-left toward the TV (production plan §1, 6a: "Father's head turn 0.6 s"): his head pixels
    (where img differs from the plate, above the collar) turned about the neck; the plate fills what they leave."""
    if u <= 0:
        return img
    cx, cy, top, neck = 850, 1112, 860, 1105
    d = (cv2.absdiff(img, pl).max(2) > 18).astype(np.float32)
    d[:top] = 0; d[neck:] = 0; d[:, :770] = 0; d[:, 950:] = 0           # his head only (not the Client's sleeve)
    d = cv2.morphologyEx(d, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    M = cv2.getRotationMatrix2D((cx, cy), ang * u, 1.0); M[1, 2] -= lift * u
    head = cv2.warpAffine(img, M, (1080, 1920))
    mr = cv2.GaussianBlur(cv2.warpAffine(d, M, (1080, 1920)), (5, 5), 0)[..., None]
    m0 = cv2.dilate(d, np.ones((7, 7), np.uint8)); m0[1050:] = 0           # below the collar his coat stays (no sliver)
    m0 = cv2.GaussianBlur(m0, (5, 5), 0)[..., None]
    base = (pl * m0 + img * (1 - m0))
    return (head * mr + base * (1 - mr)).astype(np.uint8)


def wave_osc(w, st, t, amp=11.0, period=0.66):
    """Don's wave: his forearm and hand (where the WAVE paint differs from STAND, above the elbow) swing about the
    elbow, stepped on twos; STAND's pixels fill what the hand leaves (the wall, the chair)."""
    t = (int(t * FPS) // 2 * 2) / FPS
    ang = amp * math.sin(2 * math.pi * t / period)
    x0, y0, x1, y1, ex, ey = 320, 830, 425, 968, 375, 960
    d = np.zeros(w.shape[:2], np.float32)
    d[y0:y1, x0:x1] = (cv2.absdiff(w[y0:y1, x0:x1], st[y0:y1, x0:x1]).max(2) > 25)
    d = cv2.morphologyEx(d, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
    M_ = cv2.getRotationMatrix2D((ex, ey), ang, 1.0)
    arm = cv2.warpAffine(w, M_, (w.shape[1], w.shape[0]))
    mr = cv2.GaussianBlur(cv2.warpAffine(d, M_, (w.shape[1], w.shape[0])), (3, 3), 0)[..., None]
    m0 = cv2.GaussianBlur(cv2.dilate(d, np.ones((5, 5), np.uint8)), (3, 3), 0)[..., None]
    base = st * m0 + w * (1 - m0)
    return (arm * mr + base * (1 - mr)).astype(np.uint8)


GEM = os.path.join(HERE, "../../split/gemini")
_KEYS = {}


def don_key(base, name):
    """Don's Gemini keys (21 Dec, Tomas: the wave twice from one paint was broken): only Don's region of the key
    goes onto `base` (an office frame of the same mark), so the faces, Father and the TV stay ours."""
    if name not in _KEYS:
        _KEYS[name] = cv2.imread(os.path.join(GEM, f"e01_don_{name}_gemini_v1.png"))
    k = _KEYS[name]
    m = np.zeros(base.shape[:2], np.float32)
    if name == "sad":
        cv2.ellipse(m, (232, 945), (78, 72), 0, 0, 360, 1, -1); m = cv2.GaussianBlur(m, (15, 15), 0)
    elif name == "lean":
        m[740:1335, 0:468] = 1; m = cv2.GaussianBlur(m, (11, 11), 0)
    else:                                                        # waveL, waveR, point: the raised arm
        m[720:1160, 332:480] = 1; m[940:1015, 286:480] = 1; m[1015:1170, 230:480] = 1
        m = cv2.GaussianBlur(m, (9, 9), 0)
    m = m[..., None]
    return (k * m + base * (1 - m)).astype(np.uint8)


def wave_lr(base, t, t0):
    """the wave: Gemini's two keys (hand in, hand out) swapped every 5 frames from t0."""
    return don_key(base, "waveL" if int((t - t0) * FPS) // 5 % 2 == 0 else "waveR")


def p_frames(path):
    cap = cv2.VideoCapture(path); fr = []
    while True:
        ok, f = cap.read()
        if not ok:
            return fr
        fr.append(f)


def write(name, t0, frames, line_ids):
    os.makedirs(OUT, exist_ok=True)
    raw = f"{OUT}/{name}_v.mp4"
    h, w = frames[0].shape[:2]
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                          "-pix_fmt", "yuv420p", raw], stdin=subprocess.PIPE)
    for f in frames:
        p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait()
    dur = len(frames) / FPS
    if not line_ids:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-f", "lavfi", "-t", f"{dur:.3f}", "-i",
                        "anullsrc=r=24000:cl=mono", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac",
                        f"{OUT}/{name}.mp4"], check=True)
        os.remove(raw)
        return _strip(name, t0, frames)
    ins, filt = [], []
    for i, lid in enumerate(line_ids):
        ins += ["-i", f"{VOICES}/{lid}.wav"]
        d = int((LINES[lid]["start"] - t0) * 1000)
        filt.append(f"[{i + 1}:a]adelay={d}|{d}[a{i}]")
    mix = "".join(f"[a{i}]" for i in range(len(line_ids)))
    fc = ";".join(filt) + f";{mix}amix=inputs={len(line_ids)}:normalize=0,apad,atrim=0:{dur:.3f}[a]"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw] + ins +
                   ["-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
                    f"{OUT}/{name}.mp4"], check=True)
    os.remove(raw)
    _strip(name, t0, frames)


def _strip(name, t0, frames):
    strip = [cv2.resize(frames[i], (180, 320), interpolation=cv2.INTER_AREA) for i in range(0, len(frames), FPS // 8 + 0)]
    for k, s in enumerate(strip):
        cv2.putText(s, f"{t0 + k * (FPS // 8) / FPS:.2f}", (4, 16), 0, 0.45, (255, 255, 255), 2)
        cv2.putText(s, f"{k + 1}", (150, 16), 0, 0.45, (255, 255, 255), 2)
    while len(strip) % 12:
        strip.append(np.zeros_like(strip[0]))
    cv2.imwrite(f"{OUT}/{name}_8fps.png", np.vstack([np.hstack(strip[i:i + 12]) for i in range(0, len(strip), 12)]))


def frames_for(t0, t1, fn):
    return [fn(t0 + i / FPS) for i in range(int(round((t1 - t0) * FPS)))]


def reveal(render=True):
    """beats 5-6, 11.8-18.3: Ruby SADLY, the obituary full screen (MISSING, then struck + DECEASED), the office: Don
    still, Don waves (on twos), Father's eyes go up to the TV, Don ends standing."""
    k5d = B.studio(cv2.imread(B.KEY5), "deceased")
    mis, dec = B.obit_full(kind="MISSING"), B.obit_full(strike="MISSING")
    obit = B.obit_card()
    st = B.on_tv(office("stand", False), B.OFFICE_TV, obit)
    wv = B.on_tv(office("wave", False), B.OFFICE_TV, obit)
    wv_up = B.on_tv(office("wave", True), B.OFFICE_TV, obit)
    st_up = B.on_tv(office("stand", True), B.OFFICE_TV, obit)
    pl = B.on_tv(plate(), B.OFFICE_TV, obit)

    wv_raw, wv_up_raw = office("wave", False), office("wave", True)

    def don(t, up):
        base = wv_up_raw if up else wv_raw
        if t < 15.7:
            img = wave_lr(base, t, 15.1)                 # Don waves once: hand in, out, in, out
        else:
            img = don_key(base, "point")                 # then points up at his own portrait (Tomas 21 Dec)
        return B.on_tv(img, B.OFFICE_TV, obit)

    def f(t):
        if t < 13.9:
            return k5d
        if t < 14.5:
            return mis if t < 14.15 else dec
        if t < 15.1:
            return st                                    # the cut: the same card over Don, still
        if t < 16.2:
            return don(t, False)
        u = ease((t - 16.2) / 0.6)                       # Father's head turns to the TV over 0.6 s, eyes up halfway
        return father_turn(don(t, u >= 0.5), u, pl)
    if not render:
        return f
    write("reveal", 11.8, frames_for(11.8, 18.3, f), ["05_ruby"])


def remote(render=True):
    """beat 8, 23.8-30.8: the office TV breaks up under "Joining us live", P4 at half speed ("Is everything under
    control?"), the click frame with "Now." (29.4), the TV back on the show, Ruby's real smile."""
    obit = B.obit_card()
    base = B.on_tv(office("stand", True), B.OFFICE_TV, obit)
    p4 = p_frames(B.P4)
    live = B.on_tv(office("stand", True), B.OFFICE_TV, B.broadcast(B.frame(B.P5, 0.0), bug="LIVE CALL"))
    kr = B.studio(cv2.imread(B.KEY_REAL))
    real = cv2.resize(kr[520:1409, 0:500], (1080, 1920), interpolation=cv2.INTER_CUBIC)
    lit = B.led_glow(p4[-1])
    B.D.DON_HIDE[0] = True                                       # v10 (cold test 3/3 read the remote as "switched off"):
    try:                                                         # 8e is the office TV close, glitch -> clean LIVE; the room
        room = office("stand", True)                             # without Don, so his pop-in stays a surprise
    finally:
        B.D.DON_HIDE[0] = False
    tvz = lambda img: cv2.warpAffine(img, np.float32([[1.22, 0, 600 * -0.22], [0, 1.22, 400 * -0.22]]), (1080, 1920),
                                     flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    tv_bad = tvz(B.P.break_up(B.on_tv(room, B.OFFICE_TV, obit), 1.0, seed=31))
    tv_live = tvz(B.on_tv(room, B.OFFICE_TV, B.broadcast(B.frame(B.P5, 0.0), bug="LIVE CALL")))

    ask = cv2.resize(B.studio(cv2.imread(B.KEY3))[520:1409, 0:500], (1080, 1920), interpolation=cv2.INTER_CUBIC)

    def f(t):
        if t < 26.4:
            a = ease((t - 24.4) / 2.0)
            return B.P.break_up(base, a, seed=7 + int(t * 15)) if a > 0 else base
        if t < 28.2:
            return ask                                           # Ruby asks: "Is everything under control?"
        if t < 29.4:
            i = min(int((t - 28.2) * 30), len(p4) - 1)         # P4 at its own speed: 1.2 s ends on the click
            return p4[i]
        if t < 30.0:
            return lit                                           # the click frame = "Now."
        if t < 30.4:                                             # v10: the TV close: still broken, then the call is on
            return tv_bad if t < 30.13 else tv_live
        return real
    if not render:
        return f
    write("remote", 23.8, frames_for(23.8, 30.8, f), ["08_ruby", "08b_ruby", "08c_client"])


def crop(render=True):
    """beat 9, 30.8-37.2: the split; Don waves in the call ("Hi, Dad!"), Ruby holds her look; "A little tighter,
    please." and the call pushes in from 34.8 until Don is out, his hand last; then Ruby close, "Perfect."."""
    show = B.broadcast(cv2.imread(B.KEY3), y0=520, h=800, bug=None)
    wv, stn = office("wave", True), office("stand", True)
    full = (0, 720, 1080, 1840)                       # the call window as 9a (x0, y0, x1, y1 in the office frame)
    tight = (340, 780, 1080, 1548)                    # 9c (R7/R8): the Client whole, Don's raised hand at the edge
    lean = don_key(wv, "lean")
    r9 = cv2.resize(B.studio(cv2.imread(B.KEY3))[520:1409, 0:500], (1080, 1920), interpolation=cv2.INTER_CUBIC)
    low = don_key(stn, "sad")                          # 36.15: Don lowers his hand (deflated): the hand leaves the call
    B.D.DON_HIDE[0] = True                            # cut v7 (Tomas 21 Dec): the call opens on Father and the Client;
    try:                                              # Don pops in from the left, the call widens to take him in
        nodon = office("wave", True)
    finally:
        B.D.DON_HIDE[0] = False
    dm = (cv2.absdiff(lean, nodon).max(axis=2) > 14).astype(np.uint8)
    dm[:, 560:] = 0; dm[:700] = 0; dm[1400:] = 0
    dm = cv2.morphologyEx(dm, cv2.MORPH_CLOSE, np.ones((31, 31), np.uint8))   # v11: the white sleeve on the pale wall
    cs, _ = cv2.findContours(dm, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)  # left holes (a ghost when he moves)
    dm = np.zeros_like(dm); cv2.drawContours(dm, [c for c in cs if cv2.contourArea(c) > 800], -1, 1, -1)
    dm = cv2.dilate(dm, np.ones((5, 5), np.uint8))
    dmf = cv2.GaussianBlur(dm.astype(np.float32), (5, 5), 0)[..., None]

    def pop(dx):
        """Don (the lean key) moved dx px across the room without him."""
        if dx == 0:
            return lean
        Mt = np.float32([[1, 0, dx], [0, 1, 0]])
        fig = cv2.warpAffine(lean, Mt, (1080, 1920))
        m = cv2.warpAffine(dmf[..., 0], Mt, (1080, 1920))[..., None]
        return (fig * m + nodon * (1 - m)).astype(np.uint8)

    def back(u):                                      # an ease-out with a small overshoot: he lands with a bounce
        u = min(max(u, 0.0), 1.0)
        return 1 - (1 - u) ** 3 + 0.12 * np.sin(np.pi * u) * u

    def call(img, u):
        b = [round(full[i] + (tight[i] - full[i]) * u) for i in range(4)]
        return img[b[1]:b[3], b[0]:b[2]]

    def f(t):
        if 33.6 <= t < 34.9:                          # v13: Ruby's line 0.1 s later (Not now. got air)
            return r9                                     # Ruby asks: "A little tighter, please." (she is the cause)
        if t < 31.35:                                 # v7: the call opens tight on Father and the Client; Don slides in
            dx = int(round(-260 * (1 - back((t - 30.95) / 0.25))))     # 30.95-31.2
            return B.split_call(show, call(pop(dx), 1 - ease((t - 31.1) / 0.25)))   # the frame widens 31.1-31.35
        u = ease((t - 34.9) / 0.9) if t >= 34.9 else 0.0    # v10 (cold test: "too fast"): the push lands at 35.7
        if t < 35.1:
            dx = 0
        elif t < 35.35:                               # v11 (Tomas "A", cold test 2/3 missed the exit): he is shoved
            dx = int(round(-260 * back((t - 35.1) / 0.25)))   # out the way he came in, as the frame tightens
        else:                                         # v12 (Tomas: the hand coming back said nothing): he stays out
            dx = -260
        return B.split_call(show, call(pop(dx), u))
    if not render:
        return f
    write("crop", 30.8, frames_for(30.8, 38.75, f), ["09a_don", "09b_father", "09_ruby", "10_ruby", "10b_client", "11_father"])


def seam(render=True):
    """37.2-42.3 then the loop to 0:01.5: the office TV with the Client only, the cut to clean Ruby (P5 frame 0): her
    half sips on P5's own frames 0-14 and back, Pam's half held, so the last frame IS frame 0; then P5 runs on."""
    o, o_st = office("wave", True), office("stand", True)
    client = B.bug_mark(o_st[790:1026, 330:750].copy(), "LIVE CALL")
    p5 = p_frames(B.P5)
    s5 = [B.studio(x) for x in p5[:46]]
    m = np.zeros((1920, 1080), np.float32); m[:, :500] = 1
    m = cv2.GaussianBlur(m, (61, 61), 0)[..., None]

    def f(t):
        if t < 39.55:                                    # 9e: the TV holds only the Client; Don deflated
            return B.on_tv(don_key(o_st, "sad"), B.OFFICE_TV, client)
        if t < 40.05:                                    # 10a: frame 0 held 0.5 s (R7/R8: no 3.5 s static end)
            return s5[0]
        return s5[min(int(round((t - 40.05) * FPS)), 45)]
    if not render:
        return f
    write("seam", 38.75, frames_for(38.75, 41.6, f), [])


if __name__ == "__main__":
    which = ARGS or ["reveal", "remote", "crop", "seam"]
    for w in which:
        globals()[w]()
        print("done", w)
