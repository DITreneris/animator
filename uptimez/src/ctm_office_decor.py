"""ctm_office_v6's run with the canon lockup in frame (ledger 130): stills to /tmp/ctm_office_<sid>.png."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); os.chdir(HERE)
import bld_office as O
O.LOGO_CAM[0] = True
sys.argv = sys.argv[:1]
exec(open(os.path.join(HERE, "ctm_office_v6.py")).read())
