"""The Double Agent split into 15a and 15b (split plan v1, Tomas /grill-me 8 Dec): the 13 new lines.

Same voices as rough cut v21 (da_voices.take: Don am_onyx, Pam bf_emma, Father voice B; Sofia af_bella via
sound_bc.sofia; the robot = Don's take robotized as da_runner). Dry. Four speeds per line, Whisper in three windows,
a short line also with the line before as context (lesson 121); the pick as da_voices: most exact, most heard,
nearest to B.
  python3 da_split_voices.py   -> da_voices/takes/sp_<id>_<A-D>.wav and sp_takes.json
"""
import json
import os
import sys

import numpy as np
import soundfile as sf

import da_voices as dv
import sound_bc as bc
import sound_ob as ob
import sound_fs as sfs

SR = 48000
OUT = "da_voices/takes"
# id, episode, shot, who, the line, what the voice is given (None = the line), gain
LINES = [
    ("a1", "15a", "1.5", "DON", "Forget them.", None, 1.0),
    ("a2", "15a", "1.5", "ROBOT", "Four cents each.", None, 1.0),
    ("a3", "15a", "2.2", "SOFIA", "Who's this?", None, 1.0),
    ("a4", "15a", "2.2", "FATHER", "An expense.", None, 1.0),
    ("a5", "15a", "2.4", "DON", "I want you to spy on me.", None, 1.0),
    ("a6", "15a", "2.4", "PAM", "For you?", "...For you?", 0.85),
    ("a7", "15a", "2.4", "DON", "That's what I said.", None, 1.0),
    ("a8", "15a", "3.4", "DON", "Mom! That's for them!", "Mom! That's for THEM!", 1.0),
    ("a9", "15a", "5.2", "DON", "I'm fine.", None, 0.9),
    ("b1", "15b", "0.2", "DON", "I'm not fine.", None, 0.9),
    ("b2", "15b", "0.2", "ROBOT", "File a complaint.", None, 1.0),
    ("b3", "15b", "0.2", "DON", "With who?", None, 1.0),
    ("b4", "15b", "6.4", "DON", "Good. Keep spying on me.", None, 1.0),
    # 12 Dec (Tomas): two more exchanges between Don and the robot
    ("c1", "15a", "1.1", "DON", "Robots are not allowed.", None, 1.0),
    ("c2", "15a", "1.1", "ROBOT", "It's racism!", None, 1.0),
    ("c3", "15b", "7.4", "DON", "I will kill you!", "I will KILL you!", 1.0),   # (in place of "NOT THE CHAIR!")
    ("c4", "15b", "7.4", "ROBOT", "Threat logged.", None, 1.0),
    # 13 Dec (Tomas /grill-me, pick A): the silent Don-and-Mom shot gets an exchange
    ("d1", "15b", "5.4", "DON", "Pam is my double agent.", None, 1.0),
    ("d2", "15b", "5.4", "MOM", "Double means two, sweetheart.", None, 1.0),
    # 30 Dec (Tomas, 15a in two parts): the rule Mom hands back to him, said first
    ("n1", "15a2", "0.2", "DON", "Nobody crosses this line.", None, 1.0),
    ("n2", "15a2", "0.2", "ROBOT", "Nobody?", None, 1.0),
    ("n3", "15a2", "0.2", "DON", "Nobody!", None, 1.0),
]
SPEEDS = dv.SPEEDS


def take(who, txt, k):
    if who == "SOFIA":
        return bc.sofia(txt, k)
    if who == "ROBOT":                                       # as da_runner: Don's take, 4 semitones up, light metal
        import contextlib
        import io
        with contextlib.redirect_stdout(io.StringIO()):
            import sound_day1_v4 as d1
        a = np.asarray(bc.don(txt, 0.96 * k), dtype=np.float64)
        for cut in range(4):                                 # (robotize's carrier can be one sample short of the take)
            try:
                return d1.robotize(a[:len(a) - cut], semis=4, ring=0.18, comb=0.35)
            except ValueError:
                pass
        raise
    return dv.take(who, txt, k)


def main():
    os.makedirs(OUT, exist_ok=True)
    r = dv.recognizer()
    only = sys.argv[1:]                                      # ids: make only these, keep the rest of sp_takes.json
    meta, prev = (json.load(open(OUT + "/sp_takes.json")) if only else {}), None
    for lid, ep, shot, who, line, give, gain in LINES:
        if only and lid not in only:
            continue
        rows = {}
        for L, k in SPEEDS.items():
            a = ob.trim(np.asarray(take(who, give or line, k), dtype=np.float64))
            a = a / (np.max(np.abs(a)) + 1e-9) * 0.5 * gain
            sf.write("%s/sp_%s_%s.wav" % (OUT, lid, L), a.astype(np.float32), SR)
            good, heard = dv.score(r, a, line, prev)
            want = sfs._words(line)
            exact = sum(1 for h in heard[:3] if sfs._words(h) == want)
            rows[L] = dict(len=round(len(a) / float(SR), 2), ok=good, exact=exact, asr=heard)
        best = sorted(rows, key=lambda L: (-rows[L]["exact"], -rows[L]["ok"], abs(SPEEDS[L] - SPEEDS["B"]), L))[0]
        b = rows[best]
        print("%-3s %-4s %-6s %-26s pick %s %.2f s  ok %d/3 exact %d/3 | %s" % (lid, shot, who, line, best, b["len"], b["ok"],
              b["exact"], " / ".join(b["asr"][:3])), flush=True)
        meta[lid] = dict(ep=ep, shot=shot, who=who, line=line, gain=gain, pick=best, len=b["len"], ok=b["ok"], takes=rows)
        w, _ = sf.read("%s/sp_%s_%s.wav" % (OUT, lid, best)); prev = (w, line)
    json.dump(meta, open(OUT + "/sp_takes.json", "w"), indent=1)
    bad = [k for k, m in meta.items() if (m.get("ok") or 3) < 2]
    print("heard at least 2 of 3: %d of %d%s" % (len(meta) - len(bad), len(meta), ("  FAILED: " + ", ".join(bad)) if bad else ""))


if __name__ == "__main__":
    main()
