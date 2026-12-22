"""E01 Breaking, stage 2: the 13 picked lines of script v2, voiced dry the series' way (lesson 265: only picked lines).
Voices (production plan v1 §3): Ruby voice C af_sarah 1.05 with TV-news pauses (ruby_tv_voices.ruby_give, HERO SAVES TWO);
Pam voice A bf_emma (sound_xmas.pam_line); Sofia af_bella and Don am_onyx (sound_bc); the Client am_fenrir -4, flat
(sound_ob.client_line). Each take: tight trim, best of three speeds (no clicks), Whisper base.en in three windows;
a lone word is checked after the previous line (CLAUDE.md: "a lone word gets the previous line as context"); every
take is also checked with 0.6 s of silence after it (CLAUDE.md: "pocketer").
  python3 e01_voices.py            -> voices/<id>.wav, voices/takes.json, e01_timing.json (dry lengths, script times)
"""
import os
import sys
import json
import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../ruby-tv"))
import ruby_tv_voices as rv            # loads sound_xmas / sound_fs from src/ with the right cwd
sys.path.insert(0, rv.SRC)
_cwd = os.getcwd(); os.chdir(rv.SRC)
import sound_bc as bc
import sound_ob as sob
os.chdir(_cwd)

sx, sfs, SR = rv.sx, rv.sfs, rv.SR
OUT = os.path.join(HERE, "voices")
rv.PAUSE.update(rv.PAUSE_FAST)         # Ruby's fast morning-TV pacing (v2.2 grill)

# id, script time (s), who, the caption, the gives to try, key word, context id (a lone word is heard after it)
LINES = [
    ("01b_sofia", 2.7, "sofia_hc", "Eww.", ["Eww."], "ew", None),   # 1b (Tomas 21 Dec): Happy Compliance's own Sofía "Eww." (sound_xmas: af_bella 0.95)
    ("01_ruby", 2.6, "ruby", "Yesterday, UptimeZ exploded.", ["Yesterday,|Uptime Z exploded.", "Yesterday, Uptime Z exploded."], "exploded", None),
    # 02: "Pam,|how did..." (a pause after Pam) was heard "Pam's, how..." 2 of 3 (21 Dec): one breath instead
    ("02_ruby", 4.8, "ruby", "Pam, how did you save two lives?", ["Pam, how did you save two lives?", "Pam!|How did you save two lives?"], "lives", None),
    ("03_pam", 6.3, "pam", "It was on my way out.", ["It was on my way out.", "It was on my way, out."], "way", None),
    ("04_sofia", 8.8, "sofia", "Next week she'll want a raise.", ["Next week she'll want a raise.", "Next week, she'll want a raise."], "raise", None),
    ("05_ruby", 11.8, "ruby", "Who could replace him?", ["Who could replace him?", "Who could, replace him?"], "replace", None),
    ("06_don", 18.5, "don", "You can keep my chair.", ["You can keep my chair.", "You can keep, my chair."], "chair", None),
    ("07_don", 21.5, "don", "You're welcome.", ["You're welcome.", "You are welcome."], "welcome", "06_don"),
    ("07c_ruby", 23.8, "ruby", "We're going live to UptimeZ HQ!", ["We're going live|to Uptime Z H.Q.!", "We're going live to Uptime Z H.Q.!", "We are going live,|to Uptime Z H.Q.!"], "going", None),   # 21 Dec (Tomas "A"): Ruby says where the call goes, before "Joining us live"
    ("08_ruby", 23.8, "ruby", "Joining us live, the new CEO!", ["Joining us live,|the new C.E.O.!", "Joining us live, the new C.E.O.!"], "live", None),
    ("08b_ruby", 25.0, "ruby", "Is everything under control?", ["Is everything under control?", "Is everything, under control?"], "control", None),
    ("08c_client", 27.0, "client", "Now.", ["Now."], "now", None),   # heard alone 3/3; after Ruby's line Whisper drops it, and with silence after it repeats "now now now" (a recognizer artifact on a lone word, allowed by name: QA note)
    ("09a_don", 31.0, "don", "Hi, Dad!", ["Hi, Dad!", "Hi Dad!", "Hey, Dad!"], "dad", None),
    ("09_ruby", 33.0, "ruby", "A little tighter, please.", ["A little tighter,|please.", "A little tighter, please."], "tighter", None),
    ("10_ruby", 35.5, "ruby", "Perfect.", ["Perfect.", "Perfect!"], "perfect", "09_ruby"),
    # 21 Dec (Tomas, after animatic v3: "more lines from Dad and the Client"), picked one by one:
    ("06b_father", 17.1, "father", "Good photo.", ["Good photo.", "Good. Photo."], "photo", None),
    ("06c_client", 20.25, "client", "I know.", ["I know.", "I know!"], "know", "06_don"),
    ("07b_client", 22.6, "client", "Sit down, Don.", ["Sit down, Don.", "Sit down Don."], "down", None),
    ("09b_father", 32.45, "father", "Not now.", ["Not now.", "Not, now."], "now", "09a_don"),
    ("10b_client", 36.65, "client", "Keep it there.", ["Keep it there.", "Keep it, there."], "keep", None),
    ("11_father", 37.75, "father", "Better.", ["Bet-ter.", "Betterr.", "Bedder.", "Better.", "Better!"], "better", None),   # after "Keep it there." Whisper drops the lone word (as "Now."): checked alone
]


