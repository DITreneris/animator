"""E01 Breaking, stage 7 start: the whole film laid in at film rate with the voices (animatic v1, 42.3 s).
Shots and times are e01_scenes.SHOTS; the four hard moments are e01_motion's; the rest are Runway takes at their own
rate (P5, E17 in the studio screen, P5 on the hall TV) and the stage 3 stills. Not in yet: mouths, Don's wave in code,
breathing and blinks, sound effects, the news bed and music (stage 8).
  python3 e01_cut.py  -> /home/claude/out/e01_cut_v1.mp4 (+ e01_cut_v1_8fps.png)
"""
import os
import sys
import numpy as np
import cv2

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import e01_motion as M
B = M.B
import e01_scenes as S

V = "v13"                                  # v4 pan, keys, lines; v5 the ending re-cut (R7/R8), bubbles; v7 going live (A), Don pops in
OUT = "/home/claude/out"


def build():
    p5 = M.p_frames(B.P5)
    cap = cv2.VideoCapture(B.E17)
    k3, k5 = cv2.imread(B.KEY3), cv2.imread(B.KEY5)
    hall, smirk = cv2.imread(B.HALL), cv2.imread(B.HALL_SMIRK)
    k3m = B.card(B.studio(k3, "missing"), "PAM · OFFICE MANAGER", 48, 1228, 28)   # the name tag sits on the caption (one place)
    k3m_bare = B.studio(k3, "missing")
    hall4 = cv2.warpAffine(B.on_tv(smirk, B.HALL_TV, B.broadcast(k3)), np.float32([[1, 0, 0], [0, 1, -130]]),
                           (1080, 1920), borderMode=cv2.BORDER_REPLICATE)
    obit = B.obit_card()
    o_open = B.on_tv(M.office("open", False), B.OFFICE_TV, obit)
    o_stand_up = B.on_tv(M.office("stand", True), B.OFFICE_TV, obit)
    pl = B.on_tv(M.plate(), B.OFFICE_TV, obit)
    close = B.push(o_open, (0, 576, 756, 1920))
    seven_b = M.father_turn(o_stand_up, 1.0, pl)
    f_reveal, f_remote, f_crop, f_seam = M.reveal(False), M.remote(False), M.crop(False), M.seam(False)

    def p5_at(t):
        return p5[min(int(t * M.FPS), len(p5) - 1)]

    def e17_at(t):                                   # E17 talkboard 45.6-48.5 s, x1.26, no bubble (stage 3 lock)
        cap.set(cv2.CAP_PROP_POS_MSEC, (45.6 + (t - 3.3) * 1.26) * 1000)
        ok, f = cap.read()
        return f[250:567]

    import e01_lips
    lips = e01_lips.Lips()

    def zoom(img, sc, cx, cy):
        """a camera push about (cx, cy), the frame filled (sc >= 1)."""
        Mz = np.float32([[sc, 0, cx * (1 - sc)], [0, sc, cy * (1 - sc)]])
        return cv2.warpAffine(img, Mz, (1080, 1920), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)

    import e01_bubbles
    bub = e01_bubbles.Bubbles(lips)

    def zp(t):
        """the camera push at story time t: (scale, cx, cy) or None."""
        u = lambda a, b: min(max((t - a) / (b - a), 0.0), 1.0)
        if 9.3 <= t < 11.8:                          # 4a: the hall pushes in on Sofía's smirk
            return (1.0 + 0.10 * M.ease(u(9.3, 11.8)), 486, 1200)
        if 15.7 <= t < 18.3:                         # 6a: Don points, Father turns: a slow push on the two and the TV
            return (1.0 + 0.12 * u(15.7, 18.3), 1080, 760)   # 21 Dec: pivot right, Father clear of the rail for `below`
        if 18.3 <= t < 21.2:                         # 7a: on Don and the nameplate (linear: an eased end read as a hold)
            return (1.0 + 0.20 * u(18.3, 21.2), 400, 640)
        if 21.2 <= t < 23.8:                         # 7b: toward Don and Father's look
            return (1.0 + 0.08 * M.ease(u(21.2, 23.8)), 540, 1000)
        return None

    def f(t):
        img = lips.apply(f0(t), t)                   # the mouths go on before any camera move
        z = zp(t)
        if z:
            img = zoom(img, *z)
        return bub.apply(img, t, z)                  # the bubbles after it: their faces are carried through it

    def f0(t):
        if t < 2.5:
            return B.studio(p5_at(t))
        if t < 3.3:
            return B.on_tv(hall, B.HALL_TV, B.broadcast(p5_at(t)))
        if t < 5.6:
            return B.studio(k3, "breaking", picture=e17_at(t))
        if t < 9.3:
            return k3m if t >= 7.6 else k3m_bare        # the strap comes in as Pam answers
        if t < 11.8:                                 # 4a lifted 130 px (21 Dec, row `below`): Sofía's line fits under her chin
            return hall4                                 # above the dead zone, the TV still whole
        if t < 18.3:
            return f_reveal(t)
        if t < 21.2:
            return close
        if t < 23.8:
            return seven_b
        if t < 30.8:
            return f_remote(t)
        return f_crop(t) if t < 38.75 else f_seam(t)

    import subprocess
    import e01_establish as EST
    est = EST.smoke_layer()
    hq = EST.pan(1.0, est)[150:758]                      # the smoking HQ, 16:9, on the studio wall screen
    live_base = B.studio(k3, "live", picture=hq)
    vis = {l["id"]: (e01_lips.visemes(dict(l, start=l["rel"])),
                     e01_lips.loudness(os.path.join(HERE, "voices", l["id"] + ".wav")))
           for i in S.INSERTS for l in i.get("lines", [])}

    def going_live(ins, r):
        """the studio insert (Tomas 21 Dec "A"): Ruby, "We're going live to UptimeZ HQ!", a slow push on her."""
        img = live_base
        for l in ins["lines"]:
            for a, b, code in vis[l["id"]][0]:
                if a <= r < b and code:
                    e = vis[l["id"]][1]
                    j = int((r + e01_lips.LEAD - l["rel"]) * M.FPS)
                    loud = float(e[j]) if 0 <= j < len(e) else 0.0
                    img = e01_lips.draw(img, lips.m["ruby_k3"], e01_lips.IDENT, code, jaw=0.74 + 0.52 * loud)
                    break
        img = zoom(img, 1.0 + 0.07 * M.ease(r / ins["len"]), 270, 800)
        for l in ins["lines"]:
            if l["rel"] <= r < l["rel"] + l["len"] + 1 / 15:
                img = e01_bubbles.strap(img, e01_bubbles.phrase(l["text"], l["rel"], l["rel"] + l["len"], r + 1 / 30), None)
        return img

    def film(tf):
        kind, a, r = S.seg(tf)
        if kind == "story":
            return f(a)
        if a["at"] == 2.5:
            return EST.pan(r / a["len"], est)
        if a.get("kind") == "hold":                  # the empty call held: a slow breath of the frame, back to 1.0
            return zoom(f(a["at"]), 1.0 + 0.02 * np.sin(np.pi * r / a["len"]), 540, 1360)
        return going_live(a, r)

    ft = S.ft
    n = int(round(S.T["film_length_s"] * M.FPS))
    raw = f"{OUT}/e01_cut_{V}_v.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920",
                          "-r", str(M.FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                          "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace",
                          "bt709", raw], stdin=subprocess.PIPE)
    strip = []
    for i in range(n):                               # streamed: 1269 frames at 1080 do not fit in memory
        img = film(i / M.FPS)
        p.stdin.write(img.tobytes())
        if i % 3 == 0:
            s_ = cv2.resize(img, (120, 213), interpolation=cv2.INTER_AREA)
            cv2.putText(s_, f"{i / M.FPS:.1f}", (3, 12), 0, 0.35, (255, 255, 255), 1)
            strip.append(s_)
    p.stdin.close(); p.wait()
    for lid, fl in bub.faults.items():
        print("bubble", lid, "OK" if not fl else fl)
    ins, filt = [], []
    placed = [(l["id"], ft(l["start"])) for l in S.T["lines"]] + \
             [(l["id"], ft(i["at"]) - i["len"] + l["rel"]) for i in S.INSERTS for l in i.get("lines", [])]
    for k, (lid, st) in enumerate(placed):
        ins += ["-i", f"{M.VOICES}/{lid}.wav"]
        d = int(st * 1000)
        filt.append(f"[{k + 1}:a]adelay={d}|{d}[a{k}]")
    mix = "".join(f"[a{k}]" for k in range(len(placed)))
    fc = ";".join(filt) + f";{mix}amix=inputs={len(placed)}:normalize=0,apad,atrim=0:{n / M.FPS:.3f}[a]"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw] + ins + ["-filter_complex", fc, "-map", "0:v",
                    "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", f"{OUT}/e01_cut_{V}.mp4"], check=True)
    os.remove(raw)
    while len(strip) % 20:
        strip.append(np.zeros_like(strip[0]))
    cv2.imwrite(f"{OUT}/e01_cut_{V}_10fps.png", np.vstack([np.hstack(strip[i:i + 20]) for i in range(0, len(strip), 20)]))


if __name__ == "__main__":
    build()
    print("done", V)
