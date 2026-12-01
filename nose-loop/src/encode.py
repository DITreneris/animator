#!/usr/bin/env python3
"""Mux build/f/ and build/nose.wav into the posted cut, the x3 and the cover. No -shortest: it drops
the last frames, and the last frame is the join."""
import shutil, subprocess, sys
S = sys.argv[1] if len(sys.argv) > 1 else "A"                  # A (the posted cut): the machine alone; B: with the oboe
V = ("-c:v libx264 -pix_fmt yuv420p -crf 16 -maxrate 14M -bufsize 28M -preset slow -colorspace bt709 "
     "-color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 192k -movflags +faststart")
G = "noise=alls=2:allf=t+u,scale=out_color_matrix=bt709:out_range=tv"
run = lambda c: subprocess.run(c, shell=True, check=True)
run("ffmpeg -y -loglevel error -framerate 30 -i build/f/f%%03d.png -i build/nose_%s.wav -vf %s %s build/breathe_1080_%s.mp4" % (S, G, V, S))
run("ffmpeg -y -loglevel error -stream_loop 2 -framerate 30 -i build/f/f%%03d.png -i build/nose_%s_x3.wav -vf %s %s build/breathe_1080_%s_x3.mp4" % (S, G, V, S))
shutil.copy("build/f/f000.png", "breathe_cover.png")            # the held breath
print("build/breathe_1080_%s.mp4" % S)
