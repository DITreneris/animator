"""THE BIG BANG (episode 17): the takes for script v3's lines (process v1 P3, 17 Dec).

E16's tools are reused unchanged: rv_voices (take(), recognizer(), score()) and sound_ob's Client voice. The series' own
voices, as in 13-16: Don am_onyx (sound_bc.don), Father voice B (dh_voices), the Client am_fenrir -4 (sound_ob, E13).
Dry. Three takes per line, A B C at 0.90 / 0.96 / 1.02 of the voice's speed.

The robot's "Human approval required." is NOT re-recorded: it is E16's take 3.3 B (the panel), copied, and used
for all three of E17's robot lines, word for word and equally polite (script v2/v3: "identical delivery"). An audio
callback, like E15→E16's "Approved.".

  KOKORO_DIR=/home/claude/models/kokoro python3 bb_voices.py takes     -> bb_voices/takes/<id>_<A-C>.wav, takes.json
  python3 bb_voices.py audition                                         -> /tmp/bb_voices_audition_v1.mp4 (not committed)
  python3 bb_voices.py timing      -> ../the-big-bang/bb_timing_v1.json (real lengths; every pick heard again in the mix)
  python3 bb_voices.py radio       -> /tmp/bb_radio_v3.mp4 (the radio test: shot cards at real length, the picks)
"""
import os
import sys
import json
import shutil
import subprocess
import numpy as np
import soundfile as sf

import rv_voices as rv
import sound_ob as ob
import sound_on as so
import sound_bc as bc
import sound_fs as sfs

SR = rv.SR
OUT = "bb_voices/takes"
ROBOT_SRC = rv.OUT + "/3.3_B.wav"           # E16's panel take, heard 3/3 exact
# id, shot, who, line, note (the delivery, from the lines plan v2)
LINES = [
    ("1.3_client", "1.3", "CLIENT", "I will kill him.", "flat, almost bored: a man stating a plan; the full \"I will\""),
    ("1.3_father", "1.3", "FATHER", "He never pays for anything.", "not looking at him; level, no weight on any word"),
    ("2.1_don", "2.1", "DON", "Watch me, Dad.", "eager, a boy showing his father"),
    ("2.3_robot", "2.3", "ROBOT", "Human approval required.", "E16's take, reused"),
    ("4.1_sofia", "4.1", "SOFIA", "I can approve that.", "level, sure of her card; offering, not asking (20 Dec)"),
    ("5.1_client", "5.1", "CLIENT", "Unplug it.", "a flat order, not a shout; used to being obeyed"),
    ("5.2_robot", "5.2", "ROBOT", "Human approval required.", "E16's take, reused"),
    ("5.3_don", "5.3", "DON", "Almost done.", "not looking up, one finger raised; mild, sure of himself"),
    ("9.5_robot", "9.5", "ROBOT", "Human approval required.", "E16's take, reused"),
    ("10.2_father", "10.2", "FATHER", "Rest in peace.", "not looking at the smoke; no sadness, no irony"),
    # P7b.2 (21 Dec, Tomas "proceed"; grill 20 Dec): two new lines, takes made for these only (new_lines)
    ("2.3_client", "2.3", "CLIENT", "Sign here.", "flat, pushing the page at him; he has done this a thousand times"),
    ("7.1_don", "7.1", "DON", "Done.", "pleased, a flourish with the pen; a man finishing a job"),
]
NEW_P7B2 = ("2.3_client", "7.1_don")
SPEEDS = {"A": 0.90, "B": 0.96, "C": 1.02}
# Tomas, 17 Dec: "you choose best variant". The rule (as E16's rv_voices7, Tomas "you choose", 14 Dec): heard exact
# 3/3 first, then the shorter take, then the one nearer 0.96.
PICK = {"1.3_client": "B", "1.3_father": "B", "2.1_don": "B", "5.1_client": "B", "5.3_don": "C", "10.2_father": "C"}


EXTRA = {"1.3_father": {"D": 1.12, "E": 1.20}}   # 20 Dec, Tomas: "per lėtai truputį kalba Dad, he never pays..."
PICK["1.3_father"] = "D"


