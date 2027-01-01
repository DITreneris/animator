"""Coming to the Meeting: the 1080 master from v50 (1 Jan 2027, Tomas picked "upscale v50" over a native 2x build, because
the Gemini heads and figures, the lift clips, the lips and the bubbles exist at 540 only).

Picture: v50's own frame PNGs (1508, lossless; the builder's mp4 ends one frame short, its mux uses -shortest) scaled to 1080x1920 with Lanczos and a light unsharp mask, BT.709 tagged, 30 fps, same frame count.
Sound: v50's mix brought to -14 LUFS, true peak under -1 dBTP (two-pass loudnorm), AAC 192k.
Usage (from src/): python3 ctm_master50.py  ->  animatic/ctm_master_v50_1080.mp4
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ANIM = os.path.join(HERE, "..", "coming-to-the-meeting", "animatic")
SRC = os.path.join(ANIM, "ctm_animatic_v50.mp4")                     # the sound
FRAMES = "/tmp/ctm_animatic_frames_v50"                                  # the picture (run ctm_animatic.py v50 first)
OUT = os.path.join(ANIM, "ctm_master_v50_1080.mp4")
LN = "loudnorm=I=-14:TP=-1.5:LRA=11"


def main():
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", SRC, "-af", LN + ":print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True)
    txt = r.stderr
    m = json.loads(txt[txt.rindex("{"):txt.rindex("}") + 1])
    ln2 = (LN + ":measured_I={input_i}:measured_TP={input_tp}:measured_LRA={input_lra}:measured_thresh={input_thresh}"
           ":offset={target_offset}:linear=true").format(**m)
    vf = ("scale=1080:1920:flags=lanczos,unsharp=5:5:0.6:5:5:0.0,"
          "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p")
    n = len([f for f in os.listdir(FRAMES) if f.endswith(".png")])
    dur = n / 30.0
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "30", "-i", os.path.join(FRAMES, "f%05d.png"),
                    "-i", SRC, "-map", "0:v", "-map", "1:a", "-vf", vf,
                    "-af", ln2 + ",aresample=48000,apad,atrim=0:%.4f" % dur,
                    "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-profile:v", "high",
                    "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-color_range", "tv",
                    "-r", "30", "-frames:v", str(n), "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", OUT],
                   check=True)
    print("wrote", OUT, n, "frames")


if __name__ == "__main__":
    sys.exit(main())
