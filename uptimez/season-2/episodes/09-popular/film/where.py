"""Where E09 finds its drawings. Everything is in this repo, except DITreneris/uptimez (the canon): set UPTIMEZ_CANON to its checkout. Named `where`, because E08's `paths` is imported too (E08 changes the working folder: every path here is absolute)."""
import os, sys
E = os.path.dirname(os.path.abspath(__file__)) + "/"; S2 = os.path.abspath(E + "../../..") + "/"; REPO = os.path.abspath(S2 + "../..") + "/"; F8 = S2 + "episodes/08-good-judgement/film"
UZ = os.environ.get("UPTIMEZ_CANON") or sys.exit("set UPTIMEZ_CANON to a checkout of DITreneris/uptimez"); UZ = os.environ["UPTIMEZ_CANON"] = os.path.abspath(UZ) + "/"
if E not in sys.path: sys.path.insert(0, E)
