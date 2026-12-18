#!/usr/bin/env python3
"""Render and verify the 39-frame scene 8 insert, review still and size proof."""
from __future__ import annotations

import hashlib
import json
import math
import random
import re
import subprocess
import sys
import wave
from array import array
from functools import lru_cache

from PIL import Image, ImageDraw, ImageFont
import scene08 as shot

OUTPUT = shot.OUT
VIDEO = OUTPUT / "Hoodyz_Secret_S08.mp4"
STILL = OUTPUT / "Hoodyz_Secret_F381.png"
PROOF = OUTPUT / "Hoodyz_Secret_S08_Proof.png"
AUDIO = OUTPUT / "shutter_s08.wav"
RATE = 48000
SPF = RATE // shot.FPS
T0 = (shot.CLICK - shot.IN) * SPF
# Face takes and the shutter. continuity.py flags the frame you land on.
ALLOWED = {370, 372, 375, 381}
# Series rail and Eva's viewfinder. The rail matches chars.topbar. The brackets stay until Tomas moves them.
CHROME = {"series-bar", "pill", "viewfinder"}
TT = dict(top=150, rail=(960, 600, 1480), bottom=1480)
SH = dict(top=120, rail=(890, 1000, 1540), bottom=1540)


def make_sound():
    """One autofocus confirmation, one cloth rustle and one shutter mechanism."""
    rng = random.Random(381)
    samples = []
    slow = fast = mid = room = smoothed = 0.0
    sin, exp, tau = math.sin, math.exp, math.tau
    for i in range(shot.COUNT * SPF):
        n = rng.uniform(-1, 1)
        slow += .044 * (n - slow)
        mid += .21 * (n - mid)
        fast += .61 * (n - fast)
        room += .017 * (n - room)
        value = room * .008
        # A soft brush under the head tilt and scarf entrance.
        u = (i - 2*SPF) / RATE
        if 0 < u < .378:
            env = sin(math.pi*u/.378)**2
            value += .18 * (mid - slow) * env * (.71 + .21*sin(tau*11*u))
        # A short, almost level electronic chirp peaks at focus lock.
        u = (i - 3*SPF) / RATE
        if 0 < u < .068:
            theta = tau * (1510*u + 180*u*u)
            value += .098 * (sin(theta) + .07*sin(2*theta)) * sin(math.pi*u/.068)**2
        # One two-part mechanical stroke. The latch starts on sample 24,000.
        for delay, amp, tone, decay in ((0,.84,.83,.009),(.012,.3,1.25,.004),
                                         (.079,1.0,1.23,.011),(.087,.45,1.05,.006),
                                         (.099,.25,.75,.004)):
            u = (i - T0) / RATE - delay
            if 0 <= u < .25:
                phase = tau * tone * u
                snap = (n-mid)*exp(-u/.0035) + .92*(fast-slow)*exp(-u/decay)
                body = (.26*sin(650*phase) + .2*sin(1028*phase) +
                        .24*sin(1920*phase) + .21*sin(3647*phase)) * exp(-u/(decay*.63))
                thud = .21 * sin(225*phase) * exp(-u/.011)
                value += amp * (.76*snap + body + thud)
        if i >= T0:
            u = (i - T0) / RATE
            # Low spring rasp between the moving curtain and its stop.
            value += (.28*(mid-slow)+.20*(fast-mid))*sin(math.pi*min(u/.085,1))**2
            value += .16*(fast-mid)*exp(-abs(u-.087)/.029)
            value += .02*sin(tau*(3260*u-4290*u*u))*exp(-u/.028)
        smoothed += .66 * (value - smoothed)
        samples.append(math.tanh(2.52*smoothed))
    gain = .525 / max(map(abs,samples))
    pcm = array("h", (round(32767 * x * gain) for x in samples))
    if sys.byteorder == "big":
        pcm.byteswap()
    assert len(pcm)==62400 and T0==24000
    with wave.open(str(AUDIO), "wb") as stream:
        stream.setparams((1,2,RATE,len(pcm),"NONE","PCM"))
        stream.writeframes(pcm.tobytes())


@lru_cache(None)
def font(name,size):
    return ImageFont.truetype(str(shot.REPO / "fonts" / (name+".ttf")), size)


