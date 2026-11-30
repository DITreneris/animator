"""Office Noir 5: props sheet v3 (second outside review, 30 Nov): the six silhouettes that did not read, v2 | v3.

  python3 on5_props_sheet_v3.py OUT.png
"""
import sys
import on5_props_sheet_v2 as sv
import props_on5 as po, pam_on5 as pm5
from kit import Ctx, INK
def fk(level):
    def d(k, x, y, s):
        pm5.FORK_V2[0] = level
        try: pm5.fork(k, x - 40 * s, y, 0.0, s, stuck=False)
        finally: pm5.FORK_V2[0] = False
    return d
def rows():
    return [
        ("beard", lambda k: (po.beard(k,-40,-14,0.8,0,"on"), po.beard(k,30,-14,0.8,0,"loose")),
         lambda k: (po.beard3(k,-56,-14,0.85,0,"on"), po.beard3(k,0,-12,0.85,0,"loose"), po.beard3(k,58,-2,0.85,0,"limp")),
         lambda k,s: po.beard3(k,0,-10*s,s,0,"on")),
        ("trumpet case + coins", lambda k: po.case(k,0,34,0.75,"open"),
         lambda k: (po.case3(k,-46,8,0.62,"open"), po.case3(k,56,10,0.5,"shut")), lambda k,s: po.case3(k,0,4*s,s,"open")),
        ("fork (head v2)", lambda k: fk(2)(k,0,0,1.3), lambda k: fk(3)(k,0,0,1.3), lambda k,s: fk(3)(k,0,0,s)),
        ("whistle", lambda k: po.whistle(k,-20,0,2.0), lambda k: po.whistle3(k,-40,-4,1.9), lambda k,s: po.whistle3(k,-22*s,-3*s,s)),
        ("glass", lambda k: (po.glass(k,-30,30,1.5,"full"), po.glass(k,30,30,1.5,"tilted",-0.5)),
         lambda k: (po.glass3(k,-50,40,1.3,"full"), po.glass3(k,0,40,1.3,"tilted",-0.5), po.glass3(k,50,40,1.3,"empty")),
         lambda k,s: po.glass3(k,0,24*s,s)),
        ("cork", lambda k: po.cork(k,0,0,2.4), lambda k: (po.cork3(k,-20,0,2.4), po.cork3(k,24,0,2.4,1.2)), lambda k,s: po.cork3(k,0,0,s)),
    ]
if __name__ == "__main__":
    sv.rows = rows
    sv.main(sys.argv[1] if len(sys.argv) > 1 else "/tmp/on5_props_v3.png",
            "OFFICE NOIR 5 - THE PROPS v3 (30 Nov): the six silhouettes the second review failed",
            ("v2 (before)", "v3 and its states", "v3, medium shot, grey pass (1/2 of 1080)", "270 px"))
