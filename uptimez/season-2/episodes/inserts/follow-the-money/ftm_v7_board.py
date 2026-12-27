"""FtM v7 board: office (FTM-16) and club (FTM-17) as Gemini poses cut on action (26-27 Dec /grill-me picks).
Each shot: picture, crop (x, y, w as fractions of the picture width; the crop is 9:16 so its height fraction = w),
seconds, line. Board only; the film build reads the same SHOTS table."""
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
O, C = "office/ftm16/", "club/ftm17/"
SHOTS = [  # id, file, (x, y, w), size, seconds, line or action
 ("16a", O+"16a_mouth_half.jpg", (0.00, 0.00, 1.00), "WS", 0.9, "Dad: Visit him.  (points at Cain)"),
 ("16b", O+"16a_pick.jpg",       (0.33, 0.36, 0.36), "CU", 0.5, "Client's eyes go to the TV"),
 ("16c", O+"16c_mouth_half.jpg", (0.00, 0.32, 0.75), "MS", 1.0, "Dad: Be polite.  (reaches out)"),
 ("16d", O+"16d_pick.jpg",       (0.00, 0.00, 1.00), "CU", 0.6, "the handshake"),
 ("16e", O+"16e_pick.jpg",       (0.05, 0.33, 0.80), "MS", 0.6, "Dad pushes the bag, Client grabs it"),
 ("16f", O+"16f_pick.jpg",       (0.30, 0.36, 0.60), "MCU", 0.5, "Client rises, lifts the bag"),
 ("16g", O+"16g_stand_pick.jpg", (0.20, 0.30, 0.80), "MS", 0.4, "Client stands, bag in hand"),
 ("16h", O+"16h_exit_pick.jpg",  (0.00, 0.00, 1.00), "WS", 0.6, "Client walks out, Dad watches"),
 ("17a", C+"17a_mouth_half.jpg", (0.00, 0.38, 0.75), "MS", 1.0, "Client: He was polite."),
 ("17b", C+"17b_pick.jpg",       (0.00, 0.00, 1.00), "CU", 0.5, "Dad counts the notes"),
 ("17c", C+"17c_pick.jpg",       (0.00, 0.00, 1.00), "CU", 0.5, "...the counting stops"),
 ("17d", C+"17d_mouth_half.jpg", (0.00, 0.42, 0.50), "MCU", 1.0, "Client: Very polite.  (mimes a handshake)"),
 ("17e", "club/closeups/cu_father_glass_hand_open.jpg", (0.00, 0.00, 1.00), "CU", 0.8, "Dad raises the glass"),
 ("17f", C+"17f_pick.jpg",       (0.05, 0.33, 0.90), "MS", 1.0, "Dad: Good.  + clink"),
]
def frame(f, box, W=1080):
    im = cv2.imread(f); h, w = im.shape[:2]; x, y, s = box
    cw = int(s * w); ch = int(cw * 16 / 9); x0 = int(x * w); y0 = int(y * w * 0 + y * h)
    y0 = min(y0, h - ch); return cv2.resize(im[y0:y0+ch, x0:x0+cw], (W, W * 16 // 9), interpolation=cv2.INTER_AREA)
if __name__ == "__main__":
    tw, th = 270, 480; cols = 7; F = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", 17)
    rows = (len(SHOTS) + cols - 1) // cols; board = Image.new("RGB", (cols*(tw+12)+12, rows*(th+86)+12), (245,242,235))
    d = ImageDraw.Draw(board); t = 0.0
    for k, (sid, f, box, size, sec, txt) in enumerate(SHOTS):
        fr = cv2.cvtColor(frame(f, box, tw), cv2.COLOR_BGR2RGB); X = 12 + (k % cols)*(tw+12); Y = 12 + (k//cols)*(th+86)
        board.paste(Image.fromarray(fr), (X, Y))
        d.text((X, Y+th+4), "%s  %s  %.1f s  @%.1f" % (sid, size, sec, t), font=F, fill=(150,20,30))
        words, line, yy = txt.split(), "", Y+th+26
        for wd in words:
            if d.textlength(line+" "+wd, font=F) > tw: d.text((X, yy), line, font=F, fill=(30,25,20)); yy += 20; line = wd
            else: line = (line+" "+wd).strip()
        d.text((X, yy), line, font=F, fill=(30,25,20)); t += sec
    board.save("/home/claude/review/ftm_v7_board.png"); print("total %.1f s" % t)
