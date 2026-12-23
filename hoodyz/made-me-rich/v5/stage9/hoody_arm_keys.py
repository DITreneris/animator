"""Hoody's free arm (screen-left), Tomas' audit 14 Dec: shoulder -> elbow -> wrist, two bones of fixed length, the elbow
OUTSIDE the torso (pole to his outer side), 95-115 deg at the end, palm turned a little up. Key poses 0, 32, 36, 44."""
import math
def arm_key(shL, s, out_deg, elbow_deg):
    """The hand target from the upper arm's swing out from vertical (out_deg, to his outer side = screen-left) and the
    inner elbow angle (180 = straight). Returns (hand, elbow)."""
    UP, FO = 112 * s, 104 * s; a = math.radians(out_deg)
    E = (shL[0] - UP * math.sin(a), shL[1] + UP * math.cos(a))
    back = (shL[0] - E[0], shL[1] - E[1]); n = math.hypot(*back); back = (back[0] / n, back[1] / n)
    r = math.radians(elbow_deg)                                                         # the forearm: the up-arm line turned by the elbow angle, outward/forward
    cands = []
    for sg in (1, -1):
        dx = back[0] * math.cos(sg * r) - back[1] * math.sin(sg * r); dy = back[0] * math.sin(sg * r) + back[1] * math.cos(sg * r)
        cands.append((E[0] + FO * dx, E[1] + FO * dy))
    H = min(cands, key=lambda p: p[0])                                                  # the outer one (further from his body)
    return H, E
KEYS = {0: (12, 170), 32: (20, 150), 36: (28, 128), 44: (34, 104), 64: (32, 112)}     # (upper arm out deg, elbow deg): the elbow clear of the torso edge


GAP = (143, 150)   # Tomas 19 Dec (D5 A): between a hanging arm (>= 150, a rest pose) and the canon corridor (<= 145) no in-between
def no_gap(ed):    # frame may sit in the gap; such a frame bends to 143 (the keys are unchanged)
    return GAP[0] if GAP[0] < ed < GAP[1] else ed