def extra():
    """the EXTRA takes only, added to takes.json beside the line's others (the rest untouched)"""
    r = rv.recognizer()
    meta = json.load(open(OUT + "/takes.json"))
    for lid, sp in EXTRA.items():
        _, shot, who, line, note = [x for x in LINES if x[0] == lid][0]
        for L, k in sp.items():
            path = "%s/%s_%s.wav" % (OUT, lid, L)
            a = ob.trim(np.asarray(voice(who, line, k), dtype=np.float64))
            sf.write(path, a.astype(np.float32), SR)
            good, heard = rv.score(r, a, line, None)
            want = sfs._words(line)
            exact = sum(1 for h in heard[:3] if sfs._words(h) == want)
            meta[lid]["takes"][L] = dict(speed=k, len=round(len(a) / float(SR), 2), ok=good, exact=exact, asr=heard)
            print(lid, L, k, meta[lid]["takes"][L]["len"], good, exact, " / ".join(heard[:3]))
        meta[lid]["pick"] = PICK[lid]; meta[lid]["by_ear"] = True; meta[lid]["len"] = meta[lid]["takes"][PICK[lid]]["len"]
    json.dump(meta, open(OUT + "/takes.json", "w"), indent=1)


def new_lines(ids=NEW_P7B2):
    """takes A-C for the new lines only, added to takes.json (every other line untouched); pick by the takes() rule"""
    r = rv.recognizer()
    meta = json.load(open(OUT + "/takes.json"))
    for lid in ids:
        _, shot, who, line, note = [x for x in LINES if x[0] == lid][0]
        rows = {}
        for L, k in SPEEDS.items():
            path = "%s/%s_%s.wav" % (OUT, lid, L)
            a = ob.trim(np.asarray(voice(who, line, k), dtype=np.float64))
            sf.write(path, a.astype(np.float32), SR)
            good, heard = rv.score(r, a, line, None)
            want = sfs._words(line)
            exact = sum(1 for h in heard[:3] if sfs._words(h) == want)
            rows[L] = dict(speed=k, len=round(len(a) / float(SR), 2), ok=good, exact=exact, asr=heard)
            print("%-12s %s %.2f %4.2f s %d/3 exact %d/3 | %s" % (lid, L, k, rows[L]["len"], good, exact, " / ".join(heard[:3])))
        best = sorted(rows, key=lambda L: (-rows[L]["exact"], -rows[L]["ok"], rows[L]["len"], abs(rows[L]["speed"] - 0.96)))[0]
        meta[lid] = dict(shot=shot, who=who, text=line, note=note, takes=rows, pick=best, by_ear=False, len=rows[best]["len"])
        print("pick", lid, best, rows[best]["len"])
    json.dump(meta, open(OUT + "/takes.json", "w"), indent=1)


def voice(who, txt, k):
    if who == "CLIENT":
        v, sp, semis, _ = ob.CANDS[ob.CLIENT]
        return bc.norm(ob.warm(so.pitch(so.dry(txt, v, sp * k), semis)))
    return rv.take(who, txt, k)


def takes():
    os.makedirs(OUT, exist_ok=True)
    r = rv.recognizer()
    meta, prev = {}, None
    for lid, shot, who, line, note in LINES:
        rows = {}
        letters = {"E16": 1.0} if who == "ROBOT" else SPEEDS
        for L, k in letters.items():
            path = "%s/%s_%s.wav" % (OUT, lid, L)
            if who == "ROBOT":
                shutil.copyfile(ROBOT_SRC, path)
                a, _ = sf.read(path); a = np.asarray(a, dtype=np.float64)
            else:
                a = ob.trim(np.asarray(voice(who, line, k), dtype=np.float64))
                sf.write(path, a.astype(np.float32), SR)
            good, heard = rv.score(r, a, line, prev)
            want = sfs._words(line)
            exact = sum(1 for h in heard[:3] if sfs._words(h) == want)
            rows[L] = dict(speed=k, len=round(len(a) / float(SR), 2), ok=good, exact=exact, asr=heard)
            print("%-12s %-3s %.2f %4.2f s  %d/3 exact %d/3  %-28s | %s" % (lid, L, k, rows[L]["len"], good, exact, line,
                  " / ".join(heard[:3])), flush=True)
        best = PICK.get(lid) or sorted(rows, key=lambda L: (-rows[L]["exact"], -rows[L]["ok"],
                                                             abs(rows[L]["speed"] - 0.96), L))[0]
        meta[lid] = dict(shot=shot, who=who, text=line, note=note, takes=rows, pick=best,
                         by_ear=lid in PICK, len=rows[best]["len"])
        w, _ = sf.read("%s/%s_%s.wav" % (OUT, lid, best)); prev = (w, line)
    json.dump(meta, open(OUT + "/takes.json", "w"), indent=1)
    bad = [k for k, m in meta.items() if max(t["ok"] for t in m["takes"].values()) < 2]
    print("picks: " + ", ".join("%s %s (%.2f s)" % (k, m["pick"], m["len"]) for k, m in meta.items()))
    print("spoken (picks): %.1f s; heard 2 of 3 or better: %d of %d%s" % (
        sum(m["len"] for m in meta.values()), len(meta) - len(bad), len(meta), ("  FAILED: " + ", ".join(bad)) if bad else ""))
    return not bad


