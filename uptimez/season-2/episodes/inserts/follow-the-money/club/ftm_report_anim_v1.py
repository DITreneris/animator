"""Follow the Money, club beats 5-6 animated (Tomas 24 Dec: "animuoti iki galo"), on dad_report_tv (A -> TV -> B).
  A  Father counts: the four Gemini counting plates (club_5_count_00/04/08/12) cycled, the Client (take 5) laid over;
     the Client says "He was polite." (pause) "Very polite."
  TV the Vote for Cain ad, live on the club TV from the first frame, so the handshake fills the screen after the zoom
  B  Father (take 3) raises the glass: "Good." The wide shot holds.
Mouths from Gemini FTM-12 (mouth boxes only); blinks wait for FTM-13. Voices: the Client am_fenrir -4 (sound_ob.client_line), Father B (dh_voices).
  KOKORO_DIR=... python3 ftm_report_anim_v1.py [out.mp4]"""
import os, sys, subprocess, cv2, numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__))
UZ = os.path.join(HERE, "..", "..", "..", "..", "..")
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "running-gags")); sys.path.insert(0, os.path.join(UZ, "src"))
import dad_report_tv as DR

P = lambda f: os.path.join(HERE, f)
TIMING = dict(a=2.8, zin=0.6, tv=1.8, zout=0.6, b=2.0)      # A longer than the default: two lines and a pause
FPS, SR = DR.FPS, 48000
N = {k: int(round(v * FPS)) for k, v in TIMING.items()}; TOTAL = sum(N.values())
AD = P("../cain/vote_for_cain_final_1080x1920.mp4")
AD_AT_ZOOM = 14.0                                            # the handshake frame lands as the zoom in begins
AD_T0 = AD_AT_ZOOM - TIMING["a"]

# --- pictures -----------------------------------------------------------------------------------------------------
COUNT = [cv2.imread(P("club_5_count_%02d.png" % i)) for i in (0, 4, 8, 12)]
REP5, B6 = cv2.imread(P("05_report_picked.png")), cv2.imread(P("06_good_glass_picked.png"))


def layer(src, base, box, thr=30):
    """the part of src that differs from base inside box, as a soft alpha (one figure's layer)."""
    x0, y0, x1, y1 = box
    d = (cv2.absdiff(src, base).max(2) > thr).astype(np.uint8)
    m = np.zeros_like(d); m[y0:y1, x0:x1] = d[y0:y1, x0:x1]
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    k = np.zeros_like(m)
    for j in range(1, n):
        if st[j, 4] > 1500:
            k[lab == j] = 1
    k = cv2.morphologyEx(cv2.dilate(k, np.ones((15, 15), np.uint8)), cv2.MORPH_CLOSE, np.ones((41, 41), np.uint8))
    return cv2.GaussianBlur(k.astype(np.float32), (15, 15), 0)[..., None]


def over(base, src, a):
    return (base * (1 - a) + src * a).astype(np.uint8)


CLIENT_A = layer(REP5, COUNT[0], (0, 900, 330, 1400))      # x < 330: clear of Father's counting hand (from x 323)
# Mouths from Gemini FTM-12 (24 Dec, 14 takes; registered: 1, 3, 4, 6, 7, 11, 12, the rest moved the camera).
# Only the mouth box is taken, so the picked eyes (the Client to Father, Father's side-eye) stay.
CB, FB = (150, 1140, 290, 1225), (455, 1130, 590, 1215)        # the Client's / Father's mouth box


def mouth(take, box):
    t = cv2.resize(cv2.imread(P("ftm12_take%d.jpg" % take)), (1080, 1920), interpolation=cv2.INTER_AREA)
    x0, y0, x1, y1 = box
    a = np.zeros((1920, 1080), np.float32); a[y0:y1, x0:x1] = 1
    return t, cv2.GaussianBlur(a, (21, 21), 0)[..., None]


CLIENT_SHUT = mouth(3, CB)        # lips together, calm smile (open = the picked take-5 talking smile)
FATHER_G = mouth(11, FB)          # "G-": open
FATHER_OO = mouth(7, FB)          # "-ood": round
BLINK = (None, None)              # FTM-13 not run yet


# --- sound ----------------------------------------------------------------------------------------------------------
def takes():
    import sound_ob as ob, dh_voices as dv
    c1 = ob.trim(np.asarray(ob.client_line("He was polite."), np.float64))
    c2 = ob.trim(np.asarray(ob.client_line("Very polite."), np.float64))
    f1 = np.asarray(dv.father_line("Good."), np.float64)
    return c1, c2, f1


