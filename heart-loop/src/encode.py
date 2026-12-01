#!/usr/bin/env python3
"""Mux build/f/ and the sound into the posted cut, the x3 and the cover. No -shortest: it drops
the last frames, and the last frame is the join."""
import shutil, subprocess
V = ("-c:v libx264 -pix_fmt yuv420p -crf 16 -maxrate 14M -bufsize 28M -preset slow -colorspace bt709 "
     "-color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 192k -movflags +faststart")
G = "noise=alls=2:allf=t+u,scale=out_color_matrix=bt709:out_range=tv"
run = lambda c: subprocess.run(c, shell=True, check=True)
run("ffmpeg -y -loglevel error -framerate 30 -i build/f/f%%03d.png -i build/heart_loop.wav -vf %s %s "
    "build/heart_operates_itself_1080.mp4" % (G, V))
run("ffmpeg -y -loglevel error -stream_loop 2 -framerate 30 -i build/f/f%%03d.png -i build/heart_loop_x3.wav "
    "-vf %s %s build/heart_operates_itself_1080_x3.mp4" % (G, V))
shutil.copy("build/f/f010.png", "build/heart_cover.png")
print("build/heart_operates_itself_1080.mp4")
