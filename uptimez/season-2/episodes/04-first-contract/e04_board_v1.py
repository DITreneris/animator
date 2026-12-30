"""E04 board v1 (23 Dec): every shot of e04-shot-list-v1.md in order as a still, from the frames that exist;
the shots not made yet are grey cards that say what is missing. Review sheet only (not committed).
    python3 e04_board_v1.py <out dir> <dir with beat-9 frames from e04_motion_test_v5>"""
import os, sys, cv2, numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import e04_ic_walkby_v1 as WB
G = os.path.join(HERE, "set", "set_gemini")
S2 = os.path.normpath(os.path.join(HERE, "..", ".."))
OUT, B9 = sys.argv[1], sys.argv[2]
TW, TH = 240, 427


def img(p): return cv2.imread(p if os.path.isabs(p) else os.path.join(HERE, p))


def zoe_cup_on_plate(frame=2, cx=700):
    plate = cv2.resize(img(os.path.join(G, "bagel_kiosk_gemini_picked.jpg")), (1449, 2576))
    w = cv2.cvtColor(np.array(Image.open(os.path.join(S2, "characters/npc_walkers/waitress", f"cup_walk_R_{frame:02d}.png")).convert("RGBA")), cv2.COLOR_RGBA2BGRA)
    out, _ = WB.compose(frame, cx, 1000, plate=plate) if False else (None, None)
    s = 1000 / 566; w = cv2.resize(w, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
    h, ww = w.shape[:2]; x0, y0 = cx - ww // 2, WB.FOOT_Y - h
    a = w[..., 3:4] / 255.; roi = plate[y0:y0 + h, x0:x0 + ww]
    plate[y0:y0 + h, x0:x0 + ww] = (w[..., :3] * a + roi * (1 - a)).astype(np.uint8)
    return plate


SHOTS = [  # (beat, id, seconds, picture or None, what is missing)
    (1, "1.1", 1.0, "set/set_gemini/phone_cu/36a_don_final.png", ""),
    (2, "2.1", 1.4, "walkby", ""),
    (2, "2.1b", 0.6, "set/set_gemini/insert/33_insert_waitress_shifted.png", ""),
    (2, "2.2", 2.0, "set/set_gemini/ic/30a4_ic_don_tilt.jpg", "Don turns the phone + bubble"),
    (4, "4.1", 3.2, None, "SALES BUBBLE (4 states) + queue bubble"),
    (4, "4.2", 0.8, None, "Benny MCU, eyes wide"),
    (4, "4.3", 1.6, "set/set_gemini/frame0/30b7_frame0_bagels_wrap.jpg", ""),
    (4, "4.4", 1.4, None, "Don offers the pen (two-shot)"),
    (5, "5.1", 1.0, None, "INSERT: Benny signs"),
    (5, "5.2", 1.6, None, "Don exits, contract trailing, sticker slap"),
    (5, "5.3", 0.7, None, "Benny alone watches it slide"),
    (6, "6.1", 1.2, None, "hall: the strip reaches the CEO door"),
    (6, "6.2", 1.8, None, "office WS: Client, Don, Ruby on TV"),
    (7, "7.1", 1.0, None, "Client takes the pen, eyes on TV"),
    (7, "7.2", 1.0, None, "INSERT G5: signs unread"),
    (7, "7.3", 1.0, None, "INSERT G4: Don's finger APPROVE"),
    (7, "7.4", 1.0, None, "Client hands it back blind"),
    (8, "8.1", 0.8, None, "INSERT: FIND sticker on the sign"),
    (8, "8.2", 0.7, None, "INSERT: sales sheet 0 -> 1"),
    (8, "8.3", 0.5, None, "INSERT: laptop MENTIONS 0"),
    (9, "9.1", 1.4, os.path.join(B9, "b9_1.0.png"), ""),
    (9, "9.2", 1.0, os.path.join(B9, "b9_2.1.png"), ""),
    (9, "9.3", 0.9, os.path.join(B9, "b9_2.9.png"), ""),
    (9, "9.4", 1.7, os.path.join(B9, "b9_3.9.png"), ""),
    (10, "10.1", 1.3, "zoecup", ""),
    (10, "10.2", 2.7, "set/set_gemini/benny_self/35_benny_self_fixed.png", ""),
    (10, "10.2 end", 0.0, "set/set_gemini/phone_cu/36b_benny_final.png", ""),
]


def card(pic, sid, s, miss, t0):
    if pic is None:
        im = np.full((TH, TW, 3), 70, np.uint8)
        for k, ln in enumerate(["TO MAKE"] + [miss[i:i + 20] for i in range(0, len(miss), 20)]):
            cv2.putText(im, ln, (10, 170 + 26 * k), 0, 0.55, (235, 235, 235) if k else (90, 200, 255), 1 if k else 2)
    else:
        src = WB.compose(2, 990, 1000)[0] if pic == "walkby" else zoe_cup_on_plate() if pic == "zoecup" else img(pic)
        im = cv2.resize(src, (TW, TH), interpolation=cv2.INTER_AREA)
        if miss:
            cv2.rectangle(im, (0, TH - 46), (TW, TH), (40, 40, 40), -1)
            cv2.putText(im, "+ " + miss[:26], (6, TH - 18), 0, 0.42, (90, 200, 255), 1)
    head = np.full((40, TW, 3), 255, np.uint8)
    cv2.putText(head, f"{sid}  {t0:4.1f}s  ({s:.1f})", (6, 27), 0, 0.55, (0, 0, 0), 1)
    return cv2.copyMakeBorder(np.vstack([head, im]), 4, 4, 4, 4, cv2.BORDER_CONSTANT, value=(255, 255, 255))


if __name__ == "__main__":
    tiles, t = [], 0.0
    for beat, sid, s, pic, miss in SHOTS:
        tiles.append(card(pic, sid, s, miss, t)); t += s
    cols = 9
    while len(tiles) % cols: tiles.append(np.full_like(tiles[0], 255))
    rows = [np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)]
    sheet = np.vstack(rows)
    cv2.imwrite(os.path.join(OUT, "e04_board_v1.jpg"), sheet)
    made = sum(1 for x in SHOTS if x[3] is not None)
    print(f"total {t:.1f} s; shots {len(SHOTS) - 1}; with a picture {made - 1}; to make {len(SHOTS) - made}")
