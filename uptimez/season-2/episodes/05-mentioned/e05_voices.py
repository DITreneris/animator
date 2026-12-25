"""E05 Mentioned: the five picked lines of script v1, voiced dry the series' way (as E02's e02_voices.py).
  KOKORO_DIR=... python3 e05_voices.py   -> voices/<id>.wav, voices/takes.json"""
import os, sys, json
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "01-breaking"))
import e01_voices as V
rv, bc, SR = V.rv, V.bc, V.SR
OUT = os.path.join(HERE, "voices")
LINES = [("3a_don", "don", "You have a problem.", ["You have a problem.", "You, have a problem."], "problem"),          # 25 Dec 07:11, his rewrite, his "A"
         ("3b_don", "don", "Nobody finds you.", ["Nobody finds you."], "finds"),
         ("4a_don", "don", "Get FIND.", ["Get Find.", "Get Find!", "Get, Find."], "find"),
         ("4c_don", "don", "Like me.", ["Like me.", "Like, me."], "like"),
         ("6r_ruby", "ruby", "We mentioned Don.", ["We mentioned Don.", "We mention Don."], "mentioned"),          # 25 Dec 10:20, his idea, his "A" (was "Don.")
         ("6s_ruby", "ruby", "And now, the weather.", ["And now, the weather.", "And now,|the weather."], "weather"),
         ("1b_otto", "otto", "UptimeZ!", ["Uptime Z!", "Uptime Zee!"], "uptime"),                  # 24 Dec 19:35, his "tinka"; 1_ruby.wav is E01's 01_ruby, a copy
         ("2_angry", "otto", "You broke my ceiling!", ["You broke my ceiling!", "You broke, my ceiling!"], "ceiling"),
         ("2_otto", "otto", "You're Don! From TV!", ["You're Don!|From TV!"], "tv"),                  # 24 Dec, his "visi a"; Otto's voice A (Tomas, 23 Dec)
         ("3_don", "don", "Your problem? Nobody finds you.", ["Your problem?|Nobody finds you.", "Your problem...|Nobody finds you."], "finds"),
         ("4b_don", "don", "Buy FIND. Be like me.", ["Buy Find. Be like me."], "like"),
         ("4_don", "don", "Want to be found?", ["Want to be found?", "Want, to be found?", "Want to be found!?"], "found"),
         ("8_robot", "robot", "Mentioned: Don.", ["Mentioned: Don.", "Mentioned... Don.", "Mentioned. Dawn."], "mentioned"),
         ("10a_don", "don", "Any more?", ["Any more?", "Any, more?", "Any more!?"], "more"),
         ("10c_don", "don", "Great lighting.", ["Great lighting.", "Great, lighting!", "Great lighting!"], "lighting"),
         ("10d_robot", "robot", "Recipient: unknown.", ["Recipient: unknown.", "Recipient... unknown.", "Recipient. Unknown."], "unknown")]


def voice(who, g):
    if "|" in g: q = [voice(who, x) for x in g.split("|")]; return np.concatenate([q[0], np.zeros(int(.20 * SR)), q[1]])          # each sentence voiced alone, a set pause between
    if who == "otto": return bc.norm(rv.tight(rv.sx.best_take(g, "am_puck", 1.0, "en-us")))
    if who == "mom": return bc.norm(rv.tight(bc.mom_shout(g)))
    if who == "mom_talk": return bc.norm(rv.tight(bc.mom(g)))
    if who == "robot": return bc.norm(rv.tight(bc.robot(g)))
    return V.voice(who, g)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); r = rv.recognizer(); meta = {}; gap = np.zeros(int(.6 * SR))
    for lid, who, text, gives, key in LINES:
        if sys.argv[1:] and lid not in sys.argv[1:]: continue
        best = None; want = " ".join(V.sfs._words(text.replace("—", "")))
        for g in gives:
            a = voice(who, g); h = rv.heard3(r, a) + rv.heard3(r, np.concatenate([a, gap])); h2 = [x.replace("C.E.O", "CEO").replace("Donny", "Donnie").replace("Donni!", "Donnie") for x in h]
            ok = sum(bool(V.sfs._match(x, want, key)) for x in h2); print("%-10s %4.2fs %d/6 %-36s | %s" % (lid, len(a) / SR, ok, g, " | ".join(h[:4])), flush=True)
            if best is None or ok > best[0]: best = (ok, a, g, h)
            if ok == 6: break
        ok, a, g, h = best; sf.write("%s/%s.wav" % (OUT, lid), a.astype(np.float32), SR); meta[lid] = dict(who=who, text=text, give=g, len=round(len(a) / SR, 2), ok=ok, asr=h)
    if sys.argv[1:]: old = json.load(open(OUT + "/takes.json")); old.update(meta); meta = old
    json.dump(meta, open(OUT + "/takes.json", "w"), indent=1, ensure_ascii=False)
