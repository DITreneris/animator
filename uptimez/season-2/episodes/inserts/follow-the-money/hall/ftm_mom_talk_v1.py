"""Mom's "RECORD!" in the hall (FTM-10 take 2, Gemini-painted): her mouth from the canon library (uptimez
pic_hands/mom_gemini/library_v1/faces, docs/mom-faces-library-v1.md: M065-M080 talk mouths), laid by the glasses as
dh_mom_faces does, turned with her tilted head; the painted shout mouth is covered with her own skin first.
  mouth(img, code) -> the frame with that viseme's library mouth ("" = the excited rest, lips pressed)"""
import os, cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
TALK = {"M": 65, "C": 67, "F": 71, "E": 72, "U": 77, "O": 76, "A": 72, "": 66}   # a shout: the vowels wide and dark
CELL_GLASSES = (383.5, 429.5, 379.0)          # the glasses' middle and width in the library cell
L_OUT, R_OUT = (422, 1215), (550, 1175)        # her glasses' outer corners in the hall frame (measured)
SKIN = None
MOUTH_ZONE = (452, 1236, 545, 1292)
CHEEK = (440, 1265)                            # her skin, sampled on the cheek
MOUTH_SCALE = 1.35                             # the painted head's mouth is bigger than the rig's for its glasses            # the painted shout mouth, covered before laying the library one


def _place():
    (lx, ly), (rx, ry) = L_OUT, R_OUT
    w = np.hypot(rx - lx, ry - ly); ang = np.degrees(np.arctan2(ry - ly, rx - lx))
    s = w / CELL_GLASSES[2]; cx, cy = (lx + rx) / 2, (ly + ry) / 2
    M = cv2.getRotationMatrix2D((CELL_GLASSES[0], CELL_GLASSES[1]), -ang, s)
    M[0, 2] += cx - CELL_GLASSES[0]; M[1, 2] += cy - CELL_GLASSES[1]
    return M


M = _place()
_C = {}


def _layer(no):
    if no not in _C:
        im = cv2.imread(os.path.join(HERE, "mom_mouths", "M%03d_mouth.png" % no), cv2.IMREAD_UNCHANGED)
        lay = cv2.warpAffine(im, M, (1080, 1920), flags=cv2.INTER_AREA if M[0, 0] < 1 else cv2.INTER_LINEAR)
        ys, xs = np.nonzero(lay[..., 3] > 20)
        c = (float(xs.mean()), float(ys.mean())) if len(xs) else (0, 0)
        S = cv2.getRotationMatrix2D(c, 0, MOUTH_SCALE)                              # grown about its own middle
        _C[no] = cv2.warpAffine(lay, S, (1080, 1920), flags=cv2.INTER_LINEAR)
    return _C[no]


def mouth(img, code):
    out = img.astype(np.float32)
    x0, y0, x1, y1 = MOUTH_ZONE
    cx, cy = CHEEK; skin = np.median(img[cy - 3:cy + 4, cx - 3:cx + 4].reshape(-1, 3), 0)
    e = np.zeros(img.shape[:2], np.float32)
    cv2.ellipse(e, ((x0 + x1) // 2, (y0 + y1) // 2), ((x1 - x0) // 2, (y1 - y0) // 2), -17, 0, 360, 1, -1)
    e = cv2.GaussianBlur(e, (0, 0), 3)[..., None]
    out = out * (1 - e) + skin * e
    lay = _layer(TALK.get(code, 66)).astype(np.float32)
    a = lay[..., 3:4] / 255
    lib_skin = np.array([155, 189, 246], np.float32)                               # the library's skin -> hers
    rgb = lay[..., :3] + (skin - lib_skin) * (np.abs(lay[..., :3] - lib_skin).sum(2, keepdims=True) < 40)
    return (out * (1 - a) + rgb * a).clip(0, 255).astype(np.uint8)


if __name__ == "__main__":
    img = cv2.imread(os.path.join(HERE, "hall_0_mom_record_picked.png"))
    tiles = [img[1100:1350, 360:620]] + [mouth(img, c)[1100:1350, 360:620] for c in ("", "M", "C", "E", "U", "O", "A")]
    cv2.imwrite("/tmp/mom_talk_tiles.png", cv2.resize(np.hstack(tiles), None, fx=1.5, fy=1.5))
