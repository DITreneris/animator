"""Approved. (episode 16): the takes for script v7's new lines (14 Dec, process §7 step 2: "the new lines, 3 variants
each, dry, Whisper-checked; Tomas picks by ear").

rv_voices.py is not changed: its voices (take()), its Whisper (recognizer, score) and its words rules are imported.
The series' own voices, as rv_voices: Don am_onyx (sound_bc.don), Father voice B (dh_voices, as in 12-15). Dry.
Three takes per line, A B C at 0.90 / 0.96 / 1.02 of the voice's speed; the fearful "...Tomorrow?" of the climax one
step slower (0.84 / 0.90 / 0.96). The script's "..." is the pause before the word, given by the cut, not the voice:
the voice is given "Tomorrow?".

  KOKORO_DIR=/home/claude/models/kokoro python3 rv_voices7.py takes     -> rv_voices/takes7/<id>_<A-C>.wav, takes7.json
  python3 rv_voices7.py audition                                         -> ../the-review/rv_voices7_audition_v2.mp4
"""
import os
import sys
import json
import subprocess
import numpy as np
import soundfile as sf

import rv_voices as rv
import sound_ob as ob
import sound_fs as sfs

SR = rv.SR
OUT = "rv_voices/takes7"
EP = "../the-review/"
# id, shot, who, line, what the voice is given, note, speeds
LINES = [
    ("1.4a_don", "1.4a", "DON", "Good evening, Dad.", None, "from the floor, cup still up: polite, caught", "N"),
    # v1 had "Dad. Good evening.": 0/3 in every giving ("That good evening"); Tomas "you choose" (14 Dec): A, the
    # same words with "Dad" last, where the voice says it (3/3 in the test)
    ("1.4a_father", "1.4a", "FATHER", "Review.", None, "calm, one word, standing over him", "N"),
    ("1.4b_don", "1.4b", "DON", "...Tomorrow?", "Tomorrow?", "hopeful, a small voice", "N"),
    ("1.4b_father", "1.4b", "FATHER", "Yesterday too.", None, "flat: no anger, a fact", "N"),
    ("4.2b_don", "4.2b", "DON", "Thank you, Dad.", None, "he thinks it was about him: beaming", "N"),
    ("5.8b_don", "5.8b", "DON", "Excellent margins.", None, "an investor's nod at the robot's numbers", "N"),
    ("5.10_don", "5.10", "DON", "Executive infrastructure.", None, "sincerely proud, tilting the throne", "N"),
    ("6.7b_don", "6.7b", "DON", "...Tomorrow?", "Tomorrow?", "after the silence: fearful (the opening's word)", "S"),
]
# Tomas "you choose" (14 Dec): heard 3/3 first, then word for word, then the SHORTER take (script v7 runs 68 s against
# 42-50), never a take Whisper heard as another word. The climax "...Tomorrow?" is its own fearful take, not 1.4b's:
# the turn of the joke is the same word said scared.
OVERRIDE = {"6.7b_don": "A"}   # the climax: the slowest of its three (0.84): the fear needs the time; the rule picks
                                # the shortest, which there undoes the line


def choose(rows, lid=None):
    if lid in OVERRIDE:
        return OVERRIDE[lid]
    ok = [L for L in rows if rows[L]["ok"] == 3 and not any("Don" in h for h in rows[L]["asr"][:3])]
    pool = ok or list(rows)
    return sorted(pool, key=lambda L: (-rows[L]["exact"], rows[L]["len"], L))[0]


SPEEDS = {"N": {"A": 0.90, "B": 0.96, "C": 1.02}, "S": {"A": 0.84, "B": 0.90, "C": 0.96}}


