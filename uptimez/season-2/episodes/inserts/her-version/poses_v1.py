"""Tomas's Gemini sheets of 28 Dec, cut for the living room: Ruby with her wine (three bodies, any face on any body) and Mr. Vale (hush, remote, glance, foam finger).
Faces travel, bodies do not: every face is laid on the clean bodies of sheet 1, so her clothes and the glass never jump."""
import os, cv2, numpy as np
from functools import lru_cache
G = os.path.dirname(os.path.abspath(__file__)) + "/gemini/"; EL = lambda k: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k)); U = 1932.                    # numbers below are read off a 1932-wide sheet
SHEET = {"d": "ruby_1_drink", "s": "ruby_2_story", "a": "ruby_3_faces", "b": "ruby_4_faces", "c": "ruby_5_faces", "e": "ruby_6_faces"}
FACE = {"calm": "d0", "sip": "d1", "shut": "d2", "cool": "d3", "speak": "s0", "hushed": "s1", "honest": "s2", "smile": "s3", "shock": "a0", "disgust": "a1", "sad": "a2", "smirk": "a3", "angry": "b0", "aside": "b1", "surprise": "b2", "tired": "b3", "worried": "c0", "cross": "c1", "sly": "c2", "guilty": "c3", "bored": "e0", "cry": "e1", "cold": "e2", "scared": "e3"}
@lru_cache(None)
def sheet(n): a = cv2.imread(G + n + ".jpg"); return cv2.resize(a, (1932, 1932), interpolation=cv2.INTER_AREA if a.shape[0] > 1932 else cv2.INTER_CUBIC)
@lru_cache(None)
def frames(n):
    """the four cells, found by their thin dark borders"""
    a = sheet(n); d = (a.max(2) < 120); r = []
    for v in (d.mean(1), d.mean(0)):
        on = np.where(v > .85)[0]; g = np.split(on, np.where(np.diff(on) > 3)[0] + 1); r.append([(x[0], x[-1]) for x in g if len(x)])
    ys, xs = r; pair = lambda L: ((L[0][1], L[1][0]), (L[-2][1], L[-1][0])); return [(y0 + 2, y1 - 1, x0 + 2, x1 - 1) for y0, y1 in pair(ys) for x0, x1 in pair(xs)]
@lru_cache(None)
def cell(key): y0, y1, x0, x1 = frames(SHEET[key[0]])[int(key[1])]; return sheet(SHEET[key[0]])[y0:y1, x0:x1].copy()
def cut(a, holes=700, tol=16):
    """alpha: the light grey studio reached from the edges, and its closed pockets"""
    h, w = a.shape[:2]; i = a.astype(int); g = ((i.max(2) - i.min(2) < 9) & (i.min(2) > 200) & (i.max(2) < 236)).astype(np.uint8); k, L, S, _ = cv2.connectedComponentsWithStats(g, connectivity=4); bg = np.zeros((h, w), np.uint8)
    for q in range(1, k):
        x, y, ww, hh, n = S[q]
        if n > holes or (n > 60 and (x == 0 or y == 0 or x + ww == w)): bg[L == q] = 1
    m = 1 - cv2.dilate(bg, EL(5)); k, L, S, _ = cv2.connectedComponentsWithStats(m); m = (L == 1 + S[1:, 4].argmax()).astype(np.float32); return cv2.GaussianBlur(m, (0, 0), .9)
def mark(a):
    """where her earring's big bead is: the same point on every head"""
    b, g, r = [a[..., q].astype(int) for q in range(3)]; m = ((r > 215) & (g > 145) & (g < 195) & (b < 60)).astype(np.uint8); m[:, :450] = 0; m[620:] = 0; k, L, S, C = cv2.connectedComponentsWithStats(cv2.morphologyEx(m, cv2.MORPH_OPEN, EL(5))); q = 1 + np.argsort(-S[1:, 4])[:2]; c = C[q[np.argmin(C[q, 1])]]; return c, C[q[np.argmax(C[q, 1])]]
@lru_cache(None)
def ruby(body, face):
    """body: chest, sip, up. Returns (bgr, alpha); the cell's foot is her waist"""
    k = {"chest": "d0", "sip": "d1", "up": "d3"}[body]; a = cell(k).copy(); al = cut(a)
    if body != "sip" and FACE[face] != k:
        f = cell(FACE[face]); (e0, e1), (f0, f1) = mark(a), mark(f); s = np.hypot(*(e1 - e0)) / np.hypot(*(f1 - f0)); s = s if abs(s - 1) < .08 else 1.; T = np.float32([[s, 0, e0[0] - s * f0[0]], [0, s, e0[1] - s * f0[1]]]); f = cv2.warpAffine(f, T, (a.shape[1], a.shape[0]), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        cx, cy = e0[0] - 203, e0[1] - 42; m = np.zeros(a.shape[:2], np.float32); P = np.int32([(cx + x, cy + y) for x, y in ((-150, -139), (150, -141), (164, -70), (152, 20), (116, 86), (72, 138), (-66, 138), (-112, 86), (-160, 20), (-170, -60))]); cv2.fillPoly(m, [P], 1.); m = cv2.GaussianBlur(m, (0, 0), 2.5)[..., None]; d = np.median(a[int(cy) + 10:int(cy) + 40, int(cx) - 120:int(cx) - 90].reshape(-1, 3), 0) - np.median(f[int(cy) + 10:int(cy) + 40, int(cx) - 120:int(cx) - 90].reshape(-1, 3), 0); a = (a * (1 - m) + (f + d) * m).clip(0, 255).astype(np.uint8)
    return a, al
@lru_cache(None)
def vale(n):
    a = cv2.imread(G + "vale_1.jpg"); a = cv2.resize(a, (2212, 1659), interpolation=cv2.INTER_AREA); y0, y1, x0, x1 = {"hush": (52, 824, 62, 1100), "remote": (52, 824, 1112, 2152), "look": (838, 1608, 62, 1100), "glove": (838, 1608, 1112, 2152)}[n]; c = a[y0:y1, x0:x1].copy(); return c, cut(c, 300)
if __name__ == "__main__":
    G0 = np.uint8((90, 60, 40)); r = []
    for b, f in (("chest", "calm"), ("chest", "speak"), ("chest", "hushed"), ("chest", "honest"), ("chest", "smile"), ("up", "bored"), ("up", "aside"), ("up", "cool"), ("sip", "sip")):
        a, m = ruby(b, f); r.append(cv2.resize((a * m[..., None] + G0 * (1 - m[..., None])).astype(np.uint8), (560, 560)))
    v = [cv2.resize((a * m[..., None] + G0 * (1 - m[..., None])).astype(np.uint8), (700, 520)) for a, m in map(vale, ("hush", "remote", "look", "glove"))]; t = np.vstack([np.hstack(r[:5]), np.hstack(r[5:] + [r[0] * 0]), np.hstack(v)]) ; cv2.imwrite("/tmp/cv/bt.jpg", t)
