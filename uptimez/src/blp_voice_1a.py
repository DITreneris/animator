"""Blooper 1a's lines: Father voice B (dh_voices), Pam voice A bf_emma (da_voices' way). KOKORO_DIR=... ASR_DIR=... python3 blp_voice_1a.py -> blp_voices/"""
import soundfile as sf, numpy as np, dh_voices as D, sound_xmas as sx, sound_bc as bc, sound_ob as ob
import blp_voice as V
def put(n, a): a = ob.trim(np.asarray(a, dtype=np.float64)); sf.write(f"blp_voices/{n}.wav", a.astype(np.float32), D.SR); print(n, round(len(a) / D.SR, 2), V.hear(a))
put("father_1a", D.father_line("I said, take it to repair."))
for n, t in (("pam_1a_some", "Some say."), ("pam_1a_others", "Others work."), ("pam_1a_whole", "Some say. Others work."), ("pam_1a_alt", "Some talk. Others work.")):
    put(n, bc.norm(sx.best_take(t, "bf_emma", .92 * .85, "en-gb")))
