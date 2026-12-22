"""GOOD MORNING, RUBY! — HERO SAVES TWO, cut v2.2 (19 Dec pacing grill + the outside review, "improve"). Over cut v2.1:
the fast takes (TV-news pauses 0.15/0.25/0.40), 23.4 s; the studio screen ~25 % bigger (inside the rail's dead zone:
bottom edge y 760); zooms sized by the beat (snaps and pushes, not one +8 %); SADLY in three moments (a push to her face,
a snap on "mafia", a pull back on the weather); Ruby blinks (host_s2.BLINK); her words as 2-5 word phrases in the strap's
place; the ticker at 44 px in a 64 px strip; two red-band wipes (studio <-> report); OFF AIR held 1.5 s.
Reuses cut v2's pieces (mouths, mic, bob, interview window). Run:
python3 ruby_tv_hero_cut_v3.py <dir with v1..v4.mp4> <runway dir> <out.mp4> [timing.json]"""
import sys, os, json, subprocess, cv2, numpy as np, cairo

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
SRC_DIR, RW, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
TIMING_OUT = sys.argv[4] if len(sys.argv) > 4 else None
_argv = sys.argv
sys.argv = [_argv[0], SRC_DIR, RW, "/dev/null"]
import ruby_tv_hero_cut_v2 as C2                                   # (its main does not run on import)
sys.argv = _argv
import ruby_tv_hero_lib as L
from ruby_tv_hero_lib import W, H, INK, RED, GOLD, font, bgra, over, graphics, screen_layer, ruby_wide

FPS = 30
L.SCR = (556, 430, 384, 330)                                       # was (596, 560, 330, 300): +28 % area; x <= 940,
L.STRAP_DY[0] = 8                                                  # y <= 760 (the rail's dead zone starts below)
TAKES = json.load(open(os.path.join(HERE, "voices/takes_v2.json")))
VIS = json.load(open(os.path.join(HERE, "voices/visemes_v2.json")))
CR_NEWS = "EXPLOSION AT UPTIMEZ HQ  ·  TWO SAVED  ·  "
CR_MISS = "DON, CEO: MISSING  ·  LAST SEEN NEAR THE COFFEE MACHINE  ·  "

# ---- timing v3 (the fast takes) ------------------------------------------------------------------------------------
# kind, source, in, seconds, layer kwargs, crawl, (take, start in shot)
L1, L2, L3, L4 = (TAKES[k]["len"] for k in ("r1", "r2", "r3", "r4"))
SHOTS = [
    ("open", "v4", 0.40, round(0.55 + L1 + 0.10, 2), dict(strap=""), CR_NEWS, ("r1", 0.55)),
    ("clip", "v1", 1.60, 1.3, dict(strap="UPTIMEZ HQ · 6TH FLOOR"), CR_NEWS, None),
    ("clip", "v4", 0.60, 1.2, dict(strap="THE MOMENT OF THE BLAST"), CR_NEWS, None),
    # v2.2b (Tomas, 19 Dec: first the smoke falls on the people, then Pam leads them out): v3's smoke swallows the two
    ("clip", "v3", 2.00, 2.0, dict(strap="TWO TRAPPED IN THE SMOKE"), CR_NEWS, None),
    ("clip", "v2", 0.20, 1.1, dict(strap="STAFF RESPONDS"), CR_NEWS, None),
    ("clip", "hero", 1.00, round(0.10 + L2 + 0.15, 2), dict(strap=""), CR_NEWS, ("r2", 0.10)),
    ("inter", "inter", 0.60, round(0.20 + 2.89 + 0.20, 2),
     dict(strap="\u201cSOME BLOW UP. OTHERS PUT OUT FIRES.\u201d", quote=True, by="PAM \u00b7 OFFICE MANAGER"), CR_NEWS, None),
    ("sad", "R01", 0, round(0.15 + L3 + 0.20, 2), None, CR_MISS, ("r3", 0.15)),
    ("talk", "R09", 0, 1.6, dict(strap="", band="GOOD MORNING, RUBY!"), CR_NEWS, ("r4", 0.15)),
    ("still", "R16", 0, 1.5, dict(strap="", band="GOOD MORNING, RUBY!", live=False, off=True), CR_NEWS, None),
]
CUTS = list(np.cumsum([0] + [s[3] for s in SHOTS]))
TOTAL = float(CUTS[-1])
PAM_T = CUTS[6] + 0.20
VOICE_AT = {s[6][0]: round(CUTS[i] + s[6][1], 3) for i, s in enumerate(SHOTS) if s[6]}
WIPES = [CUTS[1], CUTS[7]]                                         # studio -> report, report -> studio

