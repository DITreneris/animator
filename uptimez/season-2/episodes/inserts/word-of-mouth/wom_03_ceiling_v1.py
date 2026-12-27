"""Shot 7a-7b: the ceiling falls. Gemini's clip 49d (720p, 24 fps, 10 s) cut to 14.9-16.0 s of the film (30 fps, 1080).
Where nothing moves the picture is ours at full size; from the clip come only the slab, the chunks, the dust and Benny's open eyes.
In the clip the back of the slab passes over Vale's face for five frames; he is put back in front of it, out of his hole.
usage: python3 wom_03_ceiling_v1.py <dir with the clip's frames 0001.png...> <out.mp4>"""
import sys, os, subprocess, cv2, numpy as np
FR, OUT = sys.argv[1:3]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import wom_03_board_v1 as B, wom_03_props_v1 as K
W, H = 1080, 1920; S = 1.5; HIT, IN, OUTF = 45, 22, 122
raw = lambda k: cv2.imread("%s/%04d.png" % (FR, k + 1)); up = lambda i: cv2.resize(i, (W, H), interpolation=cv2.INTER_LANCZOS4)
A = B.two("3", 10., "vale", "benny_dazed", phone=1, mic=2)[..., :3].copy(); C = K.shot7b("vale", 0, None)[..., :3].copy(); CW = K.shot7b("vale")[..., :3].copy()      # his hair is black until the PLOP; the clip was made with the wave on
WV = cv2.dilate(np.uint8(cv2.absdiff(C, CW).max(2) > 6) * 255, np.ones((13, 13), np.uint8)); WV[1000:] = 0
r, base = B.room("3", 10.); e = r.copy(); K.cells(r, "vale", B.XV, B.KV, None, base=base); VM = cv2.morphologyEx(np.uint8(cv2.absdiff(r, e)[..., :3].max(2) > 3) * 255, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
QA = np.median([raw(k) for k in range(12, 19)], 0).astype(np.uint8); QC = np.median([raw(k) for k in range(200, 239, 6)], 0).astype(np.uint8)


def over(a, b, m): m = cv2.GaussianBlur(m, (0, 0), 2.)[..., None].astype(np.float32) / 255; return np.uint8(a * (1 - m) + b * m + .5)


def moved(f, q, t=16, fill=False):
    m = np.uint8(cv2.GaussianBlur(cv2.absdiff(f, q), (0, 0), 1.2).max(2) > t) * 255
    if fill: cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); cv2.drawContours(m, [c for c in cs if cv2.contourArea(c) > 9000], -1, 255, -1)     # white slab over the white screen
    return cv2.resize(cv2.dilate(m, np.ones((7, 7), np.uint8)), (W, H))


be = np.zeros((H, W), np.uint8); be[990:1500, 480:] = 255; NB = B.two("3", 10., "vale", None, phone=1, mic=2)[..., :3].copy(); A2 = A      # Benny is ours: the crooked cap, his eyes on the ceiling (the clip had the straight one)
edge = raw(40)[790:910, 400:700]                                                         # the slab's front edge under the second hole: tells how low the slab is
top = cv2.matchTemplate(raw(40), edge, 5); Y40 = cv2.minMaxLoc(top)[3][1]


TVR = np.zeros((H, W), bool); TVR[300:735, 225:855] = True; BNR = np.zeros((H, W), bool); BNR[860:1530, 470:] = True                              # the clip was made with a big 3 on the screen: over the board only the slab itself is taken
def slab_only(m):
    cs, _ = cv2.findContours(cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((41, 41), np.uint8)), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); b = np.zeros_like(m); cv2.drawContours(b, [c for c in cs if cv2.contourArea(c) > 60000], -1, 255, -1); return b


def frame(k):
    f = raw(k)
    if k >= HIT: return over(C, up(f), np.uint8(np.clip(cv2.GaussianBlur(moved(f, QC, 9), (0, 0), 6).astype(int) * 2, 0, 255)) & ~WV & np.uint8(~TVR) * 255)
    mk = moved(f, QA, fill=True); stat = cv2.resize(np.uint8((cv2.absdiff(f, QA).max(2) < 14) & (QA.min(2) < 190)) * 255, (W, H)); mk[cv2.erode(stat, np.ones((5, 5), np.uint8)) > 127] = 0      # what shows through the holes is our room, with our board
    keep = mk.copy(); mk[(TVR | BNR) & (slab_only(mk) == 0)] = 0; g = over(A2, up(f), mk);
    _, s, _, p = cv2.minMaxLoc(cv2.matchTemplate(f, edge, 5))
    if k >= 43: g[BNR] = over(NB, up(f), keep | moved(f, cv2.resize(NB, (720, 1280), interpolation=cv2.INTER_AREA), 26))[BNR]      # his last moment above the slab is the clip's: only the cap
    if s > .6: d = p[1] - Y40; yy = np.arange(H)[:, None]; off = np.uint8((yy < (616 + d) * S) | (yy > (912 + d) * S)) * 255; g = over(g, A, WV & off)      # no scraps of the clip's wave above or below the slab
    if k >= 36 and s > .6:
        dy = p[1] - Y40; hole = np.zeros((H, W), np.uint8); cv2.ellipse(hole, (285, int((698 + dy) * S)), (200, 42), 0, 0, 360, 255, -1); g = over(g, A, hole & WV); x = np.arange(W) / S; rim = 698 + dy + 33 * np.sqrt(np.clip(1 - ((x - 190) / 150) ** 2, 0, 1)); m = VM.copy(); m[np.arange(H)[:, None] > rim[None] * S] = 0; g = over(g, A, m)
    return g


def times():
    n = 14; return [A2] * 0 + [IN + (HIT - IN) * (i / n) ** 1.3 for i in range(n)] + list(np.arange(HIT, OUTF, 1.2))


if __name__ == "__main__":
    T = [int(round(t)) for t in times()]; mem = {k: frame(k) for k in sorted(set(T))}
    seq = [A2] * 12 + [mem[k] if k < 106 else cv2.addWeighted(mem[k], (OUTF - k) / 17., C, 1 - (OUTF - k) / 17., 0) for k in T] + [C] * 20; print(len(seq), "frames, the hit at", 12 + 14)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-", "-i", HERE + "/gemini_clips/49d_ceiling_1.mp4", "-filter_complex", "[1:a]atrim=start=%.3f,asetpts=PTS-STARTPTS,adelay=%d:all=1,apad[a]" % (HIT / 24 - .3, (26 / 30 - .4) * 1000), "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", OUT], stdin=subprocess.PIPE)
    [p.stdin.write(np.ascontiguousarray(i).tobytes()) for i in seq]; p.stdin.close(); p.wait()