def audition(out="/tmp/bb_voices_audition_v1.mp4"):
    """every take with a card (line, delivery note, letter and speed, what Whisper heard), 0.8 s between."""
    from PIL import Image, ImageDraw, ImageFont
    meta = json.load(open(OUT + "/takes.json"))
    tmp = "/tmp/bbaud"; os.makedirs(tmp, exist_ok=True)
    fb = ImageFont.truetype("DejaVuSans-Bold.ttf", 40); fm = ImageFont.truetype("DejaVuSans-Bold.ttf", 30)
    fs = ImageFont.truetype("DejaVuSans.ttf", 22)
    parts, n, seen = [], 0, set()
    for lid, m in meta.items():
        if m["who"] == "ROBOT":
            if "robot" in seen:
                continue
            seen.add("robot")
        for L, t in m["takes"].items():
            img = Image.new("RGB", (540, 960), (24, 30, 44)); d = ImageDraw.Draw(img)
            d.text((30, 120), "%s · %s" % (m["shot"] if m["who"] != "ROBOT" else "2.3 / 5.2 / 9.5", m["who"].title()),
                   fill=(158, 223, 255), font=fm)
            words, row, y = m["text"].split(), "", 200
            for w_ in words:
                if len(row + " " + w_) > 18:
                    d.text((30, y), row.strip(), fill=(255, 255, 255), font=fb); y += 52; row = ""
                row += " " + w_
            d.text((30, y), row.strip(), fill=(255, 255, 255), font=fb)
            d.text((30, y + 80), m["note"][:44], fill=(200, 200, 200), font=fs)
            d.text((30, y + 110), m["note"][44:88], fill=(200, 200, 200), font=fs)
            d.text((30, 520), "take %s  (speed %.2f, %.2f s)" % (L, t["speed"], t["len"]), fill=(229, 179, 109), font=fm)
            d.text((30, 580), "Whisper %d/3 · exact %d/3%s" % (t["ok"], t["exact"], "   [PICK]" if L == m["pick"] else ""),
                   fill=(200, 200, 200), font=fs)
            for j, h in enumerate(t["asr"][:3]):
                d.text((30, 630 + 34 * j), "heard: " + h[:36], fill=(150, 150, 150), font=fs)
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


TAIL = 0.35         # a line leaves 0.35 s of its shot after it (E16)
PAUSE = 0.5         # the second line in one shot starts 0.5 s after the first ends (the Client's pause, E13 v4)
TIMING = "../the-big-bang/bb_timing_v3.json"   # v3 = script v5 (v2 = script v4, v1 = script v3, kept)