# ---- Ruby's words as phrases (the caption's words; lesson 47), timed inside each part of the take -----------------
PHRASES = {"r1": [["BREAKING!"], ["AN EXPLOSION AT UPTIMEZ."]],
           "r2": [["OFFICE MANAGER PAM"], ["SAVED TWO LIVES."]],
           "r3": [["SADLY, OUR CEO IS MISSING."], ["RUMOR HAS IT", "HE'S THE SON OF A MAFIA BOSS."], ["NOW, THE WEATHER."]],
           "r4": [["SEE YOU ON GOOD MORNING, RUBY!"]]}


def phrase_at(take, t):
    """the phrase on screen t s into the take: each part's phrases share its span by word count; held to the next."""
    parts = VIS[take]["parts"]
    cur = None
    for (p0, p1), phs in zip(parts, PHRASES[take]):
        n = sum(len(p.split()) for p in phs); a = p0
        for p in phs:
            b = a + (p1 - p0) * len(p.split()) / n
            if t >= a - 0.05:
                cur = p
            a = b
    return cur if t <= parts[-1][1] + 0.35 else None


def mafia_time():
    p0, p1 = VIS["r3"]["parts"][1]
    w = "RUMOR HAS IT HE'S THE SON OF A MAFIA BOSS.".split()
    return p0 + (p1 - p0) * (w.index("MAFIA") / len(w))


# ---- zooms: (shot, at, amount, frames to reach it, centre) ----------------------------------------------------------
def zoom_for(kind, idx, ts):
    def ramp(t0, amt, n):
        u = min(1.0, max(0.0, (ts - t0) * FPS / n))
        return amt * (1 - (1 - u) ** 3)
    if kind == "open":                                             # the blast lands on the big screen: a snap +12 %
        return 1 + ramp(0.40, 0.12, 4), (720, 700)
    if idx == 1:                                                   # v1: the machine blows (src 2.0 s): snap +10 %
        return 1 + ramp(0.40, 0.10, 4), (W / 2, H * 0.45)
    if kind == "clip" and SHOTS[idx][1] == "hero":                 # HERO SAVES TWO: a slow push +6 %
        return 1 + 0.06 * ts / SHOTS[idx][3], (W * 0.45, H * 0.45)
    if kind == "inter":                                            # the quote: a slow push +5 % into Pam
        return 1 + 0.05 * ts / SHOTS[idx][3], (W * 0.42, 1250)
    if kind == "sad":
        t0 = SHOTS[idx][6][1]
        p = VIS["r3"]["parts"]
        face = (432, 860)
        if ts < t0 + p[1][0]:                                      # "Sadly...": a slow push to her face +6 %
            return 1 + 0.06 * min(1, ts / (t0 + p[0][1])), face
        if ts < t0 + p[2][0] - 0.05:                               # "...mafia boss": a snap to +16 %
            return 1.06 + ramp(t0 + mafia_time(), 0.10, 4), face
        return 1 + max(0.0, 0.16 - ramp(t0 + p[2][0] - 0.05, 0.16, 5)), face   # the weather: back out, fast
    if kind == "talk":
        return 1 + 0.03 * ts / SHOTS[idx][3], (W * 0.40, H * 0.44)
    if kind == "still":                                            # OFF AIR: a slow push to the mirror +8 %
        return 1 + 0.08 * ts / SHOTS[idx][3], (560, 860)
    return 1.0, (W / 2, H / 2)


