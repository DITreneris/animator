"""Secret Santa v14 cover (14 Dec): B2's concept ("LOVE DENIED.", rules-covers 0: one emotion, one conflict, one object,
2 words) kept, the object brought to the v14 film: in place of the wrapped present, the thing the film turns on, her
own tag, barred by HR (TO, FROM and the kiss under black bars, ss6_props.tag6), tied to the present on her hands
(a tag alone over her hands floated: no hand held it). The robot's screen stays B2's
crossed-out heart (an icon, not the PERSONAL DATA words: rules-covers 1.5). Drawn with the film's rigs (thumb_ss3's
stage and the v14 film's hands edition, ss_hands6.setup()), not a film frame.
Usage: python3 cover_ss_v14.py OUTDIR  -> ss_cover_v14.png
"""
import os
import sys

import thumb_ss3 as T
import ss_hands6 as sh
import ss6_props as p6
import robot_ss as rs
import pam_ss as ps
import ss_set as S

sh.setup()                                    # v13/v14's hands: canon_hands edition "2026-12-10"
TAG = (-4.0, -110.0, 0.66, -0.14)             # her barred tag on her present's bow, as on the counter in L11 (dx, dy, scale, turn)


def cover():
    rx, px = T.X["robot"], T.X["robot"] + 118
    keep = (rs.magnifier_heart, rs.rm._lines, S.paper_chains, S.fairy_lights)
    rs.magnifier_heart = lambda c, x, y, r, col: T.crossed_heart(c, x, y, r * 1.45, col)
    rs.rm._lines = lambda *a, **kw: None
    S.paper_chains = S.fairy_lights = lambda *a, **kw: None

    def d(k, c):
        ps.pam(k, px, T.FEET - 4, 1.0, ps.POSE_SHY, "approve", look=(-1, 0.1), lean=-8)
        S.present(k, px + 2, T.FEET - 120, 52, 42, S.RED, S.GOLD, 966)          # B2's present on her hands
        dx, dy, s, rot = TAG
        p6.tag6(k, px + dx, T.FEET + dy, s, rot=rot, bars=("to", "from", "kiss"), state="kissed")
        rs.robot(k, rx, T.FEET, 1.0, "stand", "personal", look=(1, 0))
    try:
        return T.stage((rx + 50, T.FEET - 228, 2.6), d, "LOVE DENIED.", ty=405, dim=0.22)
    finally:
        rs.magnifier_heart, rs.rm._lines, S.paper_chains, S.fairy_lights = keep


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(out, exist_ok=True)
    cover().write_to_png(os.path.join(out, "ss_cover_v14.png"))
