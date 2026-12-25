"""Follow the Money, the whole insert cut from the picked stills (draft v1, 24 Dec, Tomas: "proceed").
Order and seconds as ftm_board_v1.py; the Dad report is club/ftm_report_anim_v1.build() as approved.
Sound: Father (voice B) "Meet him." / "Talk to him." / "Be polite.", Mom (voice F, shout) "RECORD!", the Client
(am_fenrir -4) and Father in the report; the ad's own sound low under the office; a recorder beep on 0b and a
shutter on Zoe's photo are synthesised (named as such). Faces in the office and hall do not lip-sync yet.
  KOKORO_DIR=... python3 ftm_insert_v1.py out.mp4"""
import os, sys, subprocess, cv2, numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); P = lambda f: os.path.join(HERE, f)
UZ = os.path.join(HERE, "..", "..", "..", "..")
sys.path.insert(0, os.path.join(UZ, "src")); sys.path.insert(0, P("club"))
FPS, SR, W, H = 30, 48000, 1080, 1920
L = lambda f: cv2.resize(cv2.imread(P(f)), (W, H), interpolation=cv2.INTER_AREA)

# (still, seconds, sound events [(t, kind, text)])
SHOTS = [
    ("office/ftm08_take1.jpg", 1.5, [(0.0, "ad", None)]),
    ("office/ftm08_take5.jpg", 1.8, [(0.25, "father", "Meet him.")]),
    ("office/08_talk_to_him_picked.png", 2.2, [(0.25, "father", "Talk to him.")]),
    ("office/02_be_polite_lifted.png", 2.0, [(0.25, "father", "Be polite.")]),
    ("hall/hall_0_mom_record_picked.png", 1.5, [(0.2, "mom", "RECORD!")]),
    ("hall/hall_0b_recording.png", 1.0, [(0.1, "beep", None)]),
    ("hall/hall_1_client_leaves_picked.png", 2.0, []),
    ("work/06a_client_walk_picked.png", 1.5, []),
    ("work/06b_client_at_poster_picked.png", 1.0, []),
    ("work/03_handle_v2_grip.png", 0.7, []),
    ("work/03_handle_v2_picked.png", 1.0, []),
    ("work/04_walk_picked.jpg", 1.5, []),
    ("work/04b_kiosk_picked.jpg", 1.2, []),
    ("work/05_zoe_photo_picked.png", 1.2, [(0.5, "shutter", None)]),
]


def beep(n=0.18, f=1320):
    t = np.arange(int(n * SR)) / SR
    return np.sin(2 * np.pi * f * t) * np.minimum(1, np.minimum(t, n - t) / 0.01) * 0.12


def shutter():
    rng = np.random.default_rng(3); a = rng.normal(0, 1, int(0.09 * SR)) * np.exp(-np.arange(int(0.09 * SR)) / 600)
    b = rng.normal(0, 1, int(0.07 * SR)) * np.exp(-np.arange(int(0.07 * SR)) / 400)
    return np.concatenate([a, np.zeros(int(0.03 * SR)), b]) * 0.08


# "RECORD!" is an order: the verb, re-CORD. Kokoro reads the lone word as the noun (REC-ord), so the line is given
# as phonemes, the British verb the engine itself gives in "We must record!" (Mom is voice F, en-gb).
IPA = {"RECORD!": "ɹɪkˈɔːd!"}


def mom_line(txt):
    import sound_bc as bc, sound_on as so, sound_iwry as si
    if txt not in IPA:
        return bc.mom_shout(txt)
    fem, male, share, sp, lang, _ = so.MOMS2["F"]
    a, sr = si.K.create(IPA[txt], voice=so.blend(fem, male, share), speed=sp * 0.9, lang=lang, is_phonemes=True)
    a = np.asarray(a, np.float64)
    a = np.interp(np.linspace(0, len(a) - 1, int(len(a) * SR / sr)), np.arange(len(a)), a)
    idx = np.where(np.abs(a) > 0.01)[0]
    a = a[max(0, idx[0] - 600):idx[-1] + 2400]
    return so.shout_hard(so.age(a), drive=5.5, strain=1.2)


