"""The ad's frames for "A star for you" cut v2, all of v8, the fast part in its one campaign frame. RW=/tmp/rw python3 wom_star_ad_seq.py -> /tmp/rw/star_seq/NNN.jpg, seq.json (for every frame: which film frame of the ad it is, for the sound; fast or not) and ad.wav"""
import os, sys, json, cv2, numpy as np, soundfile as sf
sys.argv = sys.argv[:1]; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import wom_star_ad_panels as W
Y, P, A, V = W.Y, W.P, W.A, W.V; O = "/tmp/rw/star_seq"; e3 = lambda u: (lambda q: q * q * (3 - 2 * q))(min(1., max(0., u)))


def pulse(o, a):
    """the slogan's YES. jumps with his voice: no second caption with the same word."""
    if a < .01:
        return o
    r = o[1214:1424, 556:1000].copy(); q = cv2.resize(r, None, fx=1 + a, fy=1 + a, interpolation=cv2.INTER_CUBIC); y, x = 1319 - q.shape[0] // 2, 778 - q.shape[1] // 2; y0 = max(1212, y); o[y0:y + q.shape[0], x:x + q.shape[1]] = q[y0 - y:]; return o


def hand(g):
    """v7's hand shot with a camera that stays in the campaign frame: from the two of them to him and the guests."""
    n = 1 + int(g / Y.FPS * 24 * P.XH); f = V.T["h"][0] + g; im = P.take_hand(n, f // 2 * 2); S = P.SAY
    if n > 38:
        mx, my = Y.mouth_at(n); im = Y.wave(im, mx - 18, my - 206, 30 * (Y.ring((f - S["yes1"]) / Y.FPS) + Y.ring((f - S["yes2"]) / Y.FPS)))
    u = e3((g - 6) / 34.); o = Y.panel(Y.beam(im), 1062 + 213 * u, 1236 - 96 * u, 34 + 18 * u + Y.TOPUP); return pulse(o, .20 * (max(0, Y.ring((f - S["yes1"]) / Y.FPS)) + max(0, Y.ring((f - S["yes2"]) / Y.FPS))))


def fire(g):
    s = g // 2 * 2; return W.fire(s)


if __name__ == "__main__":
    P.plan(); T, S = V.T, P.SAY; os.makedirs(O, exist_ok=True); L = []; h, k = T["h"][0], T["k"][0]
    add = lambda part, fn, frames, fast=0: L.extend((part, fn, f, fast) for f in frames)
    add("ad1", Y.frame, range(0, S["meet"] + 95))
    add("run", lambda f: Y.panel(P.hold(f, h, T["1"][0]), 1062, 1236), range(T["2"][0], T["2"][0] + 26, 6), 1); add("run", lambda f: hand(f - h), range(h, h + 40, 5), 1)
    add("run", lambda f: hand(f - h), range(h + 41, h + 88))
    add("run", Y.frame, range(T["r"][0], T["r"][0] + 22, 3), 1); add("run", lambda f: Y.panel(Y.beam(P.kiss(P.K0 + int((f - k) / 30 * 24 * P.XK))), 1180, 1130, 40 + Y.TOPUP), range(k, k + 79, 6), 1)
    add("run", lambda f: Y.strap(fire(f - T["4"][0]), "Mike Cain. On fire, for you.", min(1, (f - S["fire"] + 3) / 5.), 1150), range(T["4"][0], T["4"][0] + 75))
    add("run", Y.frame, range(T["5"][0] + 4, T["5"][0] + 42)); add("vote", Y.frame, range(T["6"][0], T["6"][0] + 44)); add("pls", Y.frame, range(T["6b"][0], T["6b"][0] + 57))
    for i, (p, fn, f, q) in enumerate(L):
        cv2.imwrite("%s/%03d.jpg" % (O, i), fn(f), [cv2.IMWRITE_JPEG_QUALITY, 97, cv2.IMWRITE_JPEG_SAMPLING_FACTOR, cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444])
    json.dump(dict(seq=[(p, f, q) for p, _, f, q in L], T={a: b[:2] for a, b in T.items()}, SAY=S), open(O + "/seq.json", "w")); sf.write(O + "/ad.wav", Y.X.mix(), Y.SR); print(len(L), {p: sum(x[0] == p for x in L) for p in ("ad1", "run", "vote", "pls")})
