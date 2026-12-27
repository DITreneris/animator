"""Father's lines in his series voice, fixed (26 Dec, Tomas picked "B: low, normal pace").

Daddy's Home voice B (am_onyx + bm_george 0.45, speed 0.84) lowered 3 semitones with rubberband (formants kept),
so the pitch drops without slowing the line. sound_on.pitch lowers by resampling, which also slowed it to ~71 %
(and B2 at 0.76/-4 to ~60 %: "Visit him." sounded dead). Set in ftm_insert_v2's process only; dh_voices is untouched.
"""
import os, subprocess, tempfile
import numpy as np, soundfile as sf
import sound_on as so, sound_bc as bc, sound_ob as ob

SR = 48000


def _rb(a, semis):
    d = tempfile.mkdtemp(); i, o = os.path.join(d, "i.wav"), os.path.join(d, "o.wav")
    sf.write(i, a, SR)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", i, "-af",
                    "rubberband=pitch=%f:formant=preserved" % (2 ** (semis / 12)), o], check=True)
    return sf.read(o)[0]


def install(dv):
    v, sp, semis, _ = dv.FATHER["B"]
    voice = so.blend(v[0], v[1], v[2])
    dv.father_line = lambda txt: ob.trim(np.asarray(bc.norm(ob.warm(_rb(so.dry(txt, voice, sp), semis))), np.float64))
