"""HERO SAVES TWO: the two decided lines, voiced with Kokoro the series' way (uptimez/CLAUDE.md "Look and voices",
docs/lessons.md on voices). Only lines Tomas picked in the 19 Dec grill are voiced (lesson 265):
  PAM   "Some blow up. Others put out fires."   (her own line; Pam voice A, bf_emma, as in episodes 8-14: sound_xmas)
  RUBY  "See you on Good Morning, Ruby!"        (new voice: audition A/B/C, Tomas picks by ear)
Practice taken from the repo:
  - each sentence voiced alone and joined with a set pause (of_voices: Kokoro runs full stops together, 0.05-0.11 s);
    each part trimmed tight first so the pause is the one we set;
  - three takes at x1.0/0.97/1.03, keep the one with the smallest sample jump (sound_xmas.best_take: no clicks);
  - British voices with lang en-gb (lesson 197); dry, no room reverb (Tomas, 23 Nov);
  - Whisper (sherpa-onnx base.en) in three windows, letter match >= 0.88 with the key word heard (sound_fs._match);
    a line passes at 2 of 3; the recognizer's own text is printed for every take (lesson: read it, not the count);
  - the same check again through the mix chain once the mix exists (lesson 387: "Some shit, others scoop." passed dry
    and failed in the mix).
  python3 ruby_tv_voices.py takes      -> voices/pam_line.wav, voices/ruby_<A|B|C>.wav, voices/takes.json
  python3 ruby_tv_voices.py audition   -> voices/ruby_audition.mp4 (the three Ruby voices on her R09 still, then Pam)
Needs src/models (or KOKORO_DIR) and ASR_DIR (default /home/claude/models/asr/sherpa-onnx-whisper-base.en)."""
import os
import sys
import json
import subprocess
import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "../../src")
sys.path.insert(0, SRC)
_cwd = os.getcwd(); os.chdir(SRC)                 # the series' sound modules load their models relative to src/
import sound_xmas as sx
import sound_fs as sfs
os.chdir(_cwd)

SR = sx.SR
OUT = os.path.join(HERE, "voices")
STOP = 0.35                                       # the pause between Pam's two sentences (the Client's, of_voices)
PAM = ("Some blow up. Others put out fires.", "Some, blow up.|Others put out fires.", "fires")
# The give has a comma (the caption has none): "Some blow up." was heard "Some blow up HERE" 3 of 3 (its p released as a
# syllable). Tested 12 ways (19 Dec): the comma, the part cut at its last voiced 10 ms and faded 60 ms -> 3 of 3 clean.
RUBY_LINE = ("See you on Good Morning, Ruby!", "ruby")
RUBYS = {   # voice, speed, note: an American morning-TV host, bright on air (her ON AIR smile)
    "A": ("af_heart", 1.05, "warm, bright, the default anchor"),
    "B": ("af_nova", 1.05, "crisp, a little brassy"),
    "C": ("af_sarah", 1.05, "polished, sing-song sign-off"),
}


def tight(a, keep=0.03):
    """cut a part's own breath and tail (of_voices._tight), so the joined silence is the pause we set."""
    w = int(0.01 * SR)
    e = np.array([np.sqrt(np.mean(a[i:i + w] ** 2)) for i in range(0, max(1, len(a) - w), w)])
    on = np.nonzero(e > e.max() * 0.04)[0]
    if not len(on):
        return a
    k = int(keep * SR)
    return a[max(0, on[0] * w - k):min(len(a), (on[-1] + 1) * w + k)]


def pam():
    parts = []
    for i, p in enumerate(PAM[1].split("|")):
        if i == 0:                                                        # "up": no released p, no tail
            a = tight(sx.pam_line(p, "A"), keep=0.0)
            n = int(0.06 * SR); a[-n:] *= np.linspace(1, 0, n)
        else:
            a = tight(sx.pam_line(p, "A"))
        parts.append(a)
    return np.concatenate([parts[0], np.zeros(int(STOP * SR)), parts[1]])


def ruby(key):
    v, sp, _ = RUBYS[key]
    return tight(sx.best_take(RUBY_LINE[0], v, sp, "en-us"))