def voice(who, give):
    if who == "ruby":
        return rv.ruby_give(give)
    if who == "pam":
        a = rv.tight(sx.pam_line(give, "A"))
    elif who == "sofia_hc":
        a = rv.tight(sx.best_take(give, "af_bella", 0.95, "en-us"))
    elif who == "sofia":
        a = rv.tight(sx.best_take(give, "af_bella", 1.0, "en-us"))
    elif who == "father":
        import dh_voices as dv                                   # Father B (Tomas 21 Nov, by ear): am_liam 0.96, -2
        a = rv.tight(dv.father_line(give))
    elif who == "don":
        a = rv.tight(sx.best_take(give, "am_onyx", 1.0, "en-us"))
    else:
        a = rv.tight(sob.client_line(give))
    n = int(0.04 * SR); a = a.copy(); a[-n:] *= np.linspace(1, 0, n)    # no released stop at the end ("pocketer")
    return bc.norm(a)


BANKED = {"09b_father": "father/not-now.wav", "10b_client": "client/keep-it-there.wav", "11_father": "father/better.wav"}


def main(only=None):
    os.makedirs(OUT, exist_ok=True)
    r = rv.recognizer()
    takes, meta = {}, {}
    gap = np.zeros(int(0.6 * SR))
    for lid, t, who, line, gives, key, ctx in LINES:
        if only and lid not in only:
            continue
        if lid in BANKED:                                   # 21 Dec: chosen by mix score in the season voice bank
            continue
        want = " ".join(sfs._words(line.replace("UptimeZ", "uptime z")))
        best = None
        for g in gives:
            a = voice(who, g)
            if ctx and ctx not in takes:                       # a kept take as the context (main(only=...))
                takes[ctx] = sf.read(f"{OUT}/{ctx}.wav")[0]
            probe = np.concatenate([takes[ctx], np.zeros(int(0.3 * SR)), a]) if ctx else a
            if ctx:
                want_p = " ".join(sfs._words(LINES[[x[0] for x in LINES].index(ctx)][3].replace("UptimeZ", "uptime z"))) + " " + want
            else:
                want_p = want
            h = rv.heard3(r, probe) + rv.heard3(r, np.concatenate([probe, gap]))
            norm = [x.replace("Uptime Z", "uptime z").replace("UptimeZ", "uptime z") for x in h]
            ok = sum(1 for x in norm if sfs._match(x, want_p, key))
            print("  %-10s %d/6  %-40s | %s" % (lid, ok, g, " | ".join(h[:3])), flush=True)
            if best is None or ok > best[0]:
                best = (ok, a, g, h)
            if ok == 6:
                break
        ok, a, g, h = best
        takes[lid] = a
        sf.write(f"{OUT}/{lid}.wav", a.astype(np.float32), SR)
        meta[lid] = dict(who=who, text=line, give=g, t=t, len=round(len(a) / SR, 2), asr=h, ok=ok,
                         context=ctx, peak_dbfs=round(20 * np.log10(np.abs(a).max() + 1e-9), 1))
        print("%-10s %4.2f s  %d/6  %s" % (lid, len(a) / SR, ok, line), flush=True)
    if only:                                   # merge one take into the kept takes; timing is placed by hand
        old = json.load(open(f"{OUT}/takes.json")); old.update(meta)
        json.dump(old, open(f"{OUT}/takes.json", "w"), indent=1)
        return
    json.dump(meta, open(f"{OUT}/takes.json", "w"), indent=1)
    timing = [dict(id=k, who=v["who"], text=v["text"], start=v["t"], len=v["len"], end=round(v["t"] + v["len"], 2))
              for k, v in meta.items()]
    json.dump(dict(fps=30, length_s=41.5, lines=timing), open(os.path.join(HERE, "e01_timing.json"), "w"), indent=1)


if __name__ == "__main__":
    main(sys.argv[1:] or None)
