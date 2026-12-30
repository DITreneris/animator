"""E04 6.2: the CEO office with Ruby on the TV. Plate: Gemini order 47 take 2 (picked by Tomas 23 Dec; its screen is
blank on purpose). The screen (found on the plate: a dark grey quad, 1080 frame) gets the dentist pack's Ruby still
with Don on her sofa and the WANT TO BE FOUND? band (location-pack/dentist/tv/tv_ruby_don.png), a little dimmed and
with a soft glass sheen so it sits in the room."""
import os
import cv2, numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PLATE = os.path.join(HERE, "set/set_gemini/office/47_take2.jpg")
PIC = os.path.join(HERE, "..", "..", "location-pack/dentist/tv/tv_ruby_don.png")
W, H = 1080, 1920
INSET = 4


def screen_quad(img):
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    roi = np.zeros_like(g); roi[150:800, 80:1000] = 1
    m = ((g > 60) & (g < 95) & (roi > 0)).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    c = max(cs, key=cv2.contourArea)
    ap = cv2.approxPolyDP(c, 0.02 * cv2.arcLength(c, True), True).reshape(-1, 2).astype(np.float32)
    assert len(ap) == 4, ap
    s, d = ap.sum(1), np.diff(ap, axis=1).ravel()
    tl, br, tr, bl = ap[s.argmin()], ap[s.argmax()], ap[d.argmin()], ap[d.argmax()]
    q = np.float32([tl + (INSET, INSET), tr + (-INSET, INSET), br + (-INSET, -INSET), bl + (INSET, -INSET)])
    return q


def frame():
    img = cv2.resize(cv2.imread(PLATE), (W, H), interpolation=cv2.INTER_AREA)
    pic = cv2.imread(PIC)
    h, w = pic.shape[:2]
    q = screen_quad(img)
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), q)
    warped = cv2.warpPerspective(pic, M, (W, H), flags=cv2.INTER_AREA)
    mask = cv2.warpPerspective(np.full((h, w), 255, np.uint8), M, (W, H))
    warped = (warped.astype(np.float32) * 0.92)                       # a screen in a lit room, not a sticker
    sheen = np.zeros((H, W), np.float32)
    x0, y0 = q[0]; x1, y1 = q[2]
    yy, xx = np.mgrid[0:H, 0:W]
    band = ((xx - x0) + (yy - y0) * 0.9 - (x1 - x0) * 0.35)
    sheen[(np.abs(band) < 90)] = 18
    sheen = cv2.GaussianBlur(sheen, (61, 61), 0)
    warped = np.clip(warped + sheen[..., None], 0, 255)
    a = (cv2.GaussianBlur(mask, (3, 3), 0).astype(np.float32) / 255)[..., None]
    return (img * (1 - a) + warped * a).astype(np.uint8)


if __name__ == "__main__":
    f = frame()
    cv2.imwrite(os.path.join(HERE, "s2-e04", "62_office_final.png"), f)
    print("wrote 62_office_final.png")
