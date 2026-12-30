"""Follow the Money, beat 3: work frame for the Gemini order (CU on the board's right edge: Cain's hand comes round it
as if to shake hands, the Client puts the bag's handle in it). Crop of work/02_plate.png, the club bag (closed) from
props/bag_sheet_v3.png placed where the handshake happens; Gemini paints both hands. Writes work/03_handle_work.png."""
import os, cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__))
S2 = os.path.join(H, "../../..")
CROP = (180, 640, 480, 1173)          # x0, y0, x1, y1 in the 1080 plate (board's right half + wall)
BAG = (705, 165, 935, 285)            # closed bag in the prop sheet
BAG_AT = (530, 1060, 400)             # x, y (top-left) and width in the CU

def frame():
    p = cv2.imread(os.path.join(H, "work/02_plate.png"))
    x0, y0, x1, y1 = CROP
    cu = cv2.resize(p[y0:y1, x0:x1], (1080, 1920), interpolation=cv2.INTER_CUBIC)
    sh = cv2.imread(os.path.join(S2, "props/bag_sheet_v3.png"))
    b = sh[BAG[1]:BAG[3], BAG[0]:BAG[2]]
    bg = b[3, 3].astype(int)
    a = (np.abs(b.astype(int) - bg).max(2) > 30).astype(np.uint8) * 255
    a = cv2.morphologyEx(a, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    x, y, w = BAG_AT; h = int(b.shape[0] * w / b.shape[1])
    b = cv2.resize(b, (w, h), interpolation=cv2.INTER_CUBIC); a = cv2.resize(a, (w, h))[..., None] / 255.0
    roi = cu[y:y + h, x:x + w]; cu[y:y + h, x:x + w] = (b * a + roi * (1 - a)).astype(np.uint8)
    return cu

if __name__ == "__main__":
    f = frame(); cv2.imwrite(os.path.join(H, "work/03_handle_work.png"), f)
    s = cv2.resize(f, (540, 960)); o = s.copy()
    cv2.rectangle(o, (0, 0), (540, 96), (0, 0, 255), -1); cv2.rectangle(o, (470, 380), (540, 860), (0, 0, 255), -1)
    cv2.rectangle(o, (0, 720), (540, 960), (0, 0, 255), -1); cv2.addWeighted(o, .25, s, .75, 0, s)
    cv2.imwrite("/tmp/03_check.png", s)
