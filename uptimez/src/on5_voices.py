"""OFFICE NOIR 5: The Red Thread. Stage 2 of series/production-process-v2.md: the voice audition (29 Nov). Script v4.
Nine lines:
  n1 1.3 SOFIA (narration) "One message."     n2 4.1 "One boss."    n3 5.2 "One glass."
  n4 5.9 "One key."                           n5 6.4 "One office."
  c1 5.5 THE CLIENT "To the lady."            d1 6.6 DON "Who authorized this?"
  m1 7.2 MOM "Who authorized this?"           p1 7.4 PAM "Some steal. Others knit."
Sofia's narration is auditioned three ways (her series voice af_bella, low and cool; each count ends on a full stop):
  A  2 semitones down, at 0.90, Office Noir 4's narrator chain (on4_voices.noir)
  B  3 semitones down, at 0.84
  C  2 semitones down, at 0.90, dry: no room, no tape (the series' dry-voice rule of 23 Nov, taken literally)
Reused: on4_voices (phrase, heard3, noir, _mp4), sound_bc.mom (voice F, quiet), sound_on (dry, pitch).
  KOKORO_DIR=/tmp/kokoro python3 on5_voices.py   -> ../office-noir-5/on5_voices_audition_v1.mp4, on5_voices/audition_v1/"""
import os
import json
import numpy as np
import soundfile as sf

os.environ.setdefault("KOKORO_DIR", "/tmp/kokoro")
import sound_on as so
import sound_bc as bc
import sound_fs as sfs
import on4_voices as v4

SR = so.SR
OUT = "on5_voices/audition_v1"
N = {"n1": "One message.", "n2": "One boss.", "n3": "One glass.", "n4": "One key.", "n5": "One office."}
KINDS = {"A": (0.90, -2.0, "noir", "af_bella, 2 semitones down, Noir 4's narrator chain"),
         "B": (0.84, -3.0, "noir", "af_bella, 3 down, slower"),
         "C": (0.90, -2.0, "dry", "af_bella, 2 down, dry: no room, no tape")}


def narr(key, kind):
    speed, semis, chain, _ = KINDS[kind]
    a, fall, f, p0, p1 = v4.phrase(N[key], "af_bella", "en-us", speed, (1.0, 0.96, 1.04, 0.92))
    a = v4.noir(a, semis) if chain == "noir" else bc.norm(so.pitch(a, semis))
    return a, dict(pitch_start=round(p0, 1), pitch_end=round(p1, 1), falls=bool(fall > 0))


def spoken():
    return [("c1", "THE CLIENT", "To the lady.", bc.norm(so.pitch(so.dry("To the lady.", "am_fenrir", 1.0), -4.0))),
            ("d1", "DON (the cop)", "Who authorized this?", bc.norm(so.dry("Who authorized this?", "am_onyx", 1.0))),
            ("m1", "MOM (quiet, voice F)", "Who authorized this?", bc.mom("Who authorized this?", 0.92)),
            ("p1", "PAM", "Some steal. Others knit.", pam_line())]


def granny_line(speed=0.92):
    """m0, 1.2 (script v6, Tomas 29 Nov: Sofia knows Mom, so the line is Mom's): the granny, sweet and quiet, voice F."""
    return bc.mom("Just a granny, dear.", speed)


def pam_line(gap=0.35):
    """One take with a comma at Pam's pace 1.00, the pause opened at the envelope's dip (a word boundary). Item by item,
    "steal" is heard as "steel / stealer" and "knit" as "net" at every pace (29 Nov, 24 takes); in one phrase at 1.00 it is 3 of 3."""
    import scipy.signal as sg
    a = so.dry("Some steal, others knit.", "bf_emma", 1.0, "en-gb")
    env = np.sqrt(sg.lfilter(*sg.butter(1, 30 / (SR / 2), "low"), a ** 2) + 1e-12)
    i0, i1 = int(len(a) * 0.30), int(len(a) * 0.65)
    k = i0 + int(np.argmin(env[i0:i1]))
    f = int(0.008 * SR)
    left, right = a[:k].copy(), a[k:].copy()
    left[-f:] *= np.linspace(1, 0, f); right[:f] *= np.linspace(0, 1, f)
    return bc.norm(np.concatenate([left, np.zeros(int(gap * SR)), right]))


def check(a, text):
    want = " ".join(sfs._words(text))
    h = v4.heard3(a)
    return h, sum(1 for x in h if sfs._match(x, want))