def recognizer():
    import sherpa_onnx as so_
    d = os.environ.get("ASR_DIR", "/home/claude/models/asr/sherpa-onnx-whisper-base.en") + "/"
    return so_.OfflineRecognizer.from_whisper(encoder=d + "base.en-encoder.int8.onnx", decoder=d + "base.en-decoder.int8.onnx",
                                              tokens=d + "base.en-tokens.txt")


def heard3(r, a):
    a16 = np.interp(np.linspace(0, len(a) - 1, int(len(a) * 16000 / SR)), np.arange(len(a)), a)
    pad = np.zeros(4800)
    out = []
    for w in (a16, np.concatenate([pad, a16]), np.concatenate([a16, pad])):
        s = r.create_stream(); s.accept_waveform(16000, w.astype(np.float32)); r.decode_stream(s)
        out.append(s.result.text.strip())
    return out


def takes():
    os.makedirs(OUT, exist_ok=True)
    r = recognizer()
    meta = {}
    jobs = [("pam_line", pam(), PAM[0], PAM[2])] + [("ruby_" + k, ruby(k), RUBY_LINE[0], RUBY_LINE[1]) for k in RUBYS]
    for name, a, line, key in jobs:
        sf.write(f"{OUT}/{name}.wav", a.astype(np.float32), SR)
        h = heard3(r, a)
        want = " ".join(sfs._words(line))
        ok = sum(1 for x in h if sfs._match(x, want, key))
        meta[name] = dict(text=line, len=round(len(a) / SR, 2), asr=h, ok=ok,
                          peak_dbfs=round(20 * np.log10(np.abs(a).max() + 1e-9), 1),
                          clipped=float(np.mean(np.abs(a) > 0.99)))
        print("%-9s %4.2f s  %d/3  %s" % (name, len(a) / SR, ok, " | ".join(h)), flush=True)
    json.dump(meta, open(f"{OUT}/takes.json", "w"), indent=1)


