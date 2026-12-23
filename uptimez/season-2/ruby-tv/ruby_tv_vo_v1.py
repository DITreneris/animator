"""HERO SAVES TWO v2.4: Ruby's voice-over across the report (Tomas, 20 Dec: 0:03-0:09 had no host voice). Voice C, the
fast TV pauses; each give tried until Whisper hears it 3/3. Writes voices/ruby_vo1.wav, ruby_vo2.wav, takes_vo.json.
  python3 ruby_tv_vo_v1.py"""
import os, sys, json
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.argv = [sys.argv[0], "-", "fast"]
import ruby_tv_voices as RV
import canon_enforce; canon_enforce.setup() if hasattr(canon_enforce, "setup") else None

VO = [("vo1", "The coffee machine on the sixth floor exploded.",
       ["The coffee machine on the sixth floor exploded."]   # no pause: 2.36 s, 3/3 (with pauses 2.93 s), "exploded"),
      ("vo2", "Our investor and a client, trapped in the smoke.",
       ["Our investor and a client, trapped in the smoke."]   # 2.37 s, 3/3, "smoke")]

if __name__ == "__main__":
    r = RV.recognizer(); meta = {}
    for name, line, gives, key in VO:
        want = " ".join(RV.sfs._words(line)); best = None
        for g in gives:
            a = RV.ruby_give(g); h = RV.heard3(r, a)
            ok = sum(1 for x in h if RV.sfs._match(x, want, key))
            print("  %s %d/3 %4.2f s %-55s | %s" % (name, ok, len(a) / RV.SR, g, " | ".join(h)), flush=True)
            if best is None or ok > best[0]: best = (ok, a, g, h)
            if ok == 3: break
        ok, a, g, h = best
        sf.write(f"{RV.OUT}/ruby_{name}.wav", a.astype(np.float32), RV.SR)
        meta[name] = dict(text=line, give=g, len=round(len(a) / RV.SR, 2), asr=h, ok=ok)
    json.dump(meta, open(f"{RV.OUT}/takes_vo.json", "w"), indent=1)