def timing():
    """the script's shots with the takes' real lengths: a shot grows only when its line needs it. Writes the timing
    JSON, lays the picks on silence at their times (the radio mix) and hears every line again inside the mix, with the
    line before as context and silence after it."""
    import bb_scenes as b
    b.times()
    meta = json.load(open(OUT + "/takes.json"))
    byshot = {}
    for lid, m in meta.items():
        byshot.setdefault(m["shot"], []).append(lid)
    rows, t = [], 0.0
    for s in b.S:
        lines, end = [], 0.0
        for i, (sp, tx, at) in enumerate(s["lines"]):
            lid = [k for k in byshot.get(s["id"], []) if meta[k]["text"] == tx][0]
            if i:
                at = end + PAUSE
            ln = meta[lid]["len"]
            lines.append(dict(id=lid, who=sp, text=tx, at=round(at, 2), len=ln, take=meta[lid]["pick"]))
            end = at + ln
        L = round(max(s["len"], end + TAIL) if lines else s["len"], 2)
        rows.append(dict(shot=s["id"], cam=s["cam"], t=round(t, 2), script_len=s["len"], len=L, lines=lines))
        t += L
    total = round(t, 2)
    mix = np.zeros(int((total + 0.5) * SR))
    for r in rows:
        for ln in r["lines"]:
            w, _ = sf.read("%s/%s_%s.wav" % (OUT, ln["id"], ln["take"]))
            i0 = int((r["t"] + ln["at"]) * SR); mix[i0:i0 + len(w)] += w
    sf.write("/tmp/bb_radio_v3.wav", mix.astype(np.float32), SR)
    rec = rv.recognizer(); prev = None; bad = []
    for r in rows:
        for ln in r["lines"]:
            a0 = r["t"] + ln["at"]
            seg = mix[int(max(0, a0 - 0.1) * SR):int((a0 + ln["len"] + 0.6) * SR)]
            good, heard = rv.score(rec, seg, ln["text"], prev)
            ln["mix_heard"] = good; ln["mix_asr"] = heard[:3]
            if good < 2:
                bad.append(ln["id"])
            print("%-5s %-12s at %6.2f  %d/3  %-28s | %s" % (r["shot"], ln["id"], a0, good, ln["text"], " / ".join(heard[:3])))
            prev = (seg, ln["text"])
    grown = [(r["shot"], r["script_len"], r["len"]) for r in rows if r["len"] != r["script_len"]]
    json.dump(dict(script="the-big-bang-script-v5.md", takes=OUT + "/takes.json", total=total, grown=grown, shots=rows),
              open(TIMING, "w"), indent=1)
    print("total %.2f s (script v5 %.2f s); shots grown: %s" % (total, sum(x["len"] for x in b.S),
          ", ".join("%s %.2f->%.2f" % g for g in grown) or "none"))
    print("heard in the mix 2/3 or better: %d of %d%s" % (sum(len(r["lines"]) for r in rows) - len(bad),
          sum(len(r["lines"]) for r in rows), ("  FAILED: " + ", ".join(bad)) if bad else ""))
    return rows, total, not bad


def radio(out="/tmp/bb_radio_v3.mp4"):
    """the radio test: every shot as a card (shot, camera, what is seen) for its real length, the picks under it."""
    from PIL import Image, ImageDraw, ImageFont
    import re
    import bb_scenes as b
    d_ = json.load(open(TIMING)); pics = {s["id"]: re.sub(r"\*\*", "", s["pic"]) for s in b.S}
    fb = ImageFont.truetype("DejaVuSans-Bold.ttf", 34); fs = ImageFont.truetype("DejaVuSans.ttf", 24)
    tmp = "/tmp/bbradio"; os.makedirs(tmp, exist_ok=True); lst = []
    for i, r in enumerate(d_["shots"]):
        img = Image.new("RGB", (540, 960), (16, 18, 24)); d = ImageDraw.Draw(img)
        d.text((30, 110), "%s  ·  %s  ·  %.1f s" % (r["shot"], r["cam"], r["len"]), fill=(229, 179, 109), font=fb)
        words, row, y = pics[r["shot"]].split(), "", 190
        for w_ in words:
            if len(row + " " + w_) > 38:
                d.text((30, y), row.strip(), fill=(220, 220, 220), font=fs); y += 32; row = ""
            row += " " + w_
        d.text((30, y), row.strip(), fill=(220, 220, 220), font=fs)
        for j, ln in enumerate(r["lines"]):
            d.text((30, 720 + 44 * j), "%s: %s" % (ln["who"].title(), ln["text"]), fill=(255, 255, 255), font=fb)
        png = "%s/s%03d.png" % (tmp, i); img.save(png); lst.append("file '%s'\nduration %.3f\n" % (png, r["len"]))
    lst.append("file '%s'\n" % png)
    open(tmp + "/list.txt", "w").write("".join(lst))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", tmp + "/list.txt",
                    "-i", "/tmp/bb_radio_v3.wav", "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast",
                    "-crf", "22", "-c:a", "aac", "-b:a", "160k", "-t", "%.2f" % d_["total"], out], check=True)
    print("wrote", out)


if __name__ == "__main__" and sys.argv[1:] == ["new"]:
    new_lines(); sys.exit(0)
if __name__ == "__main__":
    if sys.argv[1:] == ["extra"]:
        extra()
    if sys.argv[1:] == ["timing"]:
        sys.exit(0 if timing()[2] else 1)
    if sys.argv[1:] == ["radio"]:
        radio()
    if sys.argv[1:] == ["takes"]:
        sys.exit(0 if takes() else 1)
    if sys.argv[1:] == ["audition"]:
        audition()