def audition():
    """One mp4: Ruby on her R09 still with A/B/C on screen, each voice twice, then Pam's line once, on a plain card."""
    import cv2
    import cairo
    still = cv2.imread("/tmp/hero/hero_09.png")                # the board's R09 wave (ruby_tv_hero_board_v1.py)
    W, H, FPS = 540, 960, 10
    segs = []
    for k, (v, sp, note) in RUBYS.items():
        a, _ = sf.read(f"{OUT}/ruby_{k}.wav")
        segs.append((f"RUBY {k}: {v}", note, np.concatenate([np.zeros(int(0.4 * SR)), a, np.zeros(int(0.6 * SR)), a,
                                                            np.zeros(int(0.6 * SR))]), still))
    a, _ = sf.read(f"{OUT}/pam_line.wav")
    segs.append(("PAM (voice A, bf_emma)", "the line, as the series' Pam", np.concatenate([np.zeros(int(0.4 * SR)), a,
                                                                                        np.zeros(int(0.8 * SR))]), None))
    audio, frames = [], []
    for title, note, a, img in segs:
        n = int(np.ceil(len(a) / SR * FPS)); a = np.concatenate([a, np.zeros(n * SR // FPS - len(a))]); audio.append(a)
        base = cv2.resize(img, (W, H)) if img is not None else np.full((H, W, 3), (60, 40, 120), np.uint8)
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
        c.set_source_rgba(0, 0, 0, 0.7); c.rectangle(0, 820, W, 140); c.fill()
        c.select_font_face("Inter", 0, 1); c.set_font_size(30); c.set_source_rgb(1, 1, 1); c.move_to(20, 868); c.show_text(title)
        c.set_font_size(20); c.move_to(20, 905); c.show_text(note)
        lay = np.ndarray((H, W, 4), np.uint8, s.get_data(), 0, (s.get_stride(), 4, 1))
        al = lay[..., 3:4] / 255.0
        fr = (base * (1 - al) + lay[..., :3]).astype(np.uint8)
        frames += [fr] * n
    a = np.concatenate(audio); a = a / np.abs(a).max() * 0.7
    sf.write("/tmp/_aud.wav", a.astype(np.float32), SR)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-i", "/tmp/_aud.wav", "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "192k", "-shortest", f"{OUT}/ruby_audition.mp4"], stdin=subprocess.PIPE)
    for f in frames:
        p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait()




# ---- v2 (19 Dec grill: Ruby voices the report; voice C; "pauses like TV news") -------------------------------------
# A news anchor's rhythm: a short lift after the slug ("Breaking:"), a full beat between sentences, a longer turn
# before the next item ("Now, the weather."). Each part is voiced alone (Kokoro runs stops together) and joined with
# these pauses; "|" = a sentence break (0.45 s), "|:" after a slug (0.30 s), "||" = a change of item (0.70 s).
PAUSE = {"|": 0.45, "|:": 0.30, "||": 0.70}
PAUSE_FAST = {"|": 0.25, "|:": 0.15, "||": 0.40}     # v2.2 pacing grill (19 Dec): fast morning TV; v2.1 takes kept in voices/v2_slow
RUBY_V2 = [   # name, the caption, the gives to try in order (the first that Whisper hears 3/3 wins), key word
    ("r1", "Breaking: an explosion at UptimeZ.",
     ["Breaking!|An explosion at Uptime Z.", "Breaking!|:An explosion at Uptime Z."],   # v2.2: with the fast
     # 0.15 s slug pause "Breaking" was heard "Braking" again (1 of 3); a 0.25 s pause: 3 of 3 clean   # "Breaking:" was heard "Braking" 3/3 (also at 0.95, "Brayking");
     # "Breaking!" at 1.05: "Breaking" 3/3 (19 Dec). The caption keeps the colon,
     "explosion"),
    ("r2", "Office manager Pam saved two lives.",
     ["Office manager Pam|saved two lives.", "Office manager Pam saved two lives.", "Office manager, Pam, saved two lives."],
     "lives"),
    ("r3", "Sadly, our CEO is missing. Rumor has it he's the son of a mafia boss. Now, the weather.",
     ["Sadly, our C.E.O. is missing.|Rumor has it, he's the son of a mafia boss.||Now, the weather.",
      "Sadly, our C.E.O. is missing.|Rumor has it he's the son of a mafia boss.||Now, the weather."],
     "mafia"),
    ("r4", "See you on Good Morning, Ruby!", ["See you on Good Morning, Ruby!"], "ruby"),
]


def ruby_give(give):
    import re
    v, sp, _ = RUBYS["C"]
    out = []
    for p in re.split(r"(\|\||\|:|\|)", give):                # the longest separator first
        if p in PAUSE:
            out.append(np.zeros(int(PAUSE[p] * SR)))
        elif p.strip():
            out.append(tight(sx.best_take(p.strip(), v, sp, "en-us")))
    return np.concatenate(out)


def takes_v2():
    os.makedirs(OUT, exist_ok=True)
    r = recognizer()
    meta = {}
    for name, line, gives, key in RUBY_V2:
        want = " ".join(sfs._words(line.replace("UptimeZ", "uptime z")))
        best = None
        for g in gives:
            a = ruby_give(g)
            h = heard3(r, a)
            ok = sum(1 for x in h if sfs._match(x.replace("Uptime Z", "uptime z").replace("UptimeZ", "uptime z"), want, key))
            print("  %s try %d/3  %-70s | %s" % (name, ok, g, " | ".join(h)), flush=True)
            if best is None or ok > best[0]:
                best = (ok, a, g, h)
            if ok == 3:
                break
        ok, a, g, h = best
        sf.write(f"{OUT}/ruby_{name}.wav", a.astype(np.float32), SR)
        meta[name] = dict(text=line, give=g, len=round(len(a) / SR, 2), asr=h, ok=ok)
        print("%s %4.2f s %d/3 %s" % (name, len(a) / SR, ok, g), flush=True)
    json.dump(meta, open(f"{OUT}/takes_v2.json", "w"), indent=1)


# ---- Ruby's mouths (lesson 256: shapes from phonemes, not loudness) -------------------------------------------------
# Each take is parts joined by digital-zero pauses; each part's phonemes (Kokoro's own phonemizer) are spread over its
# voiced frames, vowels twice the time of consonants, every m/b/p and f/v at least one drawing; sampled on 12 fps.
VIS = {}
for ch in "æɑaʌɐ": VIS[ch] = "A"
for ch in "eɛiɪɝ": VIS[ch] = "E"
for ch in "oɔɒ": VIS[ch] = "O"
for ch in "uʊw": VIS[ch] = "U"
for ch in "mbp": VIS[ch] = "M"
for ch in "fv": VIS[ch] = "F"
VIS["l"] = "L"
VOWEL = set("æɑaʌɐeɛiɪɝoɔɒuʊəɚ")
FPS_M = 12


def _parts(a):
    """(start, end) samples of each voiced part: split at runs of exact zeros >= 0.25 s (the pauses we inserted)."""
    z = np.abs(a) == 0
    spans, i, n, start = [], 0, len(a), 0
    while i < n:
        if z[i]:
            j = i
            while j < n and z[j]:
                j += 1
            if j - i >= int(0.12 * SR):                          # v2.2: the fast pauses are 0.15 s
                spans.append((start, i)); start = j
            i = j
        else:
            i += 1
    spans.append((start, n))
    return [(s0, s1) for s0, s1 in spans if s1 - s0 > int(0.05 * SR)]


def _part_visemes(seg, text, K):
    ph = [c for c in K.tokenizer.phonemize(text, "en-us") if c not in "ˈˌː.,!?:;\u2014- "]
    hop = SR // FPS_M
    nfr = max(1, int(np.ceil(len(seg) / hop)))
    rms = np.array([np.sqrt(np.mean(seg[i * hop:(i + 1) * hop] ** 2)) if i * hop < len(seg) else 0 for i in range(nfr)])
    voiced = rms > rms.max() * 0.10
    vidx = np.nonzero(voiced)[0]
    out = ["X"] * nfr
    if not len(vidx) or not ph:
        return out
    w = np.array([2.0 if c in VOWEL else 1.0 for c in ph]); edges = np.concatenate([[0], np.cumsum(w)]) / w.sum()
    for k, f in enumerate(vidx):                                  # each voiced frame: the phoneme at its position
        pos = (k + 0.5) / len(vidx)
        i = min(len(ph) - 1, int(np.searchsorted(edges, pos, side="right") - 1))
        out[f] = VIS.get(ph[i], "C")
    for i, c in enumerate(ph):                                    # every m/b/p, f/v gets its drawing
        if VIS.get(c) in ("M", "F"):
            k = min(len(vidx) - 1, int((edges[i] + edges[i + 1]) / 2 * len(vidx)))
            out[vidx[k]] = VIS[c]
    for f in range(nfr):                                          # a short silence inside a part: lips closed
        if out[f] == "X" and 0 < f < nfr - 1 and voiced[:f].any() and voiced[f:].any():
            out[f] = "M"
    return out


def visemes_v2():
    K = sx.si.K
    meta = json.load(open(f"{OUT}/takes_v2.json"))
    res = {}
    for name, line, gives, key in RUBY_V2:
        a, _ = sf.read(f"{OUT}/ruby_{name}.wav")
        import re
        texts = [t.strip() for t in re.split(r"\|\||\|:|\|", meta[name]["give"]) if t.strip()]
        spans = _parts(a)
        assert len(spans) == len(texts), (name, len(spans), texts)
        hop = SR // FPS_M
        seq = ["X"] * int(np.ceil(len(a) / hop))
        for (s0, s1), t in zip(spans, texts):
            v = _part_visemes(a[s0:s1], t, K)
            f0 = s0 // hop
            seq[f0:f0 + len(v)] = v
        res[name] = dict(fps=FPS_M, seq="".join(seq), parts=[[round(s0 / SR, 3), round(s1 / SR, 3)] for s0, s1 in spans])
        print(name, res[name]["parts"], res[name]["seq"])
    json.dump(res, open(f"{OUT}/visemes_v2.json", "w"), indent=1)


if len(sys.argv) > 2 and sys.argv[2] == "fast":
    PAUSE.update(PAUSE_FAST)

if __name__ == "__main__":
    {"takes": takes, "audition": audition, "takes_v2": takes_v2, "visemes_v2": visemes_v2}[sys.argv[1]]()
