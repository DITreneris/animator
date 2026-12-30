"""Tomas's teaser theme (120 BPM, a bar = 2 s: bars 0-7 sly groove, 8-10 full band, 11 the rise)."""
import numpy as np,subprocess
from paths import ASSETS
SR=48000
M=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',ASSETS+'uptimez-s2-teaser-theme.mp3','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float).reshape(-1,2)
