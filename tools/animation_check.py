#!/usr/bin/env python3
"""Every frame of a finished vertical film (mp4), one report. It runs the repo's own gates as they are on origin/main and adds what they do not look at.

  python3 animation_check.py FILM.mp4 --repo ANIMATOR_DIR [--cuts cuts.json] [--loop] [--hold NAME ...] [--voice t0,t1,x,y,w,h ...] [--set-text WORD ...] [--ocr-every 1] [--out DIR]
  python3 animation_check.py --self-test                       planted faults must be caught, a clean film must pass

--cuts      [[name, start s, end s], ...], the film's real shots. Without it a one-frame jump can only be LOOK (a cut or a snap?), never FAIL.
--set-text  words painted on the set or the show's own header, approved to stand where they stand (told in the report, never hidden).

F1 file      1080x1920, 30 (or 24) fps, BT.709 tags, loudness -14..-16 LUFS, peak <= -1 dB
F2 jumps     every frame against the one before: a flash of one frame FAILS; a jump that is no declared cut FAILS
F3 zones     every word on every frame (read by OCR) against the one area that is free on TikTok and on YouTube Shorts: a caption or a
             bubble in it FAILS, a sign on the set is LOOK
F4 reading   each caption stays long enough to be read
M1-M4        tools/motion_gate.py of origin/main (stillness, silence, mouths, acting shot by shot, and since 30 Dec M5: a figure bent by code)
L1-L6        tools/loop_gate.py of origin/main, with --loop
Not looked at by any code here, so always listed as LOOK: hands and arms, bubble tails, faces and props under the app's buttons, continuity of props. The pictures for that are written to --out.
Exit 1 on any FAIL. PASS / FAIL / LOOK / NOT RUN; NOT RUN is never a pass. Needs ffmpeg, numpy, opencv, tesseract."""
import argparse, json, os, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
import cv2, numpy as np

# 1080x1920. The series' own numbers (animator uptimez/src/speech_gate.py SAFE, RAIL; uptimez/CLAUDE.md G3): one area, the stricter of TikTok and Shorts on each side. Read from the repo when it is given.
ZONE = dict(left=36, top=192, right=1044, low=1440, rail=(940, 760, 1720))
ROWS = []


def say(gate, state, text): ROWS.append((gate, state, text)); print("%-11s %-8s %s" % (gate, state, text), flush=True)
def run(cmd, **k): return subprocess.run(cmd, capture_output=True, text=True, **k)


def zone_from(repo):
    z = dict(ZONE)
    try:
        g = lambda p: run(["git", "-C", repo, "show", "origin/main:" + p]).stdout
        s = g("uptimez/src/speech_gate.py"); q = lambda n: [2 * int(v) for v in re.search(n + r" = \(([^)]*)\)", s).group(1).split(",")]
        a, r = q("SAFE"), q("RAIL"); low = 2 * int(re.search(r"dead zones \(y > (\d+)", g("uptimez/CLAUDE.md")).group(1)); z = dict(left=a[0], top=a[1], right=a[2], low=low, rail=(r[0], r[1], r[3])); return z, "read from the repo"
    except Exception: return z, "the copy in this script (the repo's could not be read)"


def in_zone(b, z):
    x0, y0, x1, y1 = b; r = []
    if y0 < z["top"]: r.append("under the app's top bar")
    if y1 > z["low"]: r.append("under the app's caption")
    if x1 > z["rail"][0] and y1 > z["rail"][1] and y0 < z["rail"][2]: r.append("under the buttons")
    if x0 < z["left"] or x1 > z["right"]: r.append("too near the side")
    return r


def grays(path, w=270, h=480):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", "scale=%d:%d:flags=area,format=gray" % (w, h), "-fps_mode", "passthrough", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.float32)


