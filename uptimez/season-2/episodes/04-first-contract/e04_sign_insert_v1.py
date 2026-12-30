"""E04 5.1: Benny signs (insert). Plate: Gemini order 41 take 1 (picked by Tomas 23 Dec).
Code lays on the contract's signing section as e04-modules-spec-v1.md asks: a title block (solid bars, no letters,
D81), an X before the line, ruled grey lines below; colours from split/s2_contract.py. Then the frame is warped
sideways (a smooth horizontal remap, edges fixed) so the pen hand's palm clears the button rail (x 470, y 380-860)."""
import math, os, sys
import cairo, cv2, numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "split"))
import s2_contract as K

PLATE = os.path.join(HERE, "set/set_gemini/insert/41_take1.jpg")
W, H = 1080, 1920
S = 2.0                    # drawing in 540 units
PALM_X, CLEAR_X = 484, 462 # palm edge at y 380-430 (540) and where it must land


SEAL_AT = (400, 548, 36)   # the guarantee seal (split/s2_guarantee_seal.py), right of the line, on the body text


def head_word(c, x, y, h, gap=2.0):
    """UPTIMEZ in Tomas's own letters: the contract's head (30 Dec: nobody knew whose contract it was)"""
    import s2_sales_bubble as SB; keep = SB.LETTERS_DIR; SB.LETTERS_DIR = ""
    try: L = [SB._letter(q) for q in "UPTIMEZ"]
    finally: SB.LETTERS_DIR = keep
    for s in L:
        k = h / s.get_height(); c.save(); c.translate(x, y); c.scale(k, k); c.set_source_surface(s, 0, 0); c.paint(); c.restore(); x += s.get_width() * k + gap
    return x


def overlay(img, x_mark=True, seal=None, head=False):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(surf); c.scale(S, S)
    c.set_line_cap(1)
    ink = K.OUTLINE
    # title block at the sheet's head, between the forearms: two boxes with a bar in each (sale.py paper())
    if head: print("head to x", round(head_word(c, 128, 180, 34)))
    for x in () if head else (206, 278):
        c.rectangle(x, 184, 62, 26); c.set_source_rgb(1, 0.99, 0.95); c.fill_preserve()
        c.set_source_rgb(*ink); c.set_line_width(2.2); c.stroke()
        c.move_to(x + 9, 197); c.line_to(x + 53, 197); c.set_source_rgb(*K.TEXT); c.set_line_width(4); c.stroke()
    c.move_to(*((130, 228) if head else (214, 228))); c.line_to(*((300, 228) if head else (334, 228))); c.set_source_rgb(*K.TEXT); c.set_line_width(2.4); c.stroke()
    # the X before the signature line
    c.set_source_rgb(*ink); c.set_line_width(3.4)
    for a, b in () if not x_mark else (((96, 470), (114, 488)), ((114, 470), (96, 488))):
        c.move_to(*a); c.line_to(*b); c.stroke()
    # ruled lines below: the legal body, uneven ends, a paragraph break
    y, k = 532, 0
    while y < 960:
        k += 1
        if k % 6 != 0:
            l = 0.30 + 0.05 * (y - 532) / 430                 # the sheet widens toward the viewer
            x0 = 98 - 40 * (y - 532) / 430; x1 = 418 + 50 * (y - 532) / 430
            end = x1 - (0 if k % 3 else 70) - (110 if k % 6 == 5 else 0)
            c.move_to(x0, y); c.line_to(end, y); c.set_source_rgb(*K.TEXT); c.set_line_width(3.2); c.stroke()
        y += 22
    if seal:
        import s2_guarantee_seal as G
        G.seal(c, *SEAL_AT, seal)
    surf.flush()
    a = np.ndarray((H, W, 4), np.uint8, surf.get_data()).copy()
    al = a[..., 3:4].astype(np.float32) / 255
    out = img.astype(np.float32) * (1 - al) + a[..., :3].astype(np.float32)   # premultiplied
    return np.clip(out, 0, 255).astype(np.uint8)


def nudge(img):
    """x_src = x + s(x): s=0 at both edges, s(CLEAR_X)=PALM_X-CLEAR_X, smooth in between (540 units)."""
    d = PALM_X - CLEAR_X
    x = np.arange(W, dtype=np.float32) / S
    t1 = np.clip(x / CLEAR_X, 0, 1); t2 = np.clip((540 - x) / (540 - CLEAR_X), 0, 1)
    s = np.where(x <= CLEAR_X, d * (3 * t1**2 - 2 * t1**3), d * (3 * t2**2 - 2 * t2**3))
    mx = np.tile(((x + s) * S)[None, :], (H, 1)).astype(np.float32)
    my = np.tile(np.arange(H, dtype=np.float32)[:, None], (1, W))
    return cv2.remap(img, mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


def frame():
    img = cv2.resize(cv2.imread(PLATE), (W, H), interpolation=cv2.INTER_AREA)
    return nudge(overlay(img, seal="bagel"))   # Benny's contract carries the bagel guarantee (Tomas 23 Dec)


if __name__ == "__main__":
    f = frame()
    out = os.path.join(HERE, "s2-e04")
    cv2.imwrite(os.path.join(out, "51_sign_insert.png"), f)
    print("wrote 51_sign_insert.png")
