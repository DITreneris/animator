"""PICK A SIDE v10: the new lines, the same voices (ps_voices.take). -> ps_voices/takes/<name>.wav + what the recogniser hears"""
import os, sys
os.environ.setdefault("ASR_DIR", "/tmp/asr/sherpa-onnx-whisper-base.en")
import numpy as np, soundfile as sf
import ps_voices as pv, sound_ob as ob
NEW = [("v10_who", "DON", "Who invited you?", "Who invited you?", 0.95), ("v10_general", "DON", "General Pam?", "General Pam?", 0.92), ("v10_her", "FATHER", "Her too.", "Her, too!", 1.0),
       ("v10_denied", "ROBOT", "Access denied.", "Access denied.", 1.0), ("v16_step", "DON", "General Pam? Your step!", "General Pam? Your step!", 0.95), ("v10_ceo", "ROBOT", "Border breach. One CEO.", "Border breach. One C. E. O.", 1.0),
       ]
r = pv.recognizer()
for n, who, line, give, sp in NEW:
    if len(sys.argv) > 1 and n not in sys.argv[1:]:
        continue
    a = ob.trim(np.asarray(pv.take(who, give, sp), dtype=np.float64)); sf.write("%s/%s.wav" % (pv.OUT, n), a.astype(np.float32), pv.SR)
    b = np.interp(np.linspace(0, len(a) - 1, int(len(a) / 3)), np.arange(len(a)), a); h = []
    for w in (b, np.concatenate([np.zeros(4800), b]), np.concatenate([b, np.zeros(4800)])):
        s = r.create_stream(); s.accept_waveform(16000, w.astype(np.float32)); r.decode_stream(s); h.append(s.result.text.strip())
    print(n, round(len(a) / pv.SR, 2), "s", line, "|", h)
