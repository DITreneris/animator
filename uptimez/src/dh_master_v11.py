"""Daddy's Home v11: the 1080x1920 master. dh_film_v11's own render (the same scene modules, planner and hands as the 540
film), each scene drawn at hi=2 (native 1080, set_device_scale), then joined with the same cuts and sound.
  python3 dh_master_v11.py [1-8 ...]  ->  ../daddys-home/dh_s{n}_anim_v11_1080.mp4
  python3 dh_master_v11.py join       ->  ../daddys-home/daddys_home_anim_v11_1080.mp4"""
import os
import sys
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); sys.path.insert(0, HERE)
import dh_film_v11 as fv

fv.VERS.update({n: "v11_1080" for n in range(1, 9)})


def render(n):
    if n in (1, 2, 3):
        m = __import__("dh_anim%d" % n)
        real = m.main
        m.main = lambda hi=1, _r=real: _r(2)
    else:
        m = __import__("dh_anim%d" % n).sc
        real = m.main
        m.main = lambda hi=1, _r=real: _r(2)
    try:
        fv.render(n)
    finally:
        m.main = real


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["join"]:
        out = "%s/daddys_home_anim_v11.mp4" % fv.OUT
        keep = out + ".540.keep"; os.rename(out, keep)
        loop = "%s/daddys_home_anim_v11_loop.mp4" % fv.OUT
        if os.path.exists(loop):
            os.rename(loop, loop + ".540.keep")
        try:
            fv.join()
            os.rename(out, "%s/daddys_home_anim_v11_1080.mp4" % fv.OUT)
        finally:
            os.rename(keep, out)
            if os.path.exists(loop + ".540.keep"):
                os.rename(loop + ".540.keep", loop)
    else:
        for n in (map(int, a) if a else range(1, 9)):
            render(n)
