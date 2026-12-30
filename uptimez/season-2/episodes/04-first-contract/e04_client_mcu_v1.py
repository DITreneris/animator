"""E04 7.1: the Client takes the pen without looking (MCU). Plate: Gemini order 48 (proposed take 1, 23 Dec).
Reframe: a push of ZOOM about the left edge at y AY (540 units) so Don's face leaves the frame past the button rail
(his sleeve and hand stay: whose hand it is) and the Client's face and the pen stay in the safe area."""
import os, sys
import cv2, numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
TAKE = sys.argv[1] if len(sys.argv) > 1 else "1"
PLATE = os.path.join(HERE, f"set/set_gemini/office/48_take{TAKE}.jpg")
W, H = 1080, 1920
ZOOM, AY = 1.32, 545


def frame():
    img = cv2.resize(cv2.imread(PLATE), (W, H), interpolation=cv2.INTER_AREA)
    M = np.float32([[ZOOM, 0, 0], [0, ZOOM, AY * 2 * (1 - ZOOM)]])
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


if __name__ == "__main__":
    cv2.imwrite(os.path.join(HERE, "s2-e04", f"71_client_mcu_t{TAKE}.png"), frame())
