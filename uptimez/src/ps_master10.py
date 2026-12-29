"""PICK A SIDE (episode 14), the film v24 (29 Dec): the whole build in one file. Nothing is drawn here; ps_frame.install() chains the film's modules.
  python3 ps_master10.py draw 0 & python3 ps_master10.py draw 1; wait     scenes 1-2 / 3-6 at native 1080 -> OUT/m/%05d.jpg (30 a second where somebody speaks,
                                                                          15 doubled elsewhere). In film order: a shot's camera is cached at its first drawing
  python3 ps_master10.py sound                                            OUT/mix.wav (the voices are the takes in ps_voices/takes)
  python3 ps_master10.py mux                                              OUT/pick_a_side_v24_1080.mp4 (not committed)
  python3 ps_master10.py still SID:T [SID:T ...]                          stills in OUT
PS_OUT = the output folder (/tmp/ps_master10); UPTIMEZ_LIB = the canon's the-blueprint/rough_work/pic_hands (DITreneris/uptimez), UPTIMEZ = that repo's root.
uptimez/src/models (Kokoro, not committed) must be there: older sound modules load it on import.
Then the gates: tools/motion_gate.py (M1-M4), tools/loop_gate.py, ps_hand_gate.py."""
import inspect, os, shutil, subprocess, sys, textwrap
ARGS = sys.argv[1:]; OUT = os.environ.get("PS_OUT", "/tmp/ps_master10"); sys.argv = ["x"]; FRAMES = 2054


def setup(hires=2):
    import ps_film_fix as fx, ps_film as pf, ps_scenes as ps
    fx.setup()
    exec(textwrap.dedent(inspect.getsource(fx.master).split("import os, shutil, subprocess\n")[1].split("ps.HIRES[0] = 2")[0]), dict(ps=ps, pf=pf, dp=fx.dp))
    import ps_gem_hands as PG, ps_don_canon as DC, ps_cast_canon as CC, ps_frame as FR
    PG.install(); DC.install(); CC.install(); FR.install(); ps.HIRES[0] = hires
    return pf, PG


def draw(part):
    import cv2, numpy as np
    pf, PG = setup(); import ps_talk10 as TK
    os.makedirs(OUT + "/m", exist_ok=True); n0 = 0
    PG.use("1.1", 0.0); pf.drawing("1.1", 0.0)
    for n in range(1, 7):
        for sid in pf.SCENES[n]:
            count = int(round(pf.DUR[sid] * pf.DPS))
            for i in range(count) if (n >= 3) == bool(part) else ():
                for h in (0, 1):
                    p = OUT + "/m/%05d.jpg" % (2 * (n0 + i) + h); t = i / pf.DPS + h / 30
                    if h and not (TK.spoken(sid, t) and t < pf.DUR[sid] - 1e-6):
                        shutil.copy(OUT + "/m/%05d.jpg" % (2 * (n0 + i)), p); continue
                    PG.use(sid, t); im, _ = pf.drawing(sid, t); im.flush()
                    cv2.imwrite(p, np.ndarray((im.get_height(), im.get_stride() // 4, 4), np.uint8, im.get_data())[:1920, :1080, :3], [1, 98])
            n0 += count
    print("drawn, part", part, 2 * n0, flush=True)


def sound():
    setup(1); import ps_mix, ps_mix10 as M
    os.makedirs(OUT, exist_ok=True); M.build(OUT + "/mix.wav")


def mux():
    subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-i", OUT + "/m/%05d.jpg", "-i", OUT + "/mix.wav", "-vf",
        "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-frames:v", str(FRAMES), "-c:v", "libx264", "-preset", "veryfast", "-crf", "14",
        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-c:a", "aac", "-aac_tns", "0", "-b:a", "256k", "-movflags", "+faststart",
        OUT + "/pick_a_side_v24_1080.mp4"])


def still(jobs):
    pf, PG = setup(); os.makedirs(OUT, exist_ok=True)
    for sid, t in (j.split(":") for j in jobs):
        PG.use(sid, float(t)); im, _ = pf.drawing(sid, float(t)); im.write_to_png("%s/%s_%s.png" % (OUT, sid, t))


if __name__ == "__main__":
    dict(draw=lambda: draw(int(ARGS[1])), sound=sound, mux=mux, still=lambda: still(ARGS[1:]))[ARGS[0]]()
