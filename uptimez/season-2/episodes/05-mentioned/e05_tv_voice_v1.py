"""E05 5.6 s: the hall TV speaks (Tomas, 25 Dec: the silent TV read as a fault; his pick A). E02's own take 3a_don up to its pause, "The robot restored me", through a small speaker.   python3 e05_tv_voice_v1.py"""
import os, numpy as np, soundfile as sf
from scipy import signal
H = os.path.dirname(os.path.abspath(__file__)); a, s = sf.read(H + "/../02-risen/voices/3a_don.wav"); a = a[:int(1.42 * s)].copy(); n = int(.03 * s); a[-n:] *= np.linspace(1, 0, n)
a = signal.sosfilt(signal.butter(3, (420, 3400), "band", fs=s, output="sos"), a); a = np.tanh(a / np.abs(a).max() * 1.6); sf.write(H + "/voices/2t_tv.wav", a * .7, s)
