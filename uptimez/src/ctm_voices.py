"""Coming to the Meeting: the takes for lines v3 (15 Dec, Tomas "darom"; the film may run long, trimmed at the end).

E16's sound stage reused (rv_voices: take(), the Whisper recognizer and score; rv_voices7: the three-takes pattern,
choose(), the audition); nothing there is changed. The series' voices, dry: Don am_onyx (sound_bc.don), Father voice
B (dh_voices, as 12-16), Sofía low and flat (sound_bc.sofia), the Client am_fenrir four semitones down
(sound_ob.client_line's voice, here with a speed). Three takes per line, A B C.

  "Hi, I'm on the li—" is given whole ("Hi, I'm on the list."): the glass leaf's slam cuts it in the mix, at "li".
  "Mm… approved." is given "Mm. Approved." at a sleepy speed.
  Lines 7-8 repeat 5-6 in the doorway, a touch tighter (faster).

  KOKORO_DIR=/home/claude/models/kokoro python3 ctm_voices.py takes   -> ctm_voices/<id>_<A-C>.wav, takes.json
  python3 ctm_voices.py audition                                       -> ../coming-to-the-meeting/ctm_voices_audition_v1.mp4
"""
import json
import os
import sys

import numpy as np
import soundfile as sf

import rv_voices as rv
import rv_voices7 as r7
import sound_ob as ob
import sound_fs as sfs
import sound_bc as bc

SR = rv.SR
OUT = "ctm_voices"
EP = "../coming-to-the-meeting/"
# id, shot, who, line, what the voice is given, note, speeds
LINES = [
    ("0.1_don", "0.1", "DON", "Mm… approved.", "Mm. Approved.", "asleep, a content mumble under Pam's rag", "SLEEP"),
    ("1.1_sofia", "1.1", "SOFIA", "Hi, I'm on the li—", "Hi, I'm on the list.", "bright, polite, to the intercom; "
     "the slam cuts it at 'li'", "N"),
    ("1.3_father", "1.3", "FATHER", "My men go in first.", None, "calm, eyes on the display, not on her", "N"),
    ("1.4b_father", "1.4b", "FATHER", "See you soon.", None, "the same calm; the doors close on 'soon'", "N"),
    ("2.3c_client", "2.3c", "CLIENT", "After you.", None, "courteous, low, with a small nod", "N"),
    ("2.3c_sofia", "2.3c", "SOFIA", "I know.", None, "flat, not unkind; she presses on the word", "N"),
    ("2.4_client", "2.4", "CLIENT", "After you.", None, "stuck in the doorway: the same courtesy, tighter", "T"),
    ("2.4_sofia", "2.4", "SOFIA", "I know.", None, "stuck: the same, neither moves", "T"),
]
OVERRIDE = {"1.4b_father": "B"}   # every take heard "I'll see you soon" (8 givings, onset trims: the low voice's onset);
                                  # the rule took C, heard "Thank you soon": B, by hand; Tomas's ear decides
SPEEDS = {"N": {"A": 0.90, "B": 0.96, "C": 1.02}, "SLEEP": {"A": 0.76, "B": 0.82, "C": 0.88},
          "T": {"A": 0.98, "B": 1.04, "C": 1.10}}


def take(who, txt, k):
    if who == "CLIENT":
        v, sp, semis, _ = ob.CANDS[ob.CLIENT]
        return bc.norm(ob.warm(ob.so.pitch(ob.so.dry(txt, v, sp * k), semis)))
    return rv.take(who, txt, k)


def takes():
    os.makedirs(OUT, exist_ok=True)
    r = rv.recognizer()
    meta, prev = {}, None
    for lid, shot, who, line, give, note, sp in LINES:
        heard_line = give or line                      # what Whisper should hear (the whole word before the cut)
        rows = {}
        for L, k in SPEEDS[sp].items():
            a = ob.trim(np.asarray(take(who, give or line, k), dtype=np.float64))
            sf.write("%s/%s_%s.wav" % (OUT, lid, L), a.astype(np.float32), SR)
            good, heard = rv.score(r, a, heard_line, prev)
            want = sfs._words(heard_line)
            exact = sum(1 for h in heard[:3] if sfs._words(h) == want)
            rows[L] = dict(speed=k, len=round(len(a) / float(SR), 2), ok=good, exact=exact, asr=heard)
            print("%-12s %s %.2f %4.2f s  %d/3 exact %d/3  %-24s | %s" % (lid, L, k, rows[L]["len"], good, exact,
                  heard_line, " / ".join(heard[:3])), flush=True)
        pick = OVERRIDE.get(lid) or r7.choose(rows)
        meta[lid] = dict(shot=shot, who=who, text=line, given=give, note=note, takes=rows, pick_by_ear=None, pick=pick)
        w, _ = sf.read("%s/%s_%s.wav" % (OUT, lid, pick)); prev = (w, heard_line)
    json.dump(meta, open(OUT + "/takes.json", "w"), indent=1, ensure_ascii=False)
    print("picks: " + ", ".join("%s %s (%.2f s)" % (k, m["pick"], m["takes"][m["pick"]]["len"]) for k, m in meta.items()))
    bad = [k for k, m in meta.items() if max(t["ok"] for t in m["takes"].values()) < 2]
    print("heard 2 of 3 or better (best take): %d of %d%s" % (len(meta) - len(bad), len(meta),
          ("  NONE HEARD: " + ", ".join(bad)) if bad else ""))
    return not bad


def audition(out=EP + "ctm_voices_audition_v1.mp4"):
    keep = r7.OUT
    r7.OUT = OUT
    try:
        meta = json.load(open(OUT + "/takes.json"))
        json.dump(meta, open(OUT + "/takes7.json", "w"), indent=1, ensure_ascii=False)   # r7.audition reads takes7.json
        r7.audition(out)
    finally:
        r7.OUT = keep
        if os.path.exists(OUT + "/takes7.json"):
            os.remove(OUT + "/takes7.json")


if __name__ == "__main__":
    if sys.argv[1:] == ["takes"]:
        sys.exit(0 if takes() else 1)
    if sys.argv[1:] == ["audition"]:
        audition()
