"""E02 Risen: the ten picked lines of script v4 and Ruby's button (picked 23 Dec), voiced dry the series' way (E01's e01_voices.voice; Mom: sound_bc.mom_shout).
Each give is checked by Whisper alone and with 0.6 s of silence after it (three windows each); the best is kept.
  KOKORO_DIR=... python3 e02_voices.py   -> voices/<id>.wav, voices/takes.json"""
import os, sys, json
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "01-breaking"))
import e01_voices as V
rv, bc, SR = V.rv, V.bc, V.SR
OUT = os.path.join(HERE, "voices")
LINES = [("1b_ruby", "ruby", "Don, was it a miracle?", ["Don, was it a miracle?", "Don!|Was it a miracle?"], "miracle"),
         ("2a_client", "client", "Keep him?", ["Keep him?", "Keep, him?"], "keep"),
         ("2b_father", "father", "Of course, he sells.", ["Of course. He sells.", "Of course, he sells.", "Of course... he sells."], "sells"),
         ("3a_don", "don", "The robot restored me from backup—", ["The robot restored me from backup", "The robot restored me, from back-up,", "The robot restored me from backup..."], "restored"),
         ("3b_ruby", "ruby", "Risen.", ["Risen.", "Risen!", "Rizzen."], "risen"),
         ("4a_father", "father", "You'll be the Charlie Echo Oscar.", ["You'll be the Charlie... Echo... Oscar.", "You'll be the Charlie. Echo. Oscar.", "You'll be the Charlie, Echo, Oscar."], "ceo"),
         ("4a_client", "client", "Fine.", ["Fine.", "Fine!"], "fine"),
         ("4b_father", "father", "I run the business.", ["I run the business.", "I, run the business."], "business"),
         ("4b_client", "client", "Fine.", ["Fine!", "Fine."], "fine"),
         ("5a_mom", "mom", "DONNIE!", ["Donnie!", "Donny!", "Donnieee!"], "donnie"),
         ("1a_ruby", "ruby", "Don, was it a miracle? What do you—", ["Don... was it... a miracle? What do you", "Don. Was it... a miracle? What do you", "Don, ... was it, ... a miracle? What do you"], "miracle"),
         ("2_ruby", "ruby", "How were you found?", ["How were you found?", "How, were you found?"], "found"),
         ("4a_don", "don", "UptimeZ found me.", ["Uptime-Z found me.", "Uptime Zee found me.", "UptimeZ found me."], "found"),
         ("4b_don", "don", "It can find your business.", ["It can find, your business.", "It can find your business!", "It can find your business."], "business"),
         ("7_mom1", "mom_talk", "Did you see that?!", ["Did you see that?!", "Did you see, that?"], "see"),
         ("7_robot1", "robot", "A bag was delivered.", ["A bag was delivered.", "A bag, was delivered."], "bag"),
         ("7_mom2", "mom", "It's MONEY!", ["It's money!", "It is money!"], "money"),
         ("7_robot2", "robot", "Is there a receipt?", ["Is there a receipt?", "Is there, a receipt?"], "receipt"),
         ("7_mom3", "mom_talk", "Just record.", ["Just, record.", "Just record.", "Just... record!"], "record"),
         ("7a_ruby", "ruby", "We'll be right back.", ["We'll be right back.", "We'll be right back!", "We'll be, right back."], "back")]


def voice(who, g):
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
