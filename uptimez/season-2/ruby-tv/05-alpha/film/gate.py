"""Every text box of the film against the app zones (runway/reusable/live-captions)."""
import os, re, sys
P = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, P + "/../../../runway/reusable/live-captions"); import zonegate as Z
f = open(P + "/film.py").read(); CAP = eval(re.search(r"^CAP=(\[.*\])$", f, re.M).group(1)); X = eval(re.search(r"^CAPX=(\{.*?\})", f, re.M).group(1))
L = [(t, Z.capbox(who, t, X.get(k, 0))) for k, who, t in CAP]; y0, p, o = map(int, re.search(r"y=(\d+)\+i\*(\d+)\+(\d+); c.save", f).groups())
Z.check(L + [(n, (590, y0 + i * p, 990, y0 + i * p + 2 * o)) for i, n in enumerate(("EX-CEO", "DECEASED", "RISEN", "LADIES' MAN"))])