def takes():
    os.makedirs(OUT, exist_ok=True)
    r = rv.recognizer()
    meta, prev = {}, None
    for lid, shot, who, line, give, note, sp in LINES:
        rows = {}
        for L, k in SPEEDS[sp].items():
            a = ob.trim(np.asarray(rv.take(who, give or line, k), dtype=np.float64))
            sf.write("%s/%s_%s.wav" % (OUT, lid, L), a.astype(np.float32), SR)
            good, heard = rv.score(r, a, line, prev)
            want = sfs._words(line)
            exact = sum(1 for h in heard[:3] if sfs._words(h) == want)
            rows[L] = dict(speed=k, len=round(len(a) / float(SR), 2), ok=good, exact=exact, asr=heard)
            print("%-12s %s %.2f %4.2f s  %d/3 exact %d/3  %-28s | %s" % (lid, L, k, rows[L]["len"], good, exact, line,
                  " / ".join(heard[:3])), flush=True)
        best = sorted(rows, key=lambda L: (-rows[L]["exact"], -rows[L]["ok"], abs(rows[L]["speed"] - SPEEDS[sp]["B"]), L))[0]
        meta[lid] = dict(shot=shot, who=who, text=line, note=note, takes=rows, pick_by_ear=None, pick_by_asr=best,
                         pick=choose(rows, lid))
        w, _ = sf.read("%s/%s_%s.wav" % (OUT, lid, best)); prev = (w, line)
    json.dump(meta, open(OUT + "/takes7.json", "w"), indent=1)
    merged = json.load(open(rv.OUT + "/takes.json"))           # the v6 takes, unchanged, plus v7's picks
    for lid, m in meta.items():
        merged[lid] = dict(who=m["who"], text=m["text"], pick=m["pick"], len=m["takes"][m["pick"]]["len"],
                           wav="%s/%s_%s.wav" % (OUT, lid, m["pick"]))
    json.dump(merged, open(OUT + "/takes_v7.json", "w"), indent=1)
    print("picks: " + ", ".join("%s %s (%.2f s)" % (k, m["pick"], m["takes"][m["pick"]]["len"]) for k, m in meta.items()))
    bad = [k for k, m in meta.items() if max(t["ok"] for t in m["takes"].values()) < 2]
    print("heard 2 of 3 or better (best take): %d of %d%s" % (len(meta) - len(bad), len(meta),
          ("  NONE HEARD: " + ", ".join(bad)) if bad else ""))
    return not bad


def audition(out=EP + "rv_voices7_audition_v2.mp4"):
    """every take with a card: the line, the note, the take's letter and speed, what Whisper heard; 0.8 s between."""
    from PIL import Image, ImageDraw, ImageFont
    meta = json.load(open(OUT + "/takes7.json"))
    tmp = "/tmp/rv7aud"; os.makedirs(tmp, exist_ok=True)
    fb = ImageFont.truetype("DejaVuSans-Bold.ttf", 40); fm = ImageFont.truetype("DejaVuSans-Bold.ttf", 30)
    fs = ImageFont.truetype("DejaVuSans.ttf", 22)
    parts = []
    n = 0
    for lid, m in meta.items():
        for L, t in m["takes"].items():
            img = Image.new("RGB", (540, 960), (24, 30, 44)); d = ImageDraw.Draw(img)
            d.text((30, 120), "%s · %s" % (m["shot"], m["who"].title()), fill=(158, 223, 255), font=fm)
            d.text((30, 200), "“%s”" % m["text"], fill=(255, 255, 255), font=fb)
            d.text((30, 300), m["note"], fill=(200, 200, 200), font=fs)
            d.text((30, 420), "take %s  (speed %.2f, %.2f s)" % (L, t["speed"], t["len"]), fill=(229, 179, 109), font=fm)
            d.text((30, 480), "Whisper %d/3 · exact %d/3%s" % (t["ok"], t["exact"],
                   "   [PICK]" if L == m.get("pick") else ""), fill=(200, 200, 200), font=fs)
            for j, h in enumerate(t["asr"][:3]):
                d.text((30, 530 + 34 * j), "heard: " + h[:36], fill=(150, 150, 150), font=fs)
            png = "%s/c%03d.png" % (tmp, n); img.save(png)
            a, _ = sf.read("%s/%s_%s.wav" % (OUT, lid, L))
            a = np.concatenate([np.zeros(int(0.4 * SR)), np.asarray(a), np.zeros(int(0.8 * SR))])
            wav = "%s/c%03d.wav" % (tmp, n); sf.write(wav, a.astype(np.float32), SR)
            mp4 = "%s/c%03d.mp4" % (tmp, n)
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", png, "-i", wav, "-c:v", "libx264",
                            "-preset", "veryfast", "-tune", "stillimage", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac",
                            "-b:a", "160k", "-shortest", mp4], check=True)
            parts.append(mp4); n += 1
    lst = tmp + "/list.txt"
    open(lst, "w").write("".join("file '%s'\n" % p for p in parts))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out],
                   check=True)
    print("wrote", out, "|", n, "takes")


if __name__ == "__main__":
    if sys.argv[1:] == ["takes"]:
        sys.exit(0 if takes() else 1)
    if sys.argv[1:] == ["audition"]:
        audition()
