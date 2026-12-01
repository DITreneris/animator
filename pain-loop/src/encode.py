#!/usr/bin/env python3
"""Mux build/f/ and the sound into the posted cut, the x3 and the cover. No -shortest: it drops
the last frames, and the last frame is the join.

    python3 src/encode.py A      # the machine alone
    python3 src/encode.py B      # with the organ
"""
import shutil, subprocess, sys
S = sys.argv[1] if len(sys.argv) > 1 else "A"
V = ("-c:v libx264 -pix_fmt yuv420p -crf 16 -maxrate 14M -bufsize 28M -preset slow -colorspace bt709 "
     "-color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 192k -movflags +faststart")
G = "noise=alls=2:allf=t+u,scale=out_color_matrix=bt709:out_range=tv"
run = lambda c: subprocess.run(c, shell=True, check=True)
name = "build/pain_1080_" + ("machine" if S == "A" else "organ")
run("ffmpeg -y -loglevel error -framerate 30 -i build/f/f%%03d.png -i build/pain_loop_%s.wav -vf %s %s %s.mp4" % (S, G, V, name))
run("ffmpeg -y -loglevel error -stream_loop 2 -framerate 30 -i build/f/f%%03d.png -i build/pain_loop_%s_x3.wav -vf %s %s %s_x3.mp4" % (S, G, V, name))
shutil.copy("build/f/f024.png", "pain_cover.png")              # the flinch
print(name + ".mp4")
