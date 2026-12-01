#!/usr/bin/env python3
"""Mux build/out5/ and a soundtrack into the posted cut and its x3. No -shortest: it drops the last
frames, and the last frame is the join.   python3 src/encode.py A | B   (A machine, B with the cello)"""
import subprocess, sys
S = sys.argv[1] if len(sys.argv) > 1 else "B"
V = ("-c:v libx264 -pix_fmt yuv420p -crf 16 -maxrate 14M -bufsize 28M -preset slow -colorspace bt709 "
     "-color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 192k -movflags +faststart")
G = "noise=alls=2:allf=t+u,scale=out_color_matrix=bt709:out_range=tv"
run = lambda c: subprocess.run(c, shell=True, check=True)
wav = "build/blackout_loop" + ("" if S == "A" else "_cello")
name = "build/blackout_1080" + ("" if S == "A" else "_cello")
run("ffmpeg -y -loglevel error -framerate 30 -i build/out5/f%%03d.png -i %s.wav -vf %s %s %s.mp4" % (wav, G, V, name))
run("ffmpeg -y -loglevel error -stream_loop 2 -framerate 30 -i build/out5/f%%03d.png -i %s_x3.wav -vf %s %s %s_x3.mp4" % (wav, G, V, name))
print(name + ".mp4")
