"""Follow the Money, beat 2: work frame for the Gemini order (a free-standing Vote for Cain board beside Benny's
kiosk, Cain hidden behind it, only his silver hair wave over the top edge). Plate: E04 kiosk_ext_04, shifted right,
the wall and pavement on the left extended by repeating their own left strip. Poster: cain/vote_for_cain_cover_F.png.
Writes work/02_poster_work.png (1080x1920)."""
import os, cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__))
PLATE = os.path.join(H, "../../04-first-contract/set/set_gemini/exterior/kiosk_ext_04.jpg")
POSTER = os.path.join(H, "cain/vote_for_cain_cover_F.png")
W, HH, SHIFT = 1080, 1920, 400
BOARD = (40, 470, 430, 1160)          # x0, y0, x1, y1 of the poster face
LEGS = 150

def plate():
    p = cv2.resize(cv2.imread(PLATE), (W, HH), interpolation=cv2.INTER_CUBIC)
    out = np.zeros_like(p)
    out[:, SHIFT:] = p[:, :W - SHIFT]
    strip = p[:, 8:208]                                   # the plain wall/pavement at the left edge
    x, flip = SHIFT, True                                 # mirrored every other tile, so no seam shows
    while x > 0:
        t = strip[:, ::-1] if flip else strip
        w = min(200, x); out[:, x - w:x] = t[:, 200 - w:]; x -= w; flip = not flip
    return out

def frame():
    img = plate()
    x0, y0, x1, y1 = BOARD
    cov = cv2.imread(POSTER)
    # the hair wave of the man behind the board, from the poster's own hair, peeking over the top edge
    hair = cov[760:905, 250:965]
    hw = int((x1 - x0) * 0.62); hh = int(hair.shape[0] * hw / hair.shape[1])
    hair = cv2.resize(hair, (hw, hh), interpolation=cv2.INTER_AREA)
    m = (np.abs(hair.astype(int) - cov[40, 600].astype(int)).sum(2) > 60).astype(np.uint8)
    m = cv2.erode(m, np.ones((3, 3), np.uint8))
    hx = x0 + int((x1 - x0) * 0.30); hy = y0 - int(hh * 0.55)
    roi = img[hy:hy + hh, hx:hx + hw]; roi[m > 0] = hair[m > 0]
    # legs and shadow
    for lx in (x0 + 40, x1 - 40):
        cv2.rectangle(img, (lx - 7, y1), (lx + 7, y1 + LEGS), (40, 30, 28), -1)
    cv2.ellipse(img, ((x0 + x1) // 2, y1 + LEGS), ((x1 - x0) // 2 + 20, 18), 0, 0, 360, (70, 66, 74), -1)
    # board: poster face with a dark frame
    face = cv2.resize(cov, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)
    img[y0:y1, x0:x1] = face
    cv2.rectangle(img, (x0 - 6, y0 - 6), (x1 + 6, y1 + 6), (30, 24, 22), 8)
    return img

if __name__ == "__main__":
    f = frame()
    cv2.imwrite(os.path.join(H, "work/02_poster_work.png"), f)
    s = cv2.resize(f, (540, 960)); o = s.copy()
    cv2.rectangle(o, (0, 0), (540, 96), (0, 0, 255), -1); cv2.rectangle(o, (470, 380), (540, 860), (0, 0, 255), -1)
    cv2.rectangle(o, (0, 720), (540, 960), (0, 0, 255), -1); cv2.addWeighted(o, .25, s, .75, 0, s)
    cv2.imwrite(os.path.join(H, "work/02_poster_check.png"), np.hstack([s, cv2.resize(f, (270, 480)).repeat(1, 0)[:480] if False else np.pad(cv2.resize(f, (270, 480)), ((0, 480), (0, 0), (0, 0)), constant_values=255)]))
