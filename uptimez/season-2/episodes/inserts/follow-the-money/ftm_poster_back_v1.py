"""Follow the Money, beat 2: Gemini order FTM-01 take 1, with the board pushed back to the wall (Tomas 24 Dec: the head
was too big; in perspective the politician fits behind it). The board, its hair and legs are cut from the take by
difference to our empty plate, scaled by K and stood with their shadow at the foot of the wall; the old place is the
empty plate. Writes work/02_poster_back_v1.png."""
import os, cv2, numpy as np
import ftm_poster_work_v1 as W
H = os.path.dirname(os.path.abspath(__file__))
K, FOOT, CX = 0.60, 1180, 205          # scale, y of the shadow's bottom, x of the board's centre
BOX = (18, 400, 440, 1262)             # board + hair + legs + shadow in the take (1080x1920)

def frame():
    take = cv2.resize(cv2.imread(os.path.join(H, "work/ftm01_take1.jpg")), (1080, 1920), interpolation=cv2.INTER_AREA)
    plate = W.plate()
    x0, y0, x1, y1 = BOX
    cut = take[y0:y1, x0:x1]
    d = np.abs(cut.astype(int) - plate[y0:y1, x0:x1].astype(int)).max(2)
    a = (d > 28).astype(np.uint8) * 255
    a = cv2.morphologyEx(a, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(a)
    big = [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] > 300]
    a = np.isin(lab, big).astype(np.uint8) * 255
    a = cv2.GaussianBlur(a, (3, 3), 0)
    w, h = int(cut.shape[1] * K), int(cut.shape[0] * K)
    cs = cv2.resize(cut, (w, h), interpolation=cv2.INTER_AREA); as_ = cv2.resize(a, (w, h), interpolation=cv2.INTER_AREA)
    out = plate.copy()
    cv2.ellipse(out, (CX, FOOT - 6), (int(w * 0.48), 10), 0, 0, 360, (72, 64, 70), -1)
    out = cv2.GaussianBlur(out, (1, 1), 0)
    px, py = CX - w // 2, FOOT - h
    al = (as_.astype(np.float32) / 255)[..., None]
    roi = out[py:py + h, px:px + w]
    out[py:py + h, px:px + w] = (cs * al + roi * (1 - al)).astype(np.uint8)
    return out

if __name__ == "__main__":
    f = frame(); cv2.imwrite(os.path.join(H, "work/02_poster_back_v1.png"), f)
    take = cv2.resize(cv2.imread(os.path.join(H, "work/ftm01_take1.jpg")), (540, 960))
    cv2.imwrite(os.path.join(H, "work/02_poster_back_check.png"), np.hstack([take, cv2.resize(f, (540, 960))]))
