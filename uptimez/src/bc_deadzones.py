"""v5.5 (14 Dec, Tomas: "tvarkom"): out of the apps' dead zones, as measured on v5.4 (step5/deadzones.py).

Zones (1080x1920 numbers halved): TikTok top 240 / bottom 380 / the button column 200 px wide from 780 down;
YouTube Shorts bottom 461 / the button column 173 px. Found on v5.4 and fixed here:

1. The end two-shot ("pair": s_shout, s_father, s_why, s_job): Don's face 49-53 % under the buttons. The camera a little
   wider and to the right, so he stands left of the column and Mom keeps wall on her left for her bubbles.
2. s_true: the YES and the panel's name cards in the bottom band (the two-shot pushed in). No push in s_true, and the
   view lower, so the cast stands higher in the frame.
3. Pam's face 65-83 % under the buttons in the wide panel shots ("panel"; s_family's "don_pam"): those two cameras a
   little wider and to the right. (Moving Pam herself brought her under the buttons in the two-shots: not done.)
4. Don's questions s_q1 / s_q2: the box's top 6 px under TikTok's tabs: the box 20 px lower.
"""
PAIR_CAM = (366, 474, 1.24)
TRUE_CAM = (790.0, 470.0, 1.32)
PANEL_CAM = (862.0, 455.0, 1.08)
DON_PAM_CAM = (870.0, 414.0, 1.4)
Q_DY = 0


def setup(A, B):
    B.CAM["pair"] = PAIR_CAM
    B.CAM["panel"] = PANEL_CAM
    B.CAM["don_pam"] = DON_PAM_CAM
    for q in ("s_q1", "s_q2"):
        s = list(B.SAY[q]); kw = dict(s[4]); kw["dy"] = kw.get("dy", 0) + Q_DY; s[4] = kw; B.SAY[q] = tuple(s)
    _lp = A.load_pushes

    def load_pushes(*a, **kw):
        r = _lp(*a, **kw)
        A.PUSH["s_true"] = 0.0
        return r
    A.load_pushes = load_pushes
    import bc_paddle_hands as P
    _true = A.ANIM["s_true"]

    def a_true(k):
        keep = B.CAM["sofia_don"]
        B.CAM["sofia_don"] = TRUE_CAM                 # bc_paddle_hands' s_true borrows "sofia_don": only here lower
        try:
            _true(k)
        finally:
            B.CAM["sofia_don"] = keep
    A.ANIM["s_true"] = a_true
