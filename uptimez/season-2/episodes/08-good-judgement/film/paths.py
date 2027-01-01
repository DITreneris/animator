"""Where E08 finds its drawings. Everything is in this repo, except DITreneris/uptimez (the canon): set UPTIMEZ_CANON to its checkout."""
import os, subprocess, sys, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"; ART = HERE + "art/"; V = HERE + "v/"; S2 = os.path.abspath(HERE + "../../..") + "/"
UZ = os.environ.get("UPTIMEZ_CANON") or sys.exit("set UPTIMEZ_CANON to a checkout of DITreneris/uptimez"); UZ = os.path.abspath(UZ) + "/"
WL = S2 + "episodes/inserts/word-of-mouth/"; OFFICE = S2 + "episodes/04-first-contract/set/set_gemini/office/"; RUBY = S2 + "characters/ruby_library/"; THEME = S2 + "music-bank/teaser/uptimez-s2-teaser-theme.mp3"
def take(f, w=720, h=1280): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-pix_fmt", "bgr24", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout, np.uint8).reshape(-1, h, w, 3)
os.chdir(HERE); sys.path[:0] = [HERE, WL, UZ + "src"]