def f1(path):
    s = json.loads(run(["ffprobe", "-v", "error", "-show_streams", "-of", "json", path]).stdout)["streams"]; v = [q for q in s if q["codec_type"] == "video"][0]; n, d = map(int, v["r_frame_rate"].split("/")); fps = n / d; bad = []
    if (v["width"], v["height"]) != (1080, 1920): bad.append("size %dx%d" % (v["width"], v["height"]))
    if round(fps, 2) not in (24, 30): bad.append("%.2f fps" % fps)
    if v.get("color_space") != "bt709": bad.append("no BT.709 tag (%s): colours shift in some players" % v.get("color_space"))
    if any(q["codec_type"] == "audio" for q in s):
        e = run(["ffmpeg", "-nostats", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr; t = e[e.rfind("Summary"):]; I = float(re.search(r"I:\s+(-?[\d.]+)", t).group(1)); P = float(re.search(r"Peak:\s+(-?[\d.]+|-inf)", t).group(1))
        if not -16.5 <= I <= -13.5: bad.append("loudness %.1f LUFS (-14 to -16)" % I)
        if P > -1: bad.append("peak %.1f dB (-1 at most)" % P)
        snd = "%.1f LUFS, peak %.1f dB" % (I, P)
    else: snd = "no sound track"; bad.append(snd)
    say("F1 file", "FAIL" if bad else "PASS", "; ".join(bad) or "%dx%d, %g fps, %s" % (v["width"], v["height"], fps, snd)); return fps


def f2(g, fps, cuts):
    """returns the frames to look at"""
    d = np.r_[0, np.abs(np.diff(g, axis=0)).mean((1, 2))]; n = len(g); th = max(4 * float(np.median(d[1:])), 3.); hot = d > th; look = []; flash = []; snap = []; known = []; skip = set()
    at = [int(round(c[1] * fps)) for c in cuts] if cuts else []; is_cut = lambda i: any(abs(i - a) <= 1 for a in at)
    for i in range(1, n - 1):
        if hot[i] and hot[i + 1] and np.abs(g[i + 1] - g[i - 1]).mean() < .35 * min(d[i], d[i + 1]): flash.append(i); skip |= {i, i + 1}
    for i in range(1, n):
        if not hot[i] or i in skip: continue
        if is_cut(i): known.append(i); continue
        around = max([d[j] for j in (i - 2, i - 1, i + 1, i + 2) if 0 < j < n and not is_cut(j)] or [0])
        if around < .5 * d[i]: snap.append(i)                                    # alone: nothing led to it. A fast camera move or a fall is hot for several frames in a row
    T = lambda L: ", ".join("%.2f s" % (i / fps) for i in L[:12]) + (" and %d more" % (len(L) - 12) if len(L) > 12 else "")
    if flash: say("F2 jumps", "FAIL", "one-frame flash at " + T(flash))
    if cuts and (snap or not flash): say("F2 jumps", "FAIL" if snap else "PASS", ("the picture jumps with no cut declared at " + T(snap)) if snap else "%d frames, %d cuts, no other jump" % (n, len(known)))
    elif snap: say("F2 jumps", "LOOK", "no --cuts: %d jumps, a cut or a snap each: %s" % (len(snap), T(snap)))
    elif not flash: say("F2 jumps", "PASS", "%d frames, no jump" % n)
    return flash, snap, known


def cards(f):
    """caption cards and speech bubbles: light, flat, boxy areas with something dark inside, as x0, y0, x1, y1"""
    m = (f.min(2) > 200).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)); n, l, st, _ = cv2.connectedComponentsWithStats(m); o = []
    for k in range(1, n):
        x, y, w, h, a = st[k]
        if not (110 < w < 1060 and 44 < h < 620) or a < .42 * w * h: continue
        q = f[y:y + h, x:x + w].min(2); dark = (q < 110).mean()
        if .02 < dark < .5: o.append((x, y, x + w, y + h))
    return o


