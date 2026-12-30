"""The three takes of the money recording, measured with E05's own aligner (e05_align.fit), kept in this folder: E05's phones.json is not touched.
  KOKORO_DIR=... python3 money_align.py  -> phones.json"""
import json, os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); E05 = os.path.join(HERE, "../../05-mentioned"); sys.path.insert(0, E05)
import e05_align as A, e05_voices as E, soundfile as sf
k = A.model(); r = E.bc.si.ROBOTS["B"]; out = {}
for n, words, voice, base in (("10a_don", "Any more?", *A.V["don"]), ("10c_don", "Great lighting.", *A.V["don"]), ("10d_robot", "Recipient: unknown.", r[0], r[1] * 1.12)):
    a, sr = sf.read(os.path.join(E05, "voices", n + ".wav")); t = A.env(a, sr); c, o, s, ph, f = A.fit(k, t, words, voice, base, 0., len(a) / sr)
    out[n] = [(p, round(o + x * s, 3), round(o + y * s, 3)) for p, x, y in ph]; print(n, "fit %.2f speed %.2f x%.2f" % (c, f, s), " ".join("%s%.2f" % (p, x) for p, x, y in out[n]), "| %.2f" % (len(a) / sr))
json.dump(out, open(os.path.join(HERE, "phones.json"), "w"), ensure_ascii=False)
