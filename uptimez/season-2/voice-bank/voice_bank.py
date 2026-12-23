"""UptimeZ season 2 voice bank: picked lines voiced once, chosen for how they survive the MIX, kept for reuse.

Why (E01 Breaking, 21 Dec): short lines ("Not now.", "Keep it there.", "Better.") were 6/6 alone and 1-2/3 in the
mix; any small change to the mix flipped the speech gate. A take is now chosen by its score in mix-like probes:
  - the take after its cue line (a lone word gets the previous line as context),
  - under the show's music bed ducked as in the mix (-27 dB, x0.20 under a line) with room tone, three bed offsets,
  - cut where the mix check cuts it: 0.2 s before, and at most `room_after` s after (the next line's start).
Each probe is heard three ways (heard3); the score is the number of matches out of 3 x len(probes) x 1.
Kept takes go to voice-bank/<who>/<slug>.wav with index.json (text, give, tempo, alone, mix score, length), so the
next film asks the bank first:  wav = voice_bank.get("father", "Not now.")  (None when not banked).

  python3 voice_bank.py father "Not now." --ctx "Hi, Dad!:don" --after 0.04 --gives "Not now.|Not. Now.|Not now!"
"""
import os
import re
import sys
import json
import argparse
import subprocess
import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
INDEX = os.path.join(HERE, "index.json")
EP = os.path.join(HERE, "../episodes/01-breaking")
sys.path.insert(0, EP)
MUSIC = "/mnt/user-data/uploads/56f17686-Good_Morning_Ruby___breaking_news_theme_A.mp3"
TEMPI = (1.0, 1.06, 0.95)


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def _index():
    return json.load(open(INDEX)) if os.path.exists(INDEX) else {}


def get(who, text):
    """the banked take (np.float32 at the voices' rate) or None."""
    e = _index().get(f"{who}/{slug(text)}")
    if not e:
        return None
    return sf.read(os.path.join(HERE, e["file"]))[0]


def _tempo(a, sr, k):
    if k == 1.0:
        return a
    sf.write("/tmp/_vb_in.wav", a.astype(np.float32), sr)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/_vb_in.wav", "-af", f"atempo={k}", "/tmp/_vb_out.wav"],
                   check=True)
    return sf.read("/tmp/_vb_out.wav")[0]


def _bed(sr):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", MUSIC, "-ac", "1", "-ar", str(sr), "/tmp/_vb_mus.wav"], check=True)
    m = sf.read("/tmp/_vb_mus.wav")[0]
    return m / (np.sqrt(np.mean(m ** 2)) + 1e-9) * 10 ** (-27 / 20)


def _db(a, d):
    return a / (np.sqrt(np.mean(a ** 2)) + 1e-9) * 10 ** (d / 20)


def score(r, rv, take, text, key, sr, ctx=None, room_after=0.3, bed=None):
    """(alone /6, mix /9): alone with its cue, and in three bed probes cut like the mix check."""
    sfs = rv.sfs
    want = " ".join(sfs._words(text.replace("UptimeZ", "uptime z")))
    cue = ctx[0] if ctx is not None else None
    want_c = (" ".join(sfs._words(ctx[1])) + " " + want) if ctx is not None else want
    probe = np.concatenate([cue, np.zeros(int(0.3 * sr)), take]) if cue is not None else take
    h = rv.heard3(r, probe) + rv.heard3(r, np.concatenate([probe, np.zeros(int(0.6 * sr))]))
    alone = sum(1 for x in h if sfs._match(x, want_c, key))
    mix = 0
    v = _db(take, -20)
    for off in (3.0, 11.0, 19.0):
        lead, tail = int(0.2 * sr), int(room_after * sr)
        seg = np.concatenate([np.zeros(lead), v, np.zeros(tail)])
        b = bed[int(off * sr):int(off * sr) + len(seg)] * 0.20
        n = _db(np.random.default_rng(int(off)).standard_normal(len(seg)), -60)
        hh = rv.heard3(r, seg + b + n)
        mix += sum(1 for x in hh if sfs._match(x, want, key))
    return alone, mix


def bank(who, text, gives, key, ctx=None, room_after=0.3, film=None):
    """film: a callable take -> (ok/3, heard) that hears the take in a film's own mix (e01_sound.in_mix); when given it
    ranks first, because the generic probe scored 9/9 on takes that the E01 mix then heard 0-1/3."""
    import e01_voices as EV                      # the season's voice per character (dispatch kept in one place)
    rv, sr = EV.rv, EV.SR
    r = rv.recognizer()
    bed = _bed(sr)
    cue = None
    if ctx:
        ctext, cwho = ctx
        cue = (get(cwho, ctext) if get(cwho, ctext) is not None else EV.voice(cwho, ctext), ctext)
    best = None
    for g in gives:
        base = EV.voice(who, g)
        for k in TEMPI:
            a = _tempo(base, sr, k)
            al, mx = score(r, rv, a, text, key, sr, cue, room_after, bed)
            fm, fh = film(a) if film else (0, [])
            print("  %-8s %-22s x%.2f  alone %d/6  mix %d/9  film %s  %.2f s  %s" % (
                who, g, k, al, mx, "%d/3" % fm if film else "-", len(a) / sr, " | ".join(fh)), flush=True)
            cand = (fm * 10 + mx + al / 6.0, al, mx, g, k, a, fm)
            if best is None or cand[0] > best[0]:
                best = cand
            if al == 6 and mx == 9 and (not film or fm == 3):
                break
        if best[1] == 6 and best[2] == 9 and (not film or best[6] == 3):
            break
    _, al, mx, g, k, a, fm = best
    os.makedirs(os.path.join(HERE, who), exist_ok=True)
    f = f"{who}/{slug(text)}.wav"
    sf.write(os.path.join(HERE, f), a.astype(np.float32), sr)
    idx = _index()
    idx[f"{who}/{slug(text)}"] = dict(who=who, text=text, give=g, tempo=k, alone=al, mix=mx, room_after=room_after,
                                     len=round(len(a) / sr, 2), file=f, context=ctx[0] if ctx else None,
                                     film=("%d/3" % fm) if film else None)
    json.dump(idx, open(INDEX, "w"), indent=1, ensure_ascii=False)
    print("BANKED %s/%s: %s x%.2f alone %d/6 mix %d/9 film %s" % (who, slug(text), g, k, al, mx, fm if film else "-"))
    return a


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("who"); ap.add_argument("text")
    ap.add_argument("--gives", default=None); ap.add_argument("--key", default=None)
    ap.add_argument("--ctx", default=None, help="cue text:who")
    ap.add_argument("--after", type=float, default=0.3, help="seconds to the next line in the film")
    ap.add_argument("--line", default=None, help="E01 line id: also hear each take in E01's own mix")
    A = ap.parse_args()
    gives = A.gives.split("|") if A.gives else [A.text]
    key = A.key or [w for w in re.findall(r"[a-z]+", A.text.lower())][-1]
    ctx = tuple(A.ctx.rsplit(":", 1)) if A.ctx else None
    film = None
    if A.line:
        import e01_sound as ES
        film = lambda take: ES.in_mix(A.line, take)
    bank(A.who, A.text, gives, key, ctx, A.after, film)