def read_words(path, every, tmp):
    """[[(text, box), ...] per frame]: the cards one by one (box = the whole card), and the bare picture for signs and titles (box = the letters)"""
    subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", "select=not(mod(n\\,%d)),scale=1080:1920" % every, "-fps_mode", "passthrough", "-q:v", "3", tmp + "/o_%05d.jpg"], check=True); L = sorted(q for q in os.listdir(tmp) if q.startswith("o_")); seen = {}; alnum = lambda t: re.sub(r"[^A-Za-z0-9]", "", t)
    def ocr(img, psm):
        r = subprocess.run(["tesseract", "-", "-", "--psm", str(psm), "-l", "eng", "tsv"], input=cv2.imencode(".png", img)[1].tobytes(), capture_output=True, env=dict(os.environ, OMP_THREAD_LIMIT="1")).stdout.decode(errors="ignore").splitlines()[1:]; W = {}
        for q in r:
            c = q.split("\t")
            if len(c) < 12 or float(c[10]) < 60 or not alnum(c[11]): continue
            x, y, w, h = map(int, c[6:10]); W.setdefault(tuple(c[2:5]), []).append((x, y, x + w, y + h, c[11]))
        return [(" ".join(q[4] for q in v), (min(q[0] for q in v), min(q[1] for q in v), max(q[2] for q in v), max(q[3] for q in v))) for v in W.values()]
    def one(p):
        f = cv2.imread(os.path.join(tmp, p)); o = []
        for b in cards(f):
            x0, y0, x1, y1 = b; c = f[y0:y1, x0:x1]; h = (b[2] - b[0]) // 6, (b[3] - b[1]) // 6, (cv2.resize(c.min(2), (48, 16), interpolation=cv2.INTER_AREA) > 150).tobytes()
            if h not in seen: seen[h] = " ".join(t for t, _ in ocr(cv2.copyMakeBorder(c.min(2), 20, 20, 20, 20, cv2.BORDER_REPLICATE), 6))
            if sum(len(alnum(w)) >= 3 for w in seen[h].split()) or (len(alnum(seen[h])) >= 2 and seen[h].isupper()): o.append((seen[h], b, True))
        inside = lambda q: any(q[0] >= b[0] - 12 and q[1] >= b[1] - 12 and q[2] <= b[2] + 12 and q[3] <= b[3] + 12 for _, b, _ in o)
        half = cv2.resize(f, (540, 960), interpolation=cv2.INTER_AREA); hit = lambda b: any(min(b[2], q[2]) - max(b[0], q[0]) > 0 and min(b[3], q[3]) - max(b[1], q[1]) > 0 for _, q, _ in o)
        for img in (half, np.uint8(half.min(2) < 205) * 255):                                                    # as it is, and only its white letters (a white sign on a red band)
            new = [(t, tuple(2 * v for v in b)) for t, b in ocr(img, 11)]; o += [(t, b, False) for t, b in new if any(len(alnum(w)) >= 4 for w in t.split()) and not inside(b) and not hit(b)]
        return o
    with ThreadPoolExecutor(os.cpu_count() or 2) as ex: return list(ex.map(one, L))


