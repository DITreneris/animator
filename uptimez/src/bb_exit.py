"""THE BIG BANG (episode 17): 9.4 + 9.4b, the pause at Don's shoes and the run from the cloud (script v6), for Runway.

Step 1, the work frame: BD (the blown glass door), the Client and Father side by side at the door (the Client moved to
the right of Father, so his hand on Father's arm can read; the board had him behind Father), drawn at 2x through the
canon (canon_enforce.setup(); the Client's hands through hands_ps). Gemini then paints the hold (the Client's hand on
Father's upper arm) and the haze of the room after the bang; that paint is Runway's first frame.

  python3 bb_exit.py work   ->  ../the-big-bang/runway/exit/work_9_4.png
"""
import os
import sys
import cairo
import kit
import pt_room as R
import bb_shots as P
import rv_set_bp as S
import bb_burst

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "the-big-bang", "runway", "exit")
MARKS = {"Father": ("bd_f", 165), "Client": ("bd_c", 245)}


def work():
    import canon_enforce as ch                               # no episode 15 modules: their kit.arm patch paints the
    ch.setup()                                               # Client's oily forearms in skin (bb_runway3, 19 Dec)
    import client_ps
    import rv_hands as rh
    client_ps.hand = rh.client_hand
    import canon_hands
    os.makedirs(OUT, exist_ok=True)
    cam = P.CAMS["BD"][0]
    # the people first, on their own layer: the room's drawing imports episode 16's rv_hands.setup() (rv_board3 ->
    # rv_layouts), whose episode 15 kit.arm patch paints the Client's oily forearms in skin
    cast = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
    c = cairo.Context(cast); c.scale(2, 2); k = kit.Ctx(c, 0)
    c.save(); R.view(c, *cam)
    import client_ps as cp
    import dh_cast as dc
    with canon_hands.people():
        cp.client(k, MARKS["Client"][1], S.MID, 0.52, look=(-1, 0))
        dc.father(k, MARKS["Father"][1], S.MID, 0.581672, "stand", "hard", (-1, 0))
    c.restore()
    import subprocess                                        # the room in its own process (its imports set up episode 16's
    rp = os.path.join(OUT, "_room_9_4.png")                  # hand wiring, which refuses to run after the canon's setup)
    subprocess.run([sys.executable, os.path.abspath(__file__), "room", rp], check=True)
    s = cairo.ImageSurface.create_from_png(rp)
    c = cairo.Context(s); c.set_source_surface(cast, 0, 0); c.paint()
    p = os.path.join(OUT, "work_9_4.png"); s.write_to_png(p); print("wrote", p)


def room(out):
    cam = P.CAMS["BD"][0]
    P.MACHINE["9.4"] = "destroyed"
    keep, kv2, kst, kstill = S.pam, S.PROPS_V2[0], dict(S.PROPS_STATE), S.still
    S.pam = lambda k: None
    S.PROPS_V2[0] = True; S.PROPS_STATE.update(chair="none", tag="TOMORROW", needle="red")
    S.still = bb_burst.still2x
    try:
        s = P._still_with_cord(cam, "9.4")
    finally:
        S.pam, S.PROPS_V2[0], S.still = keep, kv2, kstill
        S.PROPS_STATE.clear(); S.PROPS_STATE.update(kst)
    s.write_to_png(out)


TAKE = os.path.join(HERE, "..", "the-big-bang", "runway", "takes", "rw_exit_9_4_v1.mp4")
V = 1
# (in, out, speed, dutch deg, zoom, centre x, centre y in 720x1280): the pause straight; when the cloud comes in, a hard
# cut to a tilted, tighter frame for the run (Tomas 19 Dec: "fast cut, dutch angle"); the cloud swallows the frame
PIECES = [
    (0.00, 1.80, 1.0, 0, 1.00, 360, 640),     # 9.4: the pause, the hand on the arm (straight, as drawn)
    (1.80, 2.30, 1.0, -8, 1.10, 430, 600),    # cut: the cloud enters from the right, the frame tilts, both men in it
    (2.30, 3.60, 1.25, 9, 1.45, 260, 600),    # cut: the run, tilted the other way, a little faster
    (3.60, 4.60, 1.0, 9, 1.20, 330, 640),     # the cloud swallows the doorway
]


def scene():
    """9.4 + 9.4b alone (Tomas: "darom scena po scenos"): the take cut into pieces, each with its own speed and angle."""
    import subprocess
    import numpy as np
    import soundfile as sf
    w = os.path.join(OUT, "_work"); os.makedirs(w, exist_ok=True)
    run = lambda *a: subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + list(a), check=True)
    parts, t = [], 0.0
    for i, (a, b, sp, deg, z, cx, cy) in enumerate(PIECES):
        # rotate about the centre, enlarge enough to hide the corners, crop 720x1280 round (cx, cy), then 540x960
        zz = z * (1 + abs(np.sin(np.radians(deg))) * 1.6)
        vf = ("setpts=PTS/%g,scale=%d:%d,rotate=%g*PI/180:ow=iw:oh=ih:c=black,crop=720:1280:%d:%d,fps=30,scale=540:960"
              % (sp, round(720 * zz / 2) * 2, round(1280 * zz / 2) * 2, deg,
                 max(0, min(720 * zz - 720, cx * zz - 360)), max(0, min(1280 * zz - 1280, cy * zz - 640))))
        p = os.path.join(w, "p%d.mp4" % i)
        run("-ss", str(a), "-t", str(b - a), "-i", TAKE, "-vf", vf, "-an", "-c:v", "libx264", "-preset", "veryfast",
            "-crf", "16", "-pix_fmt", "yuv420p", p)
        parts.append(p); t += (b - a) / sp
    lst = os.path.join(w, "list.txt")
    with open(lst, "w") as f:
        f.writelines("file '%s'\n" % p for p in parts)
    vid = os.path.join(w, "v.mp4")
    run("-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", vid)
    SR = 48000; mix = np.zeros(int(t * SR), np.float32); rng = np.random.default_rng(3)
    t0 = PIECES[0][1] - PIECES[0][0]                          # the whoosh at the first cut, steps on glass in the run
    n = int(1.6 * SR); env = np.sin(np.linspace(0, np.pi, n)) ** 2
    wh = np.convolve(rng.normal(0, 1, n), np.ones(40) / 40, "same") * env * 1.4
    mix[int(t0 * SR):int(t0 * SR) + n] += wh[:len(mix) - int(t0 * SR)].astype(np.float32)
    t1 = t0 + (PIECES[1][1] - PIECES[1][0])
    for k in range(6):
        i0 = int((t1 + 0.04 + k * 0.17) * SR); m = int(0.05 * SR)
        mix[i0:i0 + m] += (rng.normal(0, 1, m) * np.exp(-np.arange(m) / (0.008 * SR)) * 0.35).astype(np.float32)
    wav = os.path.join(w, "a.wav"); sf.write(wav, np.clip(mix, -0.9, 0.9), SR)
    out = os.path.join(OUT, "bb_exit_scene_v%d.mp4" % V)
    run("-i", vid, "-i", wav, "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", out)
    run("-i", out, "-vf", "fps=5,scale=135:240,tile=%dx1" % int(t * 5 + 1), "-frames:v", "1",
        os.path.join(OUT, "bb_exit_scene_v%d_strip.png" % V))
    print("wrote %s | %.2f s" % (out, t))


if __name__ == "__main__":
    if sys.argv[1:] == ["scene"]:
        scene()
    if sys.argv[1:] == ["work"]:
        work()
    if sys.argv[1:2] == ["room"]:
        room(sys.argv[2])
