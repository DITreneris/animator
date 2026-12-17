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


# lines v5 (16 Dec, ledger 134, the dialogue grill): the new lines, takes of their own (takes2.json); LINES above and
# takes.json untouched. The guard is a new voice: three candidates (one take each), Tomas picks by ear. Pam is E16's
# (rv_voices.take PAM, bf_emma): the same office, the next scene. Don asleep at SLEEP speeds, as "Mm… approved."
LINES2 = [
    ("1.5_sofia", "1.5", "SOFIA", "Charming. In a historical sense.", None, "alone at the call button, to herself; "
     "dry, after the doors shut on Father", "N"),
    ("2.2_client", "2.2", "CLIENT", "Going up?", None, "polite, both stopped at the lift door at once", "N"),
    ("2.2_sofia", "2.2", "SOFIA", "Professionally, yes.", None, "flat, dead serious; no smile in the voice", "N"),
    ("2.5_sofia", "2.5", "SOFIA", "He's expecting you.", None, "the receptionist's line, cool, under Don's portrait", "N"),
    ("2.5_client", "2.5", "CLIENT", "Is he awake?", None, "even, a real question; the cut to the sleeping Don answers", "N"),
    ("3.6_guard", "3.6", "GUARD", "Clear.", None, "flat, final, eyes front; under his own forehead print", "GUARD"),
    ("3.6b_pam", "3.6b", "PAM", "Not anymore.", None, "on the stool, rag up; tired, not angry", "N"),
    ("K1_don", "K1", "DON", "Move tomorrow to Friday.", "Move tomorrow. To Friday.", "asleep under REVIEW TOMORROW; "
     "a content mumble, the loop's \"Mm… approved.\" answers it", "SLEEP"),
]
# letter -> (voice or (voice, voice, share), speed, semitones, note): dh_voices.one's spec
GUARD = {
    "A": ("am_michael", 0.88, -4.0, "deep, flat, American"),
    "B": ("bm_daniel", 0.90, -3.0, "British, clipped, cold"),
    "C": (("am_echo", "am_onyx", 0.35), 0.86, -5.0, "the lowest, a wall talking"),
}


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


# lines v6 (16 Dec, ledger 148, the quiet-stretch grill): takes3.json; LINES2 and takes2.json untouched
LINES3 = [
    ("1.7_father", "1.7", "FATHER", "Check his office.", None, "calm, under Don's portrait, eyes up at it; an "
     "order, not a question", "N"),
    ("3.2_don", "3.2", "DON", "Mm… boom.", "Mm. Boom.",   # the pick is D, given "Mmm... boom." by hand (takes3.json)
     "asleep, a content mumble while the guard looks him over", "SLEEP"),
    ("3.3_pam", "3.3", "PAM", "Coffee?", None, "polite, helpful, to the guard bent over her machine", "N"),
]


# lines v7 (16 Dec, ledger 159, the animatic-phase grill, B): Father's order names the threat
LINES4 = [
    ("1.7_father_b", "1.7", "FATHER", "Check for bombs.", None, "calm, under Don's portrait, eyes up at it; an order, "
     "said as if it were the weather", "N"),
]


# 17 Dec (ledger 173, grill after G4 on v21): Sofía names the Client as she snaps her compact shut (2.1a)
LINES5 = [
    ("2.1a_sofia", "2.1a", "SOFIA", "The Client. Of course.", None, "dry, to herself as the compact snaps shut and "
     "she sees him come in: a rival noted, not a crush", "N"),
]


def takes2(lines=LINES2, name="takes2.json"):
    import dh_voices as dv
    os.makedirs(OUT, exist_ok=True)
    r = rv.recognizer()
    meta = {}
    for lid, shot, who, line, give, note, sp in lines:
        heard_line = give or line
        rows = {}
        for L in "ABC":
            if who == "GUARD":
                a = dv.one(GUARD[L], heard_line); k = GUARD[L][1]
            else:
                k = SPEEDS[sp][L]
                a = ob.trim(np.asarray(take(who, heard_line, k), dtype=np.float64))
            sf.write("%s/%s_%s.wav" % (OUT, lid, L), np.asarray(a, dtype=np.float32), SR)
            good, heard = rv.score(r, np.asarray(a, dtype=np.float64), heard_line, None)
            want = sfs._words(heard_line)
            exact = sum(1 for h in heard[:3] if sfs._words(h) == want)
            rows[L] = dict(speed=k, len=round(len(a) / float(SR), 2), ok=good, exact=exact, asr=heard)
            print("%-12s %s %.2f %4.2f s  %d/3 exact %d/3  %-28s | %s" % (lid, L, k, rows[L]["len"], good, exact,
                  heard_line, " / ".join(heard[:3])), flush=True)
        n = note + (" | voices: " + "; ".join("%s %s" % (L, GUARD[L][3]) for L in "ABC") if who == "GUARD" else "")
        meta[lid] = dict(shot=shot, who=who, text=line, given=give, note=n, takes=rows, pick_by_ear=None,
                         pick=r7.choose(rows))
    json.dump(meta, open(OUT + "/" + name, "w"), indent=1, ensure_ascii=False)
    bad = [k for k, m in meta.items() if max(t_["ok"] for t_ in m["takes"].values()) < 2]
    print("heard 2 of 3 or better (best take): %d of %d%s" % (len(meta) - len(bad), len(meta),
          ("  NONE HEARD: " + ", ".join(bad)) if bad else ""))
    return not bad


def audition(out=EP + "ctm_voices_audition_v1.mp4", src="takes.json"):
    keep = r7.OUT
    r7.OUT = OUT
    try:
        meta = json.load(open(OUT + "/" + src))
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
    if sys.argv[1:] == ["takes2"]:
        sys.exit(0 if takes2() else 1)
    if sys.argv[1:] == ["takes5"]:
        sys.exit(0 if takes2(LINES5, "takes5.json") else 1)
    if sys.argv[1:] == ["audition5"]:
        audition(EP + "ctm_voices_audition_v5.mp4", "takes5.json")
    if sys.argv[1:] == ["takes4"]:
        sys.exit(0 if takes2(LINES4, "takes4.json") else 1)
    if sys.argv[1:] == ["takes3"]:
        sys.exit(0 if takes2(LINES3, "takes3.json") else 1)
    if sys.argv[1:] == ["audition3"]:
        audition(EP + "ctm_voices_audition_v3.mp4", "takes3.json")
    if sys.argv[1:] == ["audition2"]:
        audition(EP + "ctm_voices_audition_v2.mp4", "takes2.json")