def f3(path, fps, every, z, src, allowed):
    if run(["which", "tesseract"]).returncode: say("F3 zones", "NOT RUN", "tesseract is missing"); say("F4 reading", "NOT RUN", "no text was read"); return []
    with tempfile.TemporaryDirectory() as tmp: R = read_words(path, every, tmp)
    T = {}
    for k, row in enumerate(R):
        for s, b, card in row:
            key = re.sub(r"[^a-z0-9]", "", s.lower()); near = [q for q in T if q == key or (len(key) > 5 and len(q) > 5 and (key in q or q in key))]; e = T.setdefault(near[0] if near else key, dict(s=s, f=[], w=[], card=False)); e["f"].append(k); e["card"] |= card
            if len(s) > len(e["s"]): e["s"] = s
            f = in_zone(b, z)
            if f: e["w"].append((k, b, f))
    keep = {k: e for k, e in T.items() if len(set(e["f"])) * every >= .2 * fps}; bad, told, signs, worst = [], [], [], []
    free = lambda k: any(re.sub(r"[^a-z0-9]", "", a.lower()) in k for a in allowed); home = [b for k, e in keep.items() if free(k) for _, b, _ in e["w"][:400:20]]
    same = lambda b: any(min(b[2], q[2]) - max(b[0], q[0]) > .5 * (b[2] - b[0]) and min(b[3], q[3]) - max(b[1], q[1]) > .4 * (b[3] - b[1]) for q in home)                  # the reader's other spelling of the same allowed words
    for k, e in keep.items():
        if len(e["w"]) * every < 3: continue
        i, b, f = max(e["w"], key=lambda q: len(q[2])); ok = free(k) or same(b); line = '"%s" at %.2f s, x %d-%d y %d-%d: %s (%d frames)' % (e["s"], i * every / fps, b[0], b[2], b[1], b[3], ", ".join(f), len(e["w"]) * every); (told if ok else bad if e["card"] else signs).append(line); worst.append((i * every, b, ok))
    if not keep: say("F3 zones", "NOT RUN", "no text was read on %d frames: look at zones.jpg" % len(R)); say("F4 reading", "NOT RUN", "no text was read"); return []
    say("F3 zones", "FAIL" if bad else "PASS", ("; ".join(bad)) if bad else "%d texts on %d frames read, all free on TikTok and on Shorts (limits %s)" % (len(keep), len(R), src))
    if signs: say("F3 zones", "LOOK", "a sign or a title, no card or bubble; does the story need it read? " + "; ".join(signs))
    if told: say("F3 zones", "LOOK", "allowed by --set-text: " + "; ".join(told))
    full.append("### Texts read\n" + "\n".join('- "%s" %.2f-%.2f s' % (e["s"], min(e["f"]) * every / fps, (max(e["f"]) + 1) * every / fps) for e in keep.values())); short = []
    for k, e in keep.items():
        if free(k) or (e["w"] and same(e["w"][0][1])): continue
        fr = sorted(set(e["f"])); runs = np.split(np.array(fr), np.nonzero(np.diff(fr) > max(3, .4 * fps / every))[0] + 1); need = max(.7, .3 + .22 * len(e["s"].split()))
        short += ['"%s" %.2f s at %.2f s (%.1f s needed)' % (e["s"], (r[-1] - r[0] + 1) * every / fps, r[0] * every / fps, need) for r in runs if len(r) * every > .2 * fps and (r[-1] - r[0] + 1) * every / fps < .8 * need]
    say("F4 reading", "LOOK" if short else "PASS", "; ".join(short[:8]) if short else "every text stays long enough"); return worst


def repo_gate(repo, name, args, tag):
    if not repo: say(tag, "NOT RUN", "no --repo"); return
    run(["git", "-C", repo, "fetch", "-q", "origin", "main"]); s = run(["git", "-C", repo, "show", "origin/main:tools/%s.py" % name])
    if s.returncode: say(tag, "NOT RUN", "tools/%s.py is not on origin/main" % name); return
    with tempfile.TemporaryDirectory() as t:
        p = t + "/%s.py" % name; open(p, "w").write(s.stdout); r = run([sys.executable, p] + args); out = (r.stdout + ("" if r.returncode in (0, 1) and r.stdout.strip() else r.stderr[-900:])).strip()
    print(out); full.append("### %s (origin/main)\n```\n%s\n```" % (name, out)); F = [l.strip() for l in out.splitlines() if re.search(r"\bFAIL\b", l)]; say(tag, "NOT RUN" if "Traceback" in r.stderr else "FAIL" if r.returncode else "PASS", " | ".join(re.sub(r"\s+", " ", l) for l in F[:6]) if r.returncode else "all passed" + ("; mouths NOT RUN (no --voice)" if name == "motion_gate" and "--voice" not in args else ""))


