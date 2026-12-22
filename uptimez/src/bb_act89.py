"""THE BIG BANG (episode 17): the sequence from the burst to the exit, alone (8.1 -> 9.4b), to judge the pause at the shoes
(Tomas 19 Dec: "gal tos pradžioj sekundės ir nenaudosim, pažiūrėsim, kaip su sprogimu").

  the burst scene (bb_burst.py: 8.1 take, 8.2 flash, 8.3 CCTV)          3.9 s
  9.1 the throne in the smoke, the page on its seat (board key, a sketch) 1.8 s
  9.2 Don's smoking shoes and the wad (board key, a sketch)              1.0 s
  9.3 Pam sprays (Runway take, 0.3-2.3 s)                                2.0 s
  the exit scene (bb_exit.py: the pause, the cloud, the dutch run)       4.3 s
Versions: A with the pause at the shoes as it is (1.8 s), B with it cut to 0.6 s (Tomas: B), C = B with 9.1's Runway take (tinka), D = C with 9.2's code smoke.

  python3 bb_act89.py   ->  ../the-big-bang/runway/act89/bb_act89_A.mp4, bb_act89_B.mp4 (+ strips)
"""
import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.join(HERE, "..", "the-big-bang")
RW = os.path.join(EP, "runway")
OUT = os.path.join(RW, "act89")
BOARD = "/tmp/bb_talkboard"            # the talking board's keys (bb_talkboard.py writes them there)
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-r", "30",
       "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2"]


def run(*a):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + list(a), check=True)


def still(png, dur, out):
    run("-loop", "1", "-t", str(dur), "-i", png, "-f", "lavfi", "-t", str(dur), "-i", "anullsrc=r=48000:cl=stereo",
        "-vf", "scale=540:960,fps=30", "-shortest", *ENC, out)


def clip(src, a, b, out, audio=True):
    if audio:
        run("-ss", str(a), "-t", str(b - a), "-i", src, "-vf", "scale=540:960,fps=30", *ENC, out)
    else:
        run("-ss", str(a), "-t", str(b - a), "-i", src, "-f", "lavfi", "-t", str(b - a), "-i", "anullsrc=r=48000:cl=stereo",
            "-map", "0:v", "-map", "1:a", "-vf", "scale=540:960,fps=30", "-shortest", *ENC, out)


def build():
    w = os.path.join(OUT, "_work"); os.makedirs(w, exist_ok=True)
    p = lambda n: os.path.join(w, n)
    clip(os.path.join(RW, "burst", "bb_burst_scene_v1.mp4"), 0, 3.9, p("burst.mp4"))
    still(os.path.join(BOARD, "9.1.png"), 1.8, p("91.mp4"))
    still(os.path.join(BOARD, "9.2.png"), 1.0, p("92.mp4"))
    clip(os.path.join(RW, "takes", "rw_pam_9_3_v1.mp4"), 0.3, 2.3, p("93.mp4"), audio=False)
    ex = os.path.join(RW, "exit", "bb_exit_scene_v1.mp4")
    clip(ex, 0, 4.34, p("exitA.mp4"))
    clip(ex, 1.2, 4.34, p("exitB.mp4"))                       # B: the pause from 1.8 s to 0.6 s
    # C = B with 9.1 from its Runway take (19 Dec): 0.8-3.5 s (the page enters, rocks down, lands) at 1.5x = 1.8 s
    run("-ss", "0.8", "-t", "2.7", "-i", os.path.join(RW, "takes", "rw_9_1_v1.mp4"), "-f", "lavfi", "-t", "1.8",
        "-i", "anullsrc=r=48000:cl=stereo", "-map", "0:v", "-map", "1:a",
        "-vf", "setpts=PTS/1.5,scale=540:960,fps=30", "-t", "1.8", *ENC, p("91rw.mp4"))
    # D = C with 9.2 drawn over its Gemini key (bb_after92.py scene, 1.0 s; Tomas: no Runway, option A)
    clip(os.path.join(RW, "after92", "bb_9_2_v1.mp4"), 0, 1.0, p("92sm.mp4"), audio=False)
    for v in ("A", "B", "C", "D"):
        lst = p("list_%s.txt" % v)
        with open(lst, "w") as f:
            f.writelines("file '%s'\n" % p(n) for n in ("burst.mp4", "91rw.mp4" if v in "CD" else "91.mp4",
                                                         "92sm.mp4" if v == "D" else "92.mp4", "93.mp4",
                                                         "exit%s.mp4" % ("B" if v in "CD" else v)))
        out = os.path.join(OUT, "bb_act89_%s.mp4" % v)
        run("-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out)
        run("-i", out, "-vf", "fps=3,scale=135:240,tile=40x1", "-frames:v", "1", os.path.join(OUT, "bb_act89_%s_strip.png" % v))
        d = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out]).decode().strip()
        print("wrote", out, d, "s")


if __name__ == "__main__":
    build()
