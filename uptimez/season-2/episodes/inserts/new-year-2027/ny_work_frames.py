"""Work frames for Tomas's 32 generated phases: the two approved stills, people only, on flat green, same place and size as in the film (1080x1920).
python3 ny_work_frames.py <out dir>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); OUT = sys.argv[1]; sys.argv = ["x", "1", ""]
import ny_stills_v3 as S, cairo
def green(*a): s = cairo.ImageSurface(cairo.FORMAT_RGB24, S.W, S.H); c = cairo.Context(s); c.set_source_rgb(0, 1, 0); c.paint(); return s
S.room = green; no = lambda *a, **k: None
for q in ("track", "bar", "text", "confetti", "flake", "soft", "shake", "drop", "chair"): setattr(S, q, no)
S.SP.R.contact = no
for n, f in ((1, S.still1), (2, S.still2)): S.OUT = os.path.join(OUT, "ny_work_%s.png" % ("A_don" if n == 1 else "B_pam_don")); f()
