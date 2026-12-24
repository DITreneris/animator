"""The ad inside "A star for you": every shot of the fast part in ONE campaign frame (MIKE CAIN / picture / HE SAYS YES.), after the outside audit of 24 Dec 07:27. A process of its own: v7 patches the drawing modules that the room uses.
    RW=/tmp/rw python3 wom_star_ad_panels.py -> /tmp/rw/star_ad/{hand,fire,water,rally,first}.png"""
import os, sys, cv2
sys.argv = sys.argv[:1]; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import wom_cain_ad_v7 as Y
P, A, V = Y.P, Y.A, Y.V; O = "/tmp/rw/star_ad"; os.makedirs(O, exist_ok=True)


def hand(g):
    n = 1 + int(g / Y.FPS * 24 * P.XH); im = P.take_hand(n, V.T["h"][0] + g); S = P.SAY; f = V.T["h"][0] + g
    if n > 38:
        mx, my = Y.mouth_at(n); im = Y.wave(im, mx - 18, my - 206, 30 * (Y.ring((f - S["yes1"]) / Y.FPS) + Y.ring((f - S["yes2"]) / Y.FPS)))
    return Y.panel(Y.beam(im), 1275, 1140, 52 + Y.TOPUP)


def fire(g):
    """v7's burning Mike, before its own camera: the whole room, then the campaign frame round it."""
    e = P.K0 + int((V.T["k"][1] - 1) / Y.FPS * 24 * P.XK); m = e + int(g / Y.FPS * 24); m = m if m <= 97 else 97 - Y.X.pong(m - 97, 0, 7); keep = A.crop; big = []; A.crop = lambda q, *_: (big.append(q), q)[1]
    try:
        Y.fire(g, V.T["4"][1], g, P.TK(5, m))
    finally:
        A.crop = keep
    return Y.panel(big[-1], 1300, 900, 52)


if __name__ == "__main__":
    P.plan(); T = V.T; S = P.SAY
    for n, im in (("hand", hand(S["yes2"] + 5 - T["h"][0])), ("fire", Y.strap(fire(50), "Mike Cain. On fire, for you.", 1., 1150)), ("water", Y.frame(T["5"][0] + 27)), ("rally", Y.frame(T["r"][0] + 6)), ("first", Y.frame(0)), ("wide0", A.rd(112))):
        cv2.imwrite("%s/%s.png" % (O, n), im)