full = []
def even(h): t = [float(v) for v in h.split(",")]; return ",".join(["%g" % t[0], "%g" % t[1]] + ["%d" % (2 * (int(v) // 2)) for v in t[2:]])     # an odd box is cropped by ffmpeg to an even one and motion_gate stops half way


def sheets(path, out, fps, n, marks, z, worst):
    """zones.jpg (4 a second under the app's areas), jumps.jpg (before | after), frames_NN.jpg (every single frame)"""
    os.makedirs(out, exist_ok=True); [os.remove(os.path.join(out, q)) for q in os.listdir(out) if re.match(r"(zones|jumps|frames_\d+)\.jpg", q)]; c = cv2.VideoCapture(path); small, big, i = [], {}, 0; want = {j for m in marks for j in (m - 1, m)} | {w[0] for w in worst}; step = max(1, int(round(fps / 4))); Z = []
    while True:
        ok, f = c.read()
        if not ok: break
        if f.shape[:2] != (1920, 1080): f = cv2.resize(f, (1080, 1920))
        q = cv2.resize(f, (135, 240), interpolation=cv2.INTER_AREA); cv2.putText(q, "%d" % i, (3, 12), 0, .38, (0, 0, 0), 3); cv2.putText(q, "%d" % i, (3, 12), 0, .38, (255, 255, 255), 1); small.append(q)
        if i in want: big[i] = cv2.resize(f, (405, 720), interpolation=cv2.INTER_AREA)
        if i % step == 0 or i in {w[0] for w in worst}:
            o = f.copy(); x, a, b = z["rail"]
            for p, r in (((0, 0), (1080, z["top"])), ((0, z["low"]), (1080, 1920)), ((x, a), (1080, b))): cv2.rectangle(o, p, r, (0, 0, 0), -1)
            f = cv2.addWeighted(f, .4, o, .6, 0); [cv2.rectangle(f, (w[1][0] - 8, w[1][1] - 8), (w[1][2] + 8, w[1][3] + 8), (0, 255, 255), 8) for w in worst if w[0] == i]; q = cv2.resize(f, (216, 384), interpolation=cv2.INTER_AREA); cv2.putText(q, "%.2f" % (i / fps), (4, 16), 0, .5, (255, 255, 255), 2); Z.append(q)
        i += 1
    def grid(L, cols): L = L + [L[0] * 0] * (-len(L) % cols); return np.vstack([np.hstack(L[k:k + cols]) for k in range(0, len(L), cols)])
    if Z: cv2.imwrite(out + "/zones.jpg", grid(Z, 12))
    P = [np.hstack([big[m - 1], big[m]]) for m in marks if m in big and m - 1 in big]
    for m, p in zip([m for m in marks if m in big and m - 1 in big], P): cv2.putText(p, "%.2f s: before | after" % (m / fps), (8, 26), 0, .8, (0, 0, 0), 5); cv2.putText(p, "%.2f s: before | after" % (m / fps), (8, 26), 0, .8, (255, 255, 255), 2)
    if P: cv2.imwrite(out + "/jumps.jpg", grid(P[:12], 3))
    for k in range(0, len(small), 128): cv2.imwrite(out + "/frames_%02d.jpg" % (k // 128 + 1), grid(small[k:k + 128], 16))


def audit(a):
    del ROWS[:], full[:]; cuts = json.load(open(a.cuts)) if a.cuts else None; z, src = zone_from(a.repo) if a.repo else (dict(ZONE), "the copy in this script")
    fps = f1(a.film); g = grays(a.film); flash, snap, known = f2(g, fps, cuts); worst = f3(a.film, fps, a.ocr_every, z, src, a.set_text)
    if not a.no_repo_gates:
        x = ["--cuts", os.path.abspath(a.cuts)] if a.cuts else []
        repo_gate(a.repo, "motion_gate", [os.path.abspath(a.film)] + x + [v for h in a.hold for v in ("--hold", h)] + [v for h in a.voice for v in ("--voice", even(h))], "M1-M4")
        if a.loop: repo_gate(a.repo, "loop_gate", [os.path.abspath(a.film)], "L1-L6")
    sheets(a.film, a.out, fps, len(g), sorted(set(flash + snap + known)), z, worst)
    say("eyes", "LOOK", "hands and arms, bubble tails, faces and props under the buttons, props across cuts: frames_*.jpg, zones.jpg, jumps.jpg in " + a.out)
    bad = [r for r in ROWS if r[1] == "FAIL"]; verdict = "FAIL: %d" % len(bad) if bad else "NO FAIL (the LOOK and NOT RUN lines are still open)"; print("ANIMATION CHECK:", verdict)
    open(a.out + "/report.md", "w").write("# %s\n\n**%s**\n\n| Gate | Result | What |\n|---|---|---|\n%s\n\n%s\n" % (os.path.basename(a.film), verdict, "\n".join("| %s | %s | %s |" % (p, q, t.replace("|", "/")) for p, q, t in ROWS), "\n\n".join(full))); return bool(bad)


def self_test():
    T = tempfile.mkdtemp(); ok = True
    def film(name, fault):
        p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-", "-f", "lavfi", "-i", "sine=300:r=48000", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-af", "volume=6.8dB" if fault != "quiet" else "volume=-14dB", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-shortest", "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-c:a", "aac", T + name], stdin=subprocess.PIPE)
        for i in range(90):
            f = np.full((1920, 1080, 3), (150, 120, 90) if i < 45 else (60, 130, 170), np.uint8); x = 200 + 4 * i + (300 if fault == "snap" and i >= 70 else 0); cv2.rectangle(f, (x, 700), (x + 260, 1200), (40, 40, 160), -1); cv2.circle(f, (x + 130, 560), 130, (170, 200, 240), -1)
            if fault == "flash" and i == 20: f[:] = 255
            y = 1395 if fault != "low" else 1560; xx = 260 if fault != "rail" else 560
            if fault == "rail": y = 1100
            cv2.rectangle(f, (xx - 20, y - 60), (xx + 500, y + 24), (225, 240, 250), -1); cv2.putText(f, "Take her out", (xx, y), cv2.FONT_HERSHEY_DUPLEX, 2.2, (20, 20, 20), 5, cv2.LINE_AA); p.stdin.write(f.tobytes())
        p.stdin.close(); p.wait(); return T + name
    json.dump([["a", 0, 1.5], ["b", 1.5, 3.]], open(T + "/cuts.json", "w"))
    for fault, gate in ((None, None), ("flash", "F2 jumps"), ("snap", "F2 jumps"), ("low", "F3 zones"), ("rail", "F3 zones"), ("quiet", "F1 file")):
        print("\n--- planted:", fault); a = argparse.Namespace(film=film("/%s.mp4" % fault, fault), repo=None, cuts=T + "/cuts.json", loop=False, hold=[], voice=[], set_text=[], ocr_every=3, out=T + "/o", no_repo_gates=True); audit(a); F = {r[0] for r in ROWS if r[1] == "FAIL"}; good = F == ({gate} if gate else set()); ok &= good; print("=>", "caught" if good and gate else "clean film passes" if good else "SELF-TEST FAILED, failing gates: %s" % F)
    print("\nSELF-TEST:", "PASS" if ok else "FAIL"); return 0 if ok else 1


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("film", nargs="?"); p.add_argument("--repo"); p.add_argument("--cuts"); p.add_argument("--loop", action="store_true"); p.add_argument("--hold", action="append", default=[]); p.add_argument("--voice", action="append", default=[]); p.add_argument("--set-text", nargs="*", default=[]); p.add_argument("--ocr-every", type=int, default=1); p.add_argument("--out", default="animation_check"); p.add_argument("--no-repo-gates", action="store_true"); p.add_argument("--self-test", action="store_true"); a = p.parse_args()
    if a.self_test: sys.exit(self_test())
    if not a.film: p.error("a film is needed")
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if not a.repo and os.path.exists(here + "/tools/motion_gate.py"): a.repo = here                 # run from the repo itself
    sys.exit(1 if audit(a) else 0)
