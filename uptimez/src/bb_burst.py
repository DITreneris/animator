"""THE BIG BANG (episode 17): the burst (8.1 + 8.3) for Runway, step by step (Tomas 19 Dec: "darom pirmą prioritetą iš
eilės, žingsnis po žingsnio"; plan: the-big-bang-runway-plan-v1.md).

  8.1  B2, the machine alone on Pam's desk, the dial in the red: no person, no hand. The key is our set at 2x
       (1080x1920, the board draws it at 540): Runway makes it burst from this first frame.
  8.3  CAM 1 of the CCTV: the 16:9 work frame of the room (shots/gemini/work_cctv_16x9_work.png); Runway blows the room
       from it; the CCTV layout (two feeds, labels) stays ours and takes the take as CAM 1.

  python3 bb_burst.py keys   ->  ../the-big-bang/runway/burst/key_8_1.png, key_8_3_cam1.png
"""
import os
import sys
import shutil
import cairo
import kit
import bb_shots as P
import rv_set_bp as S

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "the-big-bang", "runway", "burst")


def still2x(cam, out=None):
    """S.still at 2x: the same scene drawn into a 1080x1920 surface"""
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1920)
    c = cairo.Context(s); c.scale(2, 2)
    k = kit.Ctx(c, 0)
    c.set_source_rgb(1, 1, 1); c.paint()
    S.scene(k, cam)
    return s


def key_8_1():
    cam = P.CAMS["B2"][0]
    P.MACHINE["8.1"] = "red"
    keep, kv2, kst, kstill = S.pam, S.PROPS_V2[0], dict(S.PROPS_STATE), S.still
    S.pam = lambda k: None
    S.PROPS_V2[0] = True; S.PROPS_STATE.update(chair="none", tag="TOMORROW", needle="red")
    S.still = still2x
    try:
        s = P._still_with_cord(cam, "8.1")
    finally:
        S.pam, S.PROPS_V2[0], S.still = keep, kv2, kstill
        S.PROPS_STATE.clear(); S.PROPS_STATE.update(kst)
    s.write_to_png(os.path.join(OUT, "key_8_1.png"))


def keys():
    os.makedirs(OUT, exist_ok=True)
    key_8_1()
    shutil.copyfile(os.path.join(P.GEM, "work_cctv_16x9_work.png"), os.path.join(OUT, "key_8_3_cam1.png"))
    print("wrote", OUT)


TAKES = os.path.join(HERE, "..", "the-big-bang", "runway", "takes")
B81 = os.path.join(TAKES, "rw_burst_8_1_v1.mp4")
B83 = os.path.join(TAKES, "rw_burst_8_3_v1.mp4")
V = 1


def scene():
    """the burst scene alone (Tomas: "darom scena po scenos"): 8.1 the take (the shudder sped up, the burst at its own
    speed), 8.2 the white flash (a cut of white over the burst's peak: code, not paint), 8.3 the CCTV layout with the
    take as CAM 1 (CAM 2 the throne, ours). A bang at the burst, the ring after it."""
    import subprocess
    import numpy as np
    import soundfile as sf
    w = os.path.join(OUT, "_work"); os.makedirs(w, exist_ok=True)
    run = lambda *a: subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + list(a), check=True)
    enc = ["-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-r", "30"]
    run("-ss", "1.0", "-t", "1.2", "-i", B81, "-vf", "setpts=PTS/2.0,fps=30,scale=540:960", *enc, os.path.join(w, "a.mp4"))   # shudder 0.6 s
    run("-ss", "2.2", "-t", "0.9", "-i", B81, "-vf", "fps=30,scale=540:960", *enc, os.path.join(w, "b.mp4"))                  # burst 0.9 s
    run("-ss", "2.3", "-i", B81, "-frames:v", "1", "-vf", "scale=540:960", os.path.join(w, "peak.png"))
    run("-loop", "1", "-t", "0.3", "-i", os.path.join(w, "peak.png"), "-vf",
        "fps=30,format=rgb24,geq=r='255-(255-r(X,Y))*0.1*T/0.3':g='255-(255-g(X,Y))*0.1*T/0.3':b='255-(255-b(X,Y))*0.1*T/0.3',format=yuv420p",
        *enc, os.path.join(w, "c.mp4"))                                                                                    # 8.2 white, 0.3 s
    bg = P.cctv_still(); bgp = os.path.join(w, "cctv_bg.png"); bg.write_to_png(bgp)
    run("-loop", "1", "-t", "2.1", "-i", bgp, "-ss", "0.5", "-t", "2.1", "-i", B83, "-filter_complex",
        "[1:v]fps=30,scale=675:380[f];[0:v]fps=30[b];[b][f]overlay=x=-67:y=60:shortest=1,format=yuv420p", *enc,
        os.path.join(w, "d.mp4"))                                                                                          # 8.3 2.1 s
    lst = os.path.join(w, "list.txt")
    with open(lst, "w") as f:
        f.writelines("file '%s'\n" % os.path.join(w, x) for x in ("a.mp4", "b.mp4", "c.mp4", "d.mp4"))
    run("-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", os.path.join(w, "v.mp4"))
    SR = 48000; total = 0.6 + 0.9 + 0.3 + 2.1
    mix = np.zeros(int(total * SR), np.float32); rng = np.random.default_rng(17)
    t_b = 0.6 + 0.05; nb = int(0.9 * SR); b0 = int(t_b * SR)                                   # the bang at the burst
    mix[b0:b0 + nb] += (rng.normal(0, 1, nb) * np.exp(-np.arange(nb) / (0.18 * SR)) * 0.55).astype(np.float32)
    r0 = int((0.6 + 0.9 + 0.3) * SR); nr = int(2.0 * SR)                                       # the ring under the CCTV
    mix[r0:r0 + nr] += (0.025 * np.sin(2 * np.pi * 3200 * np.arange(nr) / SR) * np.exp(-np.arange(nr) / (0.9 * SR))).astype(np.float32)
    wav = os.path.join(w, "a.wav"); sf.write(wav, np.clip(mix, -0.9, 0.9), SR)
    out = os.path.join(OUT, "bb_burst_scene_v%d.mp4" % V)
    run("-i", os.path.join(w, "v.mp4"), "-i", wav, "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", out)
    run("-i", out, "-vf", "fps=6,scale=135:240,tile=24x1", "-frames:v", "1", os.path.join(OUT, "bb_burst_scene_v%d_strip.png" % V))
    print("wrote %s | %.1f s" % (out, total))


if __name__ == "__main__":
    if sys.argv[1:] == ["scene"]:
        scene()
    if sys.argv[1:] == ["keys"]:
        keys()