def zoom(img, z, c):
    if abs(z - 1) < 1e-4:
        return img
    M = cv2.getRotationMatrix2D((float(c[0]), float(c[1])), 0, z)
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)


# ---- blinks (lesson 195: everyone blinks); lids on the 30 fps clock -------------------------------------------------
BLINK_SEQ = [-1.0, 5.0, 5.0, -1.0]
BLINKS = {"open": [1.9], "sad": [1.3, 4.6], "talk": [], "still": [0.35]}


def blink_at(kind, ts):
    for b in BLINKS.get(kind, []):
        f = int(round((ts - b) * FPS))
        if 0 <= f < len(BLINK_SEQ):
            return BLINK_SEQ[f]
    return None


def lids_pics(rid, face, live=None, split=False):
    """{lid: talking(...)} for the two blink lids; lid None = open eyes (the talking set itself)."""
    out = {}
    for lid in (-1.0, 5.0):
        L.Hs.BLINK[0] = lid
        try:
            out[lid] = C2.talking(rid, face, live=live, split=split)
        finally:
            L.Hs.BLINK[0] = None
    return out


# ---- the ticker at 44 px in a 64 px strip; the wipe ------------------------------------------------------------------
def crawl_strip(text):
    s0 = cairo.ImageSurface(cairo.FORMAT_ARGB32, 10, 10); c0 = cairo.Context(s0); font(c0, 44)
    tw = int(c0.text_extents(text).x_advance) + 1
    reps = W // tw + 2
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, tw * reps, 64); c = cairo.Context(s)
    c.set_source_rgb(1, 1, 1); c.paint(); font(c, 44); c.set_source_rgb(*INK)
    for k in range(reps):
        c.move_to(k * tw, 48); c.show_text(text)
    return bgra(s, tw * reps, 64)[..., :3], tw


def wipe_layer(u):
    """a red band with the sunrise sweeping left to right; u 0..1 over 6 frames; the picture swaps under it at 0.5."""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    x = -W * 0.7 + u * W * 2.0
    c.set_source_rgb(*RED); c.move_to(x, 0); c.line_to(x + W * 0.6, 0); c.line_to(x + W * 0.4, H); c.line_to(x - W * 0.2, H)
    c.close_path(); c.fill()
    c.set_source_rgb(*GOLD); c.set_line_width(14); c.move_to(x + W * 0.6, 0); c.line_to(x + W * 0.4, H); c.stroke()
    L.sunrise(c, x + W * 0.2, H * 0.5, 90)
    return bgra(s)


def sub_layer(text, base_kw):
    kw = dict(base_kw or {}); kw["strap"] = ""; kw["sub"] = text
    return graphics(crawl=" ", **kw)