def env_open(a, at, fr):
    """per video frame: is the mouth open (the take's level over a threshold), shapes held two frames."""
    o = np.zeros(fr, bool)
    hop = SR // FPS
    for i in range(len(a) // hop):
        r = np.sqrt(np.mean(a[i * hop:(i + 1) * hop] ** 2))
        k = int(round(at * FPS)) + i
        if 0 <= k < fr:
            o[k] = r > 0.03
    for k in range(1, fr, 2):                                # hold two frames: no single-frame flicker
        o[k] = o[k - 1]
    return o


def build(tv_src=None, tv_t0=None, tv_len=None):
    """tv_src/tv_t0: another clip on the club TV (v2: Ruby's show); tv_len: seconds of it, then its last frame holds
    and its sound stops (opt-in; the defaults draw and mix exactly as v1)."""
    src = AD if tv_src is None else tv_src
    t0 = AD_T0 if tv_t0 is None else tv_t0
    nf = TOTAL if tv_len is None else int(round(tv_len * FPS))
    c1, c2, f1 = takes()
    t_c1 = 0.25; t_c2 = t_c1 + len(c1) / SR + 0.35
    b0 = (N["a"] + N["zin"] + N["tv"] + N["zout"]) / FPS; t_f1 = b0 + 0.35
    assert t_c2 + len(c2) / SR < TIMING["a"] - 0.15, "the Client's lines must end inside A (their own space)"
    cl_open = env_open(c1, t_c1, TOTAL) | env_open(c2, t_c2, TOTAL)
    fa_open = env_open(f1, t_f1, TOTAL)
    on = np.flatnonzero(fa_open); fa_mid = on[0] + max(2, int(0.4 * len(on))) if len(on) else 0   # G then oo
    blink_c = {int(1.25 * FPS) + k for k in range(3)} | {int((b0 + 1.4) * FPS) + k for k in range(3)}
    blink_f = {int((b0 + 1.2) * FPS) + k for k in range(4)}

    # A: counting cycle (each plate 4 frames), the Client laid over; his mouth open with his voice
    A = []
    for i in range(N["a"] + N["zin"]):
        f = over(COUNT[(i // 4) % 4], REP5, CLIENT_A)
        if not cl_open[i]:
            f = over(f, *CLIENT_SHUT)                        # lips together between words and before/after
        if BLINK[0] and i in blink_c:
            f = over(f, *BLINK[0])
        A.append(f)
    # B: Father with the glass; "Good."
    B = []
    off = N["a"] + N["zin"] + N["tv"]
    for i in range(N["zout"] + N["b"]):
        g = off + i; f = B6.copy()
        f = over(f, *CLIENT_SHUT)                            # the Client listens, lips together
        if fa_open[g]:
            f = over(f, *(FATHER_G if g < fa_mid else FATHER_OO))
        if BLINK[1] and g in blink_f:
            f = over(f, *BLINK[1])
        if BLINK[0] and g in blink_c:
            f = over(f, *BLINK[0])
        B.append(f)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t0), "-i", src, "-frames:v", str(nf), "-f", "rawvideo",
                          "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
    tv = list(np.frombuffer(raw, np.uint8).reshape(-1, 1920, 1080, 3))
    plate = cv2.imread(P("../office/ad_14s.png"))
    rect = DR.find_screen(COUNT[0], plate)
    frames = DR.report(A, B, tv, rect, plate, timing=TIMING, tv_from_start=True)

    # mix: the ad's sound as a TV in the room (low, dull) except while it fills the frame; voices dry on top
    L = int(TOTAL / FPS * SR)
    adw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t0), "-i", src, "-t", str(nf / FPS), "-vn", "-ac", "1",
                          "-ar", str(SR), "-f", "f64le", "-"], capture_output=True).stdout
    ad = np.frombuffer(adw, np.float64)[:L].copy()
    if tv_len is not None:                                   # the TV's sound stops with its picture
        k = min(len(ad), int(0.05 * SR)); ad[len(ad) - k:] *= np.linspace(1, 0, k)
    ad = np.pad(ad, (0, L - len(ad)))
    dull = np.convolve(ad, np.ones(24) / 24, "same")         # a room's TV: the highs gone
    t = np.arange(L) / SR
    za, zb = TIMING["a"], TIMING["a"] + TIMING["zin"]
    zc, zd = zb + TIMING["tv"], zb + TIMING["tv"] + TIMING["zout"]
    full = np.clip(np.minimum((t - za) / (zb - za), (zd - t) / (zd - zc)), 0, 1)
    tvmix = dull * (1 - full) * 0.18 + ad * full * 0.9
    voice = np.zeros(L)
    for a, at in ((c1, t_c1), (c2, t_c2), (f1, t_f1)):
        s = int(at * SR); voice[s:s + len(a)] += a[:L - s]
    duck = np.convolve((np.abs(voice) > 0.01).astype(float), np.ones(int(0.15 * SR)) / int(0.15 * SR), "same")
    tvmix *= 1 - 0.6 * np.clip(duck * 3, 0, 1)
    room = np.random.default_rng(7).normal(0, 0.002, L)
    mix = voice * 1.6 + tvmix + room
    return frames, mix, dict(t_c1=t_c1, t_c2=t_c2, t_f1=t_f1, fa_frames=int(fa_open.sum()), cl_frames=int(cl_open.sum()))


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else P("ftm_report_anim_v1.mp4")
    frames, mix, info = build(); print(info, len(frames))
    wav = "/tmp/ftm_report_mix.wav"; sf.write(wav, mix, SR)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(FPS),
                          "-i", "-", "-i", wav, "-af", "volume=-3dB,loudnorm=I=-15:TP=-2.5:LRA=11,alimiter=limit=0.7:level=false",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-colorspace", "bt709",
                          "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                          out], stdin=subprocess.PIPE)
    for f in frames:
        p.stdin.write(cv2.cvtColor(f, cv2.COLOR_BGR2RGB).tobytes())
    p.stdin.close(); p.wait(); print("wrote", out)
