"""Follow the Money, the whole insert as one board (stills in order, proposed seconds). Stills only.
  python3 ftm_board_v1.py [out.png]"""
import os, sys, cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); P = lambda f: os.path.join(HERE, f)
SHOTS = [  # (file or None for a gap, beat, seconds, what)
    ("office/ftm08_take1.jpg", "1a", 1.5, "office: both watch the Cain ad"),
    ("office/ftm08_take5.jpg", "1b", 1.5, "\"Meet him.\" palm to the TV"),
    ("office/08_talk_to_him_picked.png", "1b", 1.5, "\"Talk to him.\" the bag across"),
    ("office/ftm08_take2.jpg", "1b", 1.5, "\"Be polite.\" handshake"),
    ("hall/hall_0_mom_record_picked.png", "0", 1.5, "Mom: \"RECORD!\" (Suzan on TV)"),
    ("hall/hall_0b_recording.png", "0b", 1.0, "robot: RECORDING"),
    ("hall/hall_1_client_leaves_picked.png", "1", 2.0, "Client walks out with the bag past the robot"),
    ("work/06a_client_walk_picked.png", "2a", 1.5, "street: Client to the poster"),
    ("work/06b_client_at_poster_picked.png", "2a", 1.0, "stops at the edge"),
    ("work/03_handle_v2_grip.png", "3", 0.7, "both hold the handle"),
    ("work/03_handle_v2_picked.png", "3", 1.0, "the hand shakes the handle"),
    ("work/04_walk_picked.jpg", "4", 1.5, "Cain walks off, back to us"),
    ("work/04b_kiosk_picked.jpg", "4b", 1.2, "at Benny's, bag on the ground"),
    ("work/05_zoe_photo_picked.png", "hook", 1.2, "Zoe photographs (next-episode hook)"),
    ("club/05_report_picked.png", "5", 7.8, "Dad report: counting -> TV -> \"Good.\""),
    ("club/06_good_glass_picked.png", "6", 0.0, "(end of the report)"),
]
W, H = 216, 384


def tile(f, beat, sec, what):
    if f is None:
        t = np.full((H, W, 3), 40, np.uint8); cv2.rectangle(t, (4, 4), (W - 5, H - 5), (0, 0, 255), 3)
    else:
        t = cv2.resize(cv2.imread(P(f)), (W, H), interpolation=cv2.INTER_AREA)
    band = np.zeros((70, W, 3), np.uint8)
    cv2.putText(band, "%s  %.1fs" % (beat, sec), (6, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 1, cv2.LINE_AA)
    words, line, y = what.split(), "", 40
    for w in words:
        if len(line + w) > 30:
            cv2.putText(band, line, (6, y), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (200, 200, 200), 1, cv2.LINE_AA); line, y = "", y + 16
        line += w + " "
    cv2.putText(band, line, (6, y), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (200, 200, 200), 1, cv2.LINE_AA)
    return np.vstack([t, band])


tiles = [tile(*s) for s in SHOTS]
rows = [np.hstack(tiles[i:i + 8]) for i in range(0, len(tiles), 8)]
out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/ftm_board_v1.png"
cv2.imwrite(out, np.vstack(rows)); print(out, "total %.1f s" % sum(s[2] for s in SHOTS))
