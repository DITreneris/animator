"""THE BIG BANG (episode 17), P7 segment 2c: the takes picked in the 21 Dec grill, on the board's held key clips
(bb_take: the person as a layer over the empty plate). One function per shot; each says its beats.

  python3 bb_take_shots.py 5.3 [...]   ->  ../the-big-bang/runway/takes2/bb_<sid>_take_v1.mp4
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "the-big-bang", "runway", "takes2")
V = 1


def t53(t):
    """5.3 Don, "Almost done." (0.4-1.29): a little chin-up before the line (anticipation), on "done." he cocks his
    head, proud, and rises on his toes (accent), settles a little and holds it; breathing all through"""
    import bb_take as K
    deg = -K.bump(t, 0.20, 0.15, 0.30, 2.0) + K.bump(t, 0.85, 0.12, 9.0, 6.0) - K.bump(t, 1.05, 0.15, 9.0, 2.0)
    dy = -K.bump(t, 0.85, 0.10, 0.45, 2.0) - K.bump(t, 1.2, 0.2, 9.0, 0.8)
    return K.breath(t), dy, deg


SHOTS = {"5.3": dict(src=("keys", "bb_5_3_v1_v6.mp4"), take=t53, feet=(245, 960), neck=(245, 479), head=(128, 362),
                    ell=((243, 372), (112, 112)))}


def main(sids):
    sys.path.insert(0, HERE); os.chdir(HERE)
    import bb_talkboard3 as T
    T.setup()
    import bb_take as K
    os.makedirs(OUT, exist_ok=True)
    for sid in sids:
        d = SHOTS[sid]
        pl = K.plate(sid)
        src = os.path.join(HERE, "..", "the-big-bang", "runway", *d["src"])
        out = os.path.join(OUT, "bb_%s_take_v%d.mp4" % (sid.replace(".", "_"), V))
        pm = K.person_static(sid, pl, clip=src)
        K.run(src, pl, out, d["take"], d["feet"], d["neck"], d["head"], pmask=pm, head_ell=d.get("ell"))
        print("wrote", out)


if __name__ == "__main__":
    main(sys.argv[1:])