def build():
    import sound_bc as bc, dh_voices as dv, ftm_report_anim_v1 as RA
    sys.path.insert(0, P("hall")); sys.path.insert(0, os.path.join(HERE, "..", "..", "running-gags"))
    sys.path.insert(0, P("office"))
    import ftm_mom_talk_v1 as MT, gemini_talk as GT, ftm_father_talk_v1 as FT
    FSHOT = {"office/ftm08_take5.jpg": "take5", "office/08_talk_to_him_picked.png": "talk", "office/02_be_polite_lifted.png": "polite"}
    frames, events, starts = [], [], {}
    t0 = 0.0
    for f, sec, ev in SHOTS:
        starts[f] = t0
        img = L(f); n = int(round(sec * FPS)); shot = [img] * n
        for t, kind, txt in ev:
            events.append((t0 + t, kind, txt, sec))
            if kind == "mom":                                 # her mouth from the canon library, by the take's visemes
                take = np.asarray(mom_line(txt), np.float64)
                codes = GT.viseme_codes(take, txt, t, n, IPA.get(txt))
                shot = [MT.mouth(img, c) for c in codes]
            if kind == "father" and f in FSHOT:               # his mouth from the Father faces library (talk sheet)
                take = np.asarray(dv.father_line(txt), np.float64)
                codes = GT.viseme_codes(take, txt, t, n)
                shot = [FT.mouth(img, FSHOT[f], c) for c in codes]
        frames += shot; t0 += sec
    rep, rep_mix, _ = RA.build()
    t_rep = len(frames) / FPS
    frames += rep
    N = int(len(frames) / FPS * SR) + SR
    mix = np.zeros(N)
    AD = P("cain/vote_for_cain_final_1080x1920.mp4")
    for t, kind, txt, sec in events:
        if kind == "father":
            a = np.asarray(dv.father_line(txt), np.float64) * 1.6
        elif kind == "mom":
            a = np.asarray(mom_line(txt), np.float64) * 1.3
        elif kind == "beep":
            a = beep()
        elif kind == "shutter":
            a = shutter()
        elif kind == "ad":                                    # the office TV: the ad, low and dull, under the 1a/1b shots
            raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", "12.5", "-i", AD, "-t", "6.9", "-vn", "-ac", "1", "-ar",
                                  str(SR), "-f", "f64le", "-"], capture_output=True).stdout
            a = np.convolve(np.frombuffer(raw, np.float64), np.ones(24) / 24, "same") * 0.12
        s = int(t * SR); e = min(N, s + len(a)); mix[s:e] += a[:e - s]
    s = int(t_rep * SR); mix[s:s + len(rep_mix)] += rep_mix[:N - s]
    if os.environ.get("FTM_SFX", "1") == "1":                  # hall and street effects, synthesised (ftm_street_sfx_v1)
        import ftm_street_sfx_v1 as SX
        mix += SX.layer(N, starts)
    mix += np.random.default_rng(11).normal(0, 0.002, N)        # room tone
    return frames, mix[:int(len(frames) / FPS * SR)], t_rep


if __name__ == "__main__":
    out = sys.argv[1]
    frames, mix, t_rep = build(); print("frames", len(frames), "s %.1f, report from %.1f s" % (len(frames) / FPS, t_rep))
    wav = "/tmp/ftm_insert_mix.wav"; sf.write(wav, mix, SR)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H), "-r", str(FPS),
                          "-i", "-", "-i", wav, "-af", "volume=-3dB,loudnorm=I=-15:TP=-2.5:LRA=11,alimiter=limit=0.7:level=false",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-colorspace", "bt709",
                          "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                          "-shortest", out], stdin=subprocess.PIPE)
    for f in frames:
        p.stdin.write(cv2.cvtColor(f, cv2.COLOR_BGR2RGB).tobytes())
    p.stdin.close(); p.wait(); print("wrote", out)
