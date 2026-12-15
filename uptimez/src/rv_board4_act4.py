"""Approved. (E16): board v4, act IV on the canon room (14 Dec, Tomas "proceed"): 4.2b (two keys) and 4.4 (two keys).
4.2 (the insert) is rv_board4.s42, already built. Same machine as act I (rv_board4_act1.still).

Reused, not drawn again: board v3's `father_smile` (rv_layouts), its 4.3 palms (Don's two keys) and 4.4 looks; act III's
Client with the mug (rv_board4_act3.client_with_mug, the Gemini hook) and his catch pose (_fit_catch); father_seat.

  python3 rv_board4_act4.py   ->  ../the-review/rv_board4_act4_v1.png (+ /tmp/rv_b4_<sid>.png)
"""
import os
import sys

import rv_board4_act1 as A1
import rv_board4_act3 as A3
import rv_board4 as B
import rv_set_bp as S
import rv_layouts as RL
import canon_enforce as CE

for _job in ("quiet", "palm", "point"):
    CE.job(_job)

EP = B.EP
CAM_E2 = (670, 340, 1.50)
FATHER_42B = ["stand"]           # "seat" (try 1: his chair at 603 is in front of the Client: he hid him) / "stand"
FATHER_STAND = (552, S.MID)      # B: up, at the Client's left on the Client's line (the 4.2 insert's fingertip side)        # E widened left: Father on his chair at 603 whole (E 557..853 cut him, 3.1's lesson)


def don_hands(k, x, f, face, look, hands=None, pose="stand"):
    import don_ps as dp
    import hands_lr
    hands_lr.figure()
    B.contact(k, x, f, 34)
    return dp.don(k, x, f, 0.60, pose, face, look, hands=hands)


def s42b(key):
    pose, _ = A3._fit_catch()

    def draw(k):
        if FATHER_42B[0] == "seat":
            o_f = A3.father_seat(k, (1, 0.1))                   # eyes on the Client only
        else:                                                   # B: up off his chair, beside the Client on his line
            import rv_hands as rh
            import hands_lr
            import rv_props2 as p2
            p2.chair(k, S.MARKS["chair"][0], S.MARKS["chair"][1], B.CS, "fixed")   # his chair, empty, in front
            hands_lr.figure()
            B.contact(k, FATHER_STAND[0], FATHER_STAND[1], 34)
            o_f = rh.father(k, FATHER_STAND[0], FATHER_STAND[1], B.F_S, hands=("quiet", "quiet"), pose=(-20, 6, 20, -6),
                            look=(1.3, 1.0))                     # 15 Dec reviews: his eyes on the Client's hand (the mug)
        RL.father_smile(k, o_f, B.F_S)
        h = {"father": o_f["head"]}
        h["client"] = A3._client_catch(k, pose, (-1.2, 0.3))["head"]   # the mug still on his finger, eyes to Father
        if key == "a":
            h["don"] = don_hands(k, *A3.DON_37, "grin", (-1.6, -0.3))["head"]   # beams at Father
        else:
            h["don"] = don_hands(k, *A3.DON_37, "neutral", (0, 1.0), hands=("palm", "palm"),
                                 pose=(-18, 40, 18, -40))["head"]               # board v3 4.3: palms up, eyes on them
        return h
    notes = {"a": "a: FATHER: \"Good hands.\" a barely visible smile, for the Client only; Don beams at him",
             "b": "b: DON: \"Thank you, Dad.\" Father doesn't look at him; Don looks down at his own hands (0.6 s)"}
    return dict(cam=CAM_E2, state=dict(tag="TODAY", chair="none", needle="yellow", mug="none"), behind=[], draw=draw,
                hands="father: quiet, quiet; client: quiet, point; don: %s; " % (
                    "quiet, quiet" if key == "a" else "palm, palm") + A3.PAM_E,
                note=notes[key])


def s44(key):
    look, face = {"a": ((-1.0, 0.5), "peer"), "b": ((-1.4, -0.1), "doubt")}[key]
    return dict(cam=A1._cam("D"), state=dict(tag="TODAY", chair="none", needle="yellow", mug="none"), behind=[],
                draw=lambda k: {}, pam_look=look, pam_face=face, hands="pam: quiet, quiet",
                note={"a": "a: Pam's eyes on Father (left; he is up beside the Client)",
                      "b": "b: then to the corner, the robot with the refused report (off D); PAM: \"Did anyone "
                      "review the business?\""}[key])


SHOTS = {"4.2b a": lambda: s42b("a"), "4.2b b": lambda: s42b("b"), "4.4a": lambda: s44("a"), "4.4b": lambda: s44("b")}
CAMS = {"4.2b a": "E", "4.2b b": "E", "4.4a": "D", "4.4b": "D"}


if __name__ == "__main__":
    A1.SHOTS.update(A3.SHOTS); A1.CAMS.update(A3.CAMS)
    A1.SHOTS.update(SHOTS); A1.CAMS.update(CAMS)
    sids = sys.argv[1:] or list(SHOTS)
    A1.sheet(os.path.join(EP, "rv_board4_act4_v1.png"), sids, "act IV v1")