if __name__ == "__main__":
    print("timing v3:", [(s[1], s[3]) for s in SHOTS], "total %.2f" % TOTAL, VOICE_AT, "pam %.2f" % PAM_T, flush=True)
    if TIMING_OUT:
        json.dump(dict(total=TOTAL, voices=VOICE_AT, pam=PAM_T, cuts=[float(c) for c in CUTS], wipes=[float(w) for w in WIPES],
                       mafia=VOICE_AT["r3"] + mafia_time(), weather=VOICE_AT["r3"] + VIS["r3"]["parts"][2][0],
                       shots=[[s[0], s[1], s[3]] for s in SHOTS]), open(TIMING_OUT, "w"), indent=1)
    miss = screen_layer("missing")
    open_v = C2.talking("R06", "onair", split=True); open_b = lids_pics("R06", "onair", split=True)
    sad_e = C2.talking("R01", "empathy", split=True); sad_o = C2.talking("R01", "onair", split=True)
    sad_eb = lids_pics("R01", "empathy", split=True); sad_ob = lids_pics("R01", "onair", split=True)
    for d in [sad_e, sad_o] + list(sad_eb.values()) + list(sad_ob.values()):
        for v in d:
            img, her = d[v]
            d[v] = ((over(img, miss) * (1 - her) + img * her).astype(np.uint8), her)
    r09 = C2.talking("R09", "onair", split=True)
    r16 = ruby_wide("R16", live=False)
    L.Hs.BLINK[0] = 5.0; r16_c = C2.ruby_wide("R16", live=False, face="offair"); L.Hs.BLINK[0] = None
    L.Hs.BLINK[0] = -1.0; r16_h = C2.ruby_wide("R16", live=False, face="offair"); L.Hs.BLINK[0] = None
    strips = {c: crawl_strip(c) for c in (CR_NEWS, CR_MISS)}
    lay_cache = {}

    def layer_for(kw, sub=None, band=None):
        key = (json.dumps(kw, sort_keys=True), sub, band)
        if key not in lay_cache:
            k2 = dict(kw or {})
            if band: k2["band"] = band
            lay_cache[key] = sub_layer(sub, k2) if sub else graphics(crawl=" ", **k2)
        return lay_cache[key]

    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                           "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", OUT], stdin=subprocess.PIPE)
    n = 0
    total_frames = int(round(TOTAL * FPS))
    frames_per = [int(round(CUTS[i + 1] * FPS)) - int(round(CUTS[i] * FPS)) for i in range(len(SHOTS))]
    for idx, (kind, src, tin, dur, kw, cr, voice) in enumerate(SHOTS):
        strip, tw = strips[cr]
        for i in range(frames_per[idx]):
            ts = i / FPS
            v = C2.mouth_at(voice[0], ts - voice[1]) if voice else "X"
            k = C2.BOB * C2.env_at(voice[0], ts - voice[1]) if voice else 0.0
            lid = blink_at(kind, ts)
            sub = phrase_at(voice[0], ts - voice[1]) if voice and voice[0] in PHRASES and kind != "inter" else None
            band = None
            if kind == "open":
                img, her = (open_b[lid] if lid is not None else open_v)[v]
                img = (over(img, screen_layer("blast", C2.clips["v4"].at(tin + ts))) * (1 - her) + img * her).astype(np.uint8)
                img = C2.bob(img, her, k)
            elif kind == "clip":
                img = C2.full(C2.clips[src].at(tin + ts))
            elif kind == "inter":
                img = C2.interview_frame(C2.clips["inter"].at(tin + ts))
                kp = 0.010 * C2.env_at("pam", ts - 0.20)      # 0.8 % read 59 % on M3
                if kp > 1e-4:
                    M = cv2.getRotationMatrix2D((W * 0.42, 1440), 0, 1.0 + kp)
                    img[C2.IY:C2.IY + 1440] = cv2.warpAffine(img[C2.IY:C2.IY + 1440].copy(), M, (W, 1440),
                                                             borderMode=cv2.BORDER_REPLICATE)
                img = C2.lay_mic(img, i)
            elif kind == "sad":
                t0 = voice[1]; p = VIS["r3"]["parts"]
                emp = ts < t0 + p[0][1] + 0.12
                base = (sad_eb[lid] if lid is not None else sad_e) if emp else (sad_ob[lid] if lid is not None else sad_o)
                img = C2.bob(*base[v], k)
                band = "AND NOW: WEATHER!" if ts >= t0 + p[2][0] - 0.05 else "SADLY..."
            elif kind == "talk":
                img = C2.bob(*r09[v], k)
            else:
                img = r16_c if lid == 5.0 else (r16_h if lid == -1.0 else r16)
            z, ctr = zoom_for(kind, idx, ts)
            img = zoom(img, z, ctr)
            img = over(img, layer_for(kw if kw is not None else dict(strap=""), sub, band))
            off = (n * 6) % tw
            img[304:368] = strip[:, off:off + W]
            tg = n / FPS                                           # the wipes: 6 frames centred on the cut
            for wc in WIPES:
                u = (tg - (wc - 3 / FPS)) / (6 / FPS)
                if 0 <= u <= 1:
                    img = over(img, wipe_layer(u))
            ff.stdin.write(img.tobytes()); n += 1
    ff.stdin.close(); ff.wait()
    print("frames", n, "seconds %.2f" % (n / FPS))