def make_proof():
    navy, yellow, gray, white = "#1c2645", "#ffda26", "#516078", "#ffffff"
    page = Image.new("RGB",(930,1088),"#f6f7fa")
    d = ImageDraw.Draw(page)

    def label(x,y,txt,size,family="Inter-700",ink=navy,align="lm"):
        d.text((x,y),txt,fill=ink,font=font(family,size),anchor=align)

    d.rectangle((0,0,930,105),fill=navy)
    label(35,27,"HOODYZ    /    MY AI DELETED MY SECRET",15,ink=yellow)
    label(34,68,"The second cuddle",42,"LilitaOne-Regular",white)
    label(895,64,"SCENE 08     /     F381",18,ink=white,align="rm")
    centers = (170,465,760)
    for x, name in zip(centers,("Opening with scarf","A    Standard visor","B    Wide visor")):
        if x==centers[2]:
            d.rounded_rectangle((x-135,122,x+135,159),radius=18,fill=yellow)
        label(x,140,name,19,align="mm")
    sources = (OUTPUT/"opening_scarf.png", OUTPUT/"proof_A.png", STILL)
    for w,h,top in ((270,480,172),(160,284,724)):
        if w==160:
            d.line((35,698,895,698),fill="#ccd2dd",width=2)
        for x,path in zip(centers,sources):
            left=x-w//2
            d.rectangle((left-1,top-1,left+w,top+h),outline="#ced5e0")
            with Image.open(path) as src:
                page.paste(src.convert("RGB").resize((w,h),Image.Resampling.LANCZOS),(left,top))
            label(x,top+h+19,f"{w} px",15,ink=gray,align="mm")
    d.rectangle((0,1051,930,1088),fill=navy)
    label(465,1069,"At full size, compare the sleeping faces inside the visor and the scarf at lower left.",
          16,"Inter-400",white,"mm")
    page.save(PROOF)


def _mad(a, b):
    step = 64
    acc = n = 0
    for i in range(0, len(a), step):
        acc += abs(a[i] - b[i])
        n += 1
    return acc / n


def pictures():
    OUTPUT.mkdir(exist_ok=True)
    frames = OUTPUT / "frames"
    frames.mkdir(exist_ok=True)
    hashes = []
    prev = None
    motion = []
    zones = {}
    keys = {shot.IN, shot.SMILE, shot.CLICK}
    for frame in range(shot.IN, shot.END + 1):
        scene = shot.draw(frame, "B")
        scene.flush()
        raw = bytes(scene.get_data())
        hashes.append(hashlib.sha256(raw).hexdigest())
        if prev is not None:
            motion.append((frame, _mad(prev, raw)))
        prev = raw
        if frame in keys:
            zones[frame] = list(shot.ZONES)
        target = frames / f"f{frame:03d}.png"
        scene.write_to_png(str(target))
        if frame == shot.CLICK:
            STILL.write_bytes(target.read_bytes())
    assert len(hashes) == 39
    assert len(set(hashes[:16])) == 16
    assert len(set(hashes[15:])) == 1
    ref = shot.surf()
    shot.first_photo(shot.cairo.Context(ref))
    ref.write_to_png(str(OUTPUT / "opening_scarf.png"))
    shot.draw(shot.CLICK, "A").write_to_png(str(OUTPUT / "proof_A.png"))
    shot.draw(shot.CLICK, "B", graphics=False).write_to_png(str(OUTPUT / "shutter_mute.png"))
    return frames, motion, zones


