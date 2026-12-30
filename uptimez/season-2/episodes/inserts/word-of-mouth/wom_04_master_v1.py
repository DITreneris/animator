"""The Official Photo: the 1080x1920, 30 fps master of the approved 24 fps film (790 frames -> 988: the clips and drawings keep their 24 fps poses, the camera through Ruby's window is drawn anew).
    python3 wom_04_film.py; MUSIC=both python3 wom_04_sound.py DRAFT.mp4; python3 wom_04_film.py --master; python3 wom_04_master_v1.py OUT.mp4"""
import sys, subprocess, glob, numpy as np, soundfile as sf, scipy.signal as sg
n = len(glob.glob("/tmp/v54/film30/*.png")); x, sr = sf.read("/tmp/v54/mix.wav"); x = sg.resample(x, n * sr // 30)                    # 0.05 % longer: the sound loops on the same frame as the picture
sf.write("/tmp/v54/mix30.wav", x, sr, subtype="FLOAT"); r = subprocess.run("ffmpeg -hide_banner -i /tmp/v54/mix30.wav -af ebur128 -f null -", shell=True, capture_output=True, text=True).stderr; g = -14.2 - float(r.split("I:")[-1].split("LUFS")[0])
subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-i", "/tmp/v54/film30/%04d.png", "-i", "/tmp/v54/mix30.wav", "-map", "0:v", "-map", "1:a", "-vf", "scale=out_color_matrix=bt709:out_range=tv,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709", "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-profile:v", "high", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", "-movflags", "+faststart",
                "-af", "volume=%.2fdB,alimiter=limit=0.76:level=false:attack=2:release=60,aresample=48000" % g, "-c:a", "aac", "-b:a", "256k", sys.argv[1]], check=True)
print(n, "frames, gain %.1f" % g)
