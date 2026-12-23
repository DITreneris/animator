"""Numbered contact sheet per face library, each cell with its silhouette match to cell 01 (IoU of the alpha)."""
import os, sys, cv2, numpy as np
D = os.path.dirname(os.path.abspath(__file__))
for name in sys.argv[1:]:
    fs = sorted(f for f in os.listdir(os.path.join(D, name)) if f.endswith(".png"))
    ims = [cv2.imread(os.path.join(D, name, f), cv2.IMREAD_UNCHANGED) for f in fs]
    ref = ims[0][..., 3] > 128
    tiles = []
    for f, im in zip(fs, ims):
        m = im[..., 3] > 128
        iou = (m & ref).sum() / float((m | ref).sum())
        bg = np.full((320, 320, 3), 245, np.uint8)
        a = im[..., 3:4] / 255.0
        t = (im[..., :3] * a + bg * (1 - a)).astype(np.uint8)
        t = cv2.resize(t, (200, 200), interpolation=cv2.INTER_AREA)
        col = (30, 30, 30) if iou > 0.90 else (20, 20, 200)
        cv2.putText(t, "%s %.2f" % (f[:2], iou), (4, 18), cv2.FONT_HERSHEY_SIMPLEX, 0.5, col, 1, cv2.LINE_AA)
        tiles.append(t)
    rows = [np.hstack(tiles[i:i + 12]) for i in range(0, len(tiles), 12)]
    cv2.imwrite(os.path.join(D, "%s_contact.png" % name), np.vstack(rows))
    print(name, "IoU<0.90:", [f[:2] for f, im in zip(fs, ims) if ((im[..., 3] > 128) & ref).sum() / float(((im[..., 3] > 128) | ref).sum()) < 0.90])