def continuity(motion):
    approach = [v for f, v in motion if f < shot.CLICK and f not in ALLOWED]
    med = sorted(approach)[len(approach) // 2]
    thr = max(med * 4, 3.0)
    spikes = [(f, v) for f, v in motion if v > thr]
    bad = [(f, round(v, 2)) for f, v in spikes if f not in ALLOWED and f <= shot.CLICK]
    hold = [v for f, v in motion if f > shot.CLICK]
    print(f"continuity  median {med:.2f}  threshold {thr:.2f}")
    print("spikes:", [(f, round(v, 2)) for f, v in spikes])
    assert hold and max(hold) < 0.05, hold
    assert not bad, bad


def _hits(box, z):
    _, x0, y0, x1, y1 = box
    found = []
    if y0 < z["top"]:
        found.append("top")
    x, y_a, y_b = z["rail"]
    if x1 > x and y1 > y_a and y0 < y_b:
        found.append("rail")
    if y1 > z["bottom"]:
        found.append("bottom")
    return found


def zone_sheet(zones):
    misses = []
    for frame, boxes in zones.items():
        for box in boxes:
            name, x0, y0, x1, y1 = box
            outside = x0 < 60 or x1 > 960 or y0 < 210 or y1 > 1600
            apps = []
            for app, z in (("TikTok", TT), ("Shorts", SH)):
                hit = _hits(box, z)
                if hit:
                    apps.append(app + " " + "/".join(hit))
            note = ""
            if outside:
                note += "  outside the text box"
            if apps:
                note += "  " + ", ".join(apps)
            print(f"F{frame} {name}: ({x0:.0f},{y0:.0f})-({x1:.0f},{y1:.0f}){note}")
            if outside and name not in CHROME:
                misses.append(f"F{frame} {name}")
    tw, th = 432, 768
    page = Image.new("RGB", (3 * tw + 32, th + 56), "#e6e8ec")
    pen = ImageDraw.Draw(page)
    pen.text((12, th + 16), "TikTok solid, Shorts thin, viewfinder yellow. F366, F375, F381.", fill="#1c2645")
    for i, frame in enumerate((shot.IN, shot.SMILE, shot.CLICK)):
        with Image.open(OUTPUT / "frames" / f"f{frame:03d}.png") as src:
            im = src.convert("RGB")
        d = ImageDraw.Draw(im)
        for z, color, width in ((TT, "#e61a1a", 8), (SH, "#1a4df0", 4)):
            d.rectangle((0, 0, 1079, z["top"]), outline=color, width=width)
            x, y0, y1 = z["rail"]
            d.rectangle((x, y0, 1079, y1), outline=color, width=width)
            d.rectangle((0, z["bottom"], 1079, 1919), outline=color, width=width)
        for name, x0, y0, x1, y1 in zones[frame]:
            if name == "viewfinder":
                d.rectangle((x0, y0, x1, y1), outline="#ffda26", width=4)
        page.paste(im.resize((tw, th), Image.Resampling.LANCZOS), (12 + i * (tw + 4), 8))
    page.save(OUTPUT / "deadzones.png")
    assert not misses, misses


def encode(frames):
    # All-intra and fixed quantization keep the hold identical after decoding.
    cmd = ["ffmpeg","-v","error","-nostdin","-y","-framerate",str(shot.FPS),
           "-start_number",str(shot.IN),"-i",str(frames/"f%03d.png"),"-i",str(AUDIO),
           "-map","0:v:0","-map","1:a:0","-t",f"{shot.COUNT/shot.FPS:.3f}",
           "-vf","scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
           "-c:v","libx264","-preset","fast","-qp","15","-g","1","-threads","4",
           "-colorspace","bt709","-color_trc","bt709","-color_primaries","bt709",
           "-c:a","aac","-b:a","160k","-ar",str(RATE),"-ac","1","-movflags","+faststart",
           "-metadata","title=Hoodyz | My AI Deleted My Secret | The second cuddle",str(VIDEO)]
    subprocess.run(cmd,check=True)
    meta = json.loads(subprocess.check_output(
        ["ffprobe","-v","error","-show_streams","-of","json",str(VIDEO)]))["streams"]
    v, a = meta
    assert (v["width"], v["height"], v["avg_frame_rate"], int(v["nb_frames"])) == (1080, 1920, "30/1", 39)
    tags = (v.get("color_primaries"), v.get("color_transfer"), v.get("color_space"))
    assert tags == ("bt709", "bt709", "bt709"), tags
    assert a["codec_name"] == "aac" and int(a["sample_rate"]) == RATE
    assert all(abs(float(s["duration"]) - 1.3) < .0001 for s in (v, a))
    checks = subprocess.check_output(
        ["ffmpeg", "-v", "error", "-i", str(VIDEO), "-map", "0:v:0", "-f", "framemd5", "-"], text=True)
    decoded = [row.rsplit(",", 1)[-1].strip() for row in checks.splitlines() if not row.startswith("#")]
    assert len(decoded) == 39 and len(set(decoded[15:])) == 1 and decoded[14] != decoded[15]
    print("Verified 1080x1920, 30 fps, 39 frames, BT.709, 48 kHz AAC and 24 identical decoded frames.")


def true_peak(path):
    probe = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"],
        capture_output=True, text=True)
    peaks = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", probe.stderr + probe.stdout)
    assert peaks, probe.stderr[-400:]
    return float(peaks[-1])


def main():
    OUTPUT.mkdir(exist_ok=True)
    make_sound()
    frames, motion, zones = pictures()
    continuity(motion)
    make_proof()
    zone_sheet(zones)
    encode(frames)
    peak = true_peak(VIDEO)
    assert peak <= -1.0, peak
    print(f"true peak {peak:.2f} dBTP")
    for path in (VIDEO, STILL, PROOF, OUTPUT / "deadzones.png"):
        print(path.name, path.stat().st_size)


if __name__ == "__main__":
    main()
