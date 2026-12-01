"""Office Noir 5: props sheet v4 (two reviews of the review pack, 30 Nov): the eight props changed, v3 | v4.

  python3 on5_props_sheet_v4.py OUT.png
"""
import sys
import on5_props_sheet_v2 as sv
import props_on5 as po


def rows():
    return [
        ("glass: rigid tilt (5.5)", lambda k: (po.glass3(k, -50, 40, 1.3, "full"), po.glass3(k, 0, 40, 1.3, "tilted", -0.5), po.glass3(k, 50, 40, 1.3, "tilted", -0.9)),
         lambda k: (po.glass4(k, -50, 40, 1.3, "full"), po.glass4(k, 0, 40, 1.3, "tilted", -0.5), po.glass4(k, 50, 40, 1.3, "tilted", -0.9)),
         lambda k, s: po.glass4(k, 0, 24 * s, s, "tilted", -0.5)),
        ("poison bottle + bow", lambda k: (po.poison(k, -36, 44, 1.5), po.poison(k, 36, 44, 1.5, 0.0, False, True)),
         lambda k: (po.poison4(k, -36, 44, 1.5), po.poison4(k, 36, 44, 1.5, 0.0, False, True)), lambda k, s: po.poison4(k, 0, 24 * s, s)),
        ("cork", lambda k: (po.cork3(k, -20, 0, 2.4), po.cork3(k, 24, 0, 2.4, 1.2)), lambda k: (po.cork4(k, -20, 0, 2.4), po.cork4(k, 24, 0, 2.4, 1.2)),
         lambda k, s: po.cork4(k, 0, 0, s)),
        ("yarn ball", lambda k: po.yarn_ball(k, -14, 0, 2.2), lambda k: po.yarn_ball4(k, -14, 0, 2.2), lambda k, s: po.yarn_ball4(k, -8 * s, 0, s)),
        ("trumpet case, shut", lambda k: po.case3(k, 0, 0, 0.9, "shut"), lambda k: po.case4(k, 0, -6, 0.9, "shut"), lambda k, s: po.case4(k, 0, 0, s * 0.6, "shut")),
        ("beard, limp", lambda k: po.beard3(k, 0, 0, 1.3, 0, "limp"), lambda k: po.beard4(k, 0, -30, 1.3, 0, "limp"), lambda k, s: po.beard4(k, 0, -24 * s, s, 0, "limp")),
        ("Father's keys", lambda k: (po.keys(k, -34, -40, 1.5), po.keys(k, 34, -40, 1.5, swing=0.5)),
         lambda k: (po.keys(k, -40, -44, 1.4, v4=True), po.keys(k, 44, -44, 1.4, swing=0.5, v4=True)), lambda k, s: po.keys(k, 0, -28 * s, s, v4=True)),
    ]


if __name__ == "__main__":
    sv.rows = rows
    sv.main(sys.argv[1], "OFFICE NOIR 5  props v4: the seven changed after the review pack's two reviews", ("v3 (was)", "v4", "film: grey pass", "270"))
