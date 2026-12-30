"""Season 2 reusable Runway shots (Tomas 23 Dec: "pasidarom reusable per runway pasirasyma ir don tusinuko perdavima").
P1  the signature: the Client's hand signs one flourish on a blank contract (insert). Last frame = Gemini order 49
    take 1 (E04 7.2); first frame = the same with the ink taken off the paper (the printed line kept), so Runway
    draws the whole flourish between them. The paper's words are code overlays per episode, so one take serves every sale.
P10 the pen handover: Don holds out the pen, the Client takes it without looking (E04 7.1). Last frame = order 48
    take 1; first frame = Gemini order 50 (the Client's hand still on the armrest).
  python3 keys_v1.py  -> p1_first.png, p1_last.png (1080x1920)"""
import os
import cv2, numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.join(HERE, "..", "..", "..", "episodes", "04-first-contract")
SIGN = os.path.join(EP, "set/set_gemini/insert/49_take1.jpg")
W, H = 1080, 1920
INK = (185, 840, 640, 1075)        # the flourish's box, left of the pen tip (x0, y0, x1, y1 at 1080)
LINE_Y = (977, 980)                # the printed signature line's rows
LINE_X0 = 247                      # where the printed line starts (read on the plate)


def p1_keys():
    last = cv2.resize(cv2.imread(SIGN), (W, H), interpolation=cv2.INTER_AREA)
    g = cv2.cvtColor(last, cv2.COLOR_BGR2GRAY)
    x0, y0, x1, y1 = INK
    m = np.zeros((H, W), np.uint8)
    m[y0:y1, x0:x1] = (g[y0:y1, x0:x1] < 170).astype(np.uint8) * 255
    yy, xx = np.mgrid[0:H, 0:W]
    m[(xx > 588) & (yy < 970)] = 0                    # the pen's tip stays
    m = cv2.dilate(m, np.ones((5, 5), np.uint8))
    m[(xx > 592) & (yy < 966)] = 0
    first = cv2.inpaint(last, m, 5, cv2.INPAINT_TELEA)
    # the printed line comes back straight, in its own colour, where the ink crossed it
    col = tuple(int(v) for v in np.median(last[LINE_Y[0]:LINE_Y[1] + 1, 650:820].reshape(-1, 3), 0))
    first[LINE_Y[0]:LINE_Y[1] + 1, LINE_X0:x1] = col
    return first, last


if __name__ == "__main__":
    f, l = p1_keys()
    cv2.imwrite(os.path.join(HERE, "p1_first.png"), f)
    cv2.imwrite(os.path.join(HERE, "p1_last.png"), l)
    print("wrote p1_first.png, p1_last.png")
