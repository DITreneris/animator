"""Vote for Her: Zoe's two lines from Runway (Brielle, 30 Dec, Tomas: "she is gen Z, she cannot be without emotion"). Cut from voices_vote/zoe_brielle.mp3, the film's lengths kept so that no cut moves.   python3 wom_vote_zoe.py"""
import os, subprocess, numpy as np, soundfile as sf
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "voices_vote"); R = 48000
a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", D + "/zoe_brielle.mp3", "-ac", "1", "-ar", str(R), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).astype(np.float64)
for n, S, gap, L in (("zoe_selfie", ((.70, 1.47), (1.69, 2.50)), .10, 81120), ("zoe_coffee", ((6.88, 7.74),), 0, 49200)):
    o = []
    for i, (s, e) in enumerate(S): x = a[int(s * R):int(e * R)].copy(); x[:400] *= np.linspace(0, 1, 400); x[-1400:] *= np.linspace(1, 0, 1400); o += ([np.zeros(int(gap * R))] if i else []) + [x]
    y = np.concatenate(o); assert len(y) <= L + 1500, (n, len(y), L); y = np.pad(y, (0, max(0, L - len(y))))[:L]; y[-900:] *= np.linspace(1, 0, 900); q = y[np.abs(y) > .01]; y = y * .125 / np.sqrt((q ** 2).mean()); y = y / max(1, np.abs(y).max() / .9); sf.write("%s/%s.wav" % (D, n), y, R); print(n, len(y) / R, "peak %.2f" % np.abs(y).max())