def main(out="../office-noir-5/on5_voices_audition_v1.mp4"):
    os.makedirs(OUT, exist_ok=True)
    seq, cards, t, meta = [np.zeros(int(0.5 * SR))], [], 0.5, []
    for kind in KINDS:
        t0 = t
        for key in N:
            a, m = narr(key, kind)
            h, ok = check(a, N[key])
            sf.write("%s/%s_%s.wav" % (OUT, key, kind), a.astype(np.float32), SR)
            m.update(key=key, kind=kind, text=N[key], len=round(len(a) / SR, 2), asr=h, ok=ok); meta.append(m)
            seq += [a, np.zeros(int(0.8 * SR))]; t += len(a) / SR + 0.8
            print("%s %s %5.2f s  heard %d/3  falls %s | %s" % (key, kind, m["len"], ok, m["falls"], h[0]), flush=True)
        cards.append((t0 - 0.3, t, [("SOFIA, narration %s" % kind, 34), (KINDS[kind][3], 20), ('"One message. One boss. One glass. One key. One office."', 26)]))
        seq.append(np.zeros(int(0.6 * SR))); t += 0.6
    for key, who, text, a in spoken():
        h, ok = check(a, text)
        sf.write("%s/%s.wav" % (OUT, key), a.astype(np.float32), SR)
        meta.append(dict(key=key, who=who, text=text, len=round(len(a) / SR, 2), asr=h, ok=ok))
        cards.append((t - 0.3, t + len(a) / SR + 0.5, [(who, 34), ('"%s"' % text, 28)]))
        seq += [a, np.zeros(int(0.9 * SR))]; t += len(a) / SR + 0.9
        print("%s %-20s %5.2f s  heard %d/3 | %s" % (key, who, len(a) / SR, ok, h[0]), flush=True)
    json.dump(meta, open(OUT + "/takes.json", "w"), indent=1)
    v4._mp4(np.concatenate(seq), cards, out)


LINES = {  # key: (shot, who, text, lead into the shot)
    "n1": ("1.3", "SOFIA_N", "One message.", 0.3), "n2": ("4.1", "SOFIA_N", "One boss.", 0.5),
    "n3": ("5.2", "SOFIA_N", "One glass.", 1.9),        # as the pills go in, after the cap's pop
    "n4": ("5.9", "SOFIA_N", "One key.", 1.6),          # as she holds the ring up
    "n5": ("6.4", "SOFIA_N", "One office.", 1.6),       # as the lamp comes down over her
    "c1": ("5.5", "CLIENT", "To the lady.", 0.5), "d1": ("6.6", "DON", "Who authorized this?", 0.8),
    "m1": ("7.2", "MOM", "Who authorized this?", 0.5), "p1": ("7.4", "PAM", "Some steal. Others knit.", 0.3)}
TAIL = 0.5


def shots(script="../office-noir-5/office-noir-5-script-v4.md"):
    """The plan: every shot of the hand-written script with its planned length and what we see (first sentence)."""
    import re
    out = []
    for sid, d, what in re.findall(r"^\| (\d\.\d+) \| [\d.]+ \+([\d.]+) \| [^|]*\|([^|]*)\|", open(script).read(), re.M):
        w = re.sub(r"\*\*[^*]*\*\*\s*", "", what).strip()
        out.append((sid, float(d), w.split(". ")[0][:70]))
    return out


def timing(kind="A", out_json="../office-noir-5/on5_timing_v1.json", out_mp4="../office-noir-5/on5_voices_timing_v1.mp4"):
    d = "on5_voices/takes_v1"; os.makedirs(d, exist_ok=True)
    sp = {k: a for k, _, _, a in spoken()}
    by = {}
    for k, (sid, who, text, lead) in LINES.items():
        a = narr(k, kind)[0] if who == "SOFIA_N" else sp[k]
        h, ok = check(a, text)
        sf.write("%s/%s.wav" % (d, k), a.astype(np.float32), SR)
        by[sid] = (k, a, dict(key=k, shot=sid, who=who, text=text, len=round(len(a) / SR, 2), asr=h, ok=ok, lead=lead))
    t, rows, cards, audio = 0.0, [], [], np.zeros(int(120 * SR))
    for sid, plan, what in shots():
        dur, row = plan, dict(shot=sid, start=round(t, 2), planned=plan, what=what)
        lines_ = [(sid, 40), (what, 20)]
        if sid in by:
            k, a, m = by[sid]
            dur = max(plan, round(m["lead"] + m["len"] + TAIL, 2))
            i0 = int((t + m["lead"]) * SR); audio[i0:i0 + len(a)] += a
            row.update(line=k, who=m["who"], text=m["text"], line_start=round(t + m["lead"], 2), line_len=m["len"], asr_ok=m["ok"])
            lines_.append(('%s: "%s"' % (m["who"].replace("SOFIA_N", "N"), m["text"]), 26))
        cards.append((t, t + dur, lines_)); row["dur"] = round(dur, 2); rows.append(row); t += dur
    meta = dict(script="office-noir-5-script-v4.md", narration=kind, narration_note=KINDS[kind][3], length=round(t, 2),
                planned=round(sum(p for _, p, _ in shots()), 2), lines={m["key"]: m for (_, _, m) in by.values()}, shots=rows)
    json.dump(meta, open(out_json, "w"), indent=1)
    v4._mp4(audio[:int(t * SR)], cards, out_mp4)
    bad = [k for k, m in meta["lines"].items() if m["ok"] < 2]
    print("length %.2f s (planned %.2f), %d lines, voice %.1f s, failed: %s" % (t, meta["planned"], len(by), sum(m["len"] for m in meta["lines"].values()), bad or "none"))
    for r in rows:
        if r["dur"] > r["planned"]:
            print("  %s longer: %.2f -> %.2f (%s)" % (r["shot"], r["planned"], r["dur"], r["text"]))
    return meta


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "timing":
        m = timing(sys.argv[2] if len(sys.argv) > 2 else "A")
        sys.exit(1 if any(v["ok"] < 2 for v in m["lines"].values()) else 0)
    main()
