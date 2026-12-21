"""E01 Breaking, stage 4: the scene file, the one source for every shot (production plan §2, stage 4).
Each shot: its beat and time (from e01_timing.json), what makes it (Runway take / code / Gemini-painted still), its key
(rendered by e01_board.build_v2), the action and the reaction it carries (G2), who speaks in it and whether that speaker
is on screen (lesson 266), and the text it puts on the picture.
  python3 e01_scenes.py          -> the gates on the board keys, /home/claude/out/e01_scenes_gate_v1.png; exit 1 on a fault
  python3 e01_scenes.py --build  -> render the keys first (e01_board.build_v2), then the gates

G3 (dead zones, frame units 540x960): faces and story text out of y > 720, and out of x > 470 between y 380 and 860.
Faces are MEASURED on the key as drawn (an eye pair: two white blobs with a dark pupil, skin below them), never typed.
The measure misses closed or covered eyes (Ruby laughing, Ruby in the foam, faces inside a small TV): those shots list
the face as `unmeasured` and are checked by eye on the gate sheet. Text boxes are the ones the code draws (e01_board)."""
import json
import os
import sys
import numpy as np
import cv2

HERE = os.path.dirname(os.path.abspath(__file__))
KEYS = "/home/claude/out/e01_board_v2"
T = json.load(open(os.path.join(HERE, "e01_timing.json")))
INSERTS = sorted(T.get("inserts", [T["insert"]]), key=lambda i: i["at"])   # film segments put in at story times


def ft(t):
    """a story time as film time: every insert at or before it adds its length."""
    return t + sum(i["len"] for i in INSERTS if i["at"] <= t)


def seg(tf):
    """film time -> ("story", t) or ("insert", insert, seconds into it)."""
    t = tf
    for i in INSERTS:
        if t < i["at"]:
            break
        if t < i["at"] + i["len"]:
            return "insert", i, t - i["at"]
        t -= i["len"]
    return "story", t, None
LINES = {l["id"]: l for l in T["lines"]}

# shot: (beat, t0, t1, made by, action, reaction, lines spoken in it [(id, speaker on screen?)], text boxes px)
SHOTS = [
    ("1a", 1, 0.0, 2.5, "Runway P5 (studio)", "Pam fires the extinguisher at Ruby's steam", "Ruby in the foam", [], []),
    ("1b", "1b", 2.5, 3.3, "Gemini hall + P5 broadcast cut", "the hall TV shows the foam", "Sofía rolls her eyes",
     [("01b_sofia", True)], []),
    ("2a", 2, 3.3, 5.6, "P5 + E17 on the studio screen", "the recap: HQ explodes", "Ruby smiles on", [("01_ruby", True)], []),
    ("3a", 3, 5.6, 9.3, "Gemini key 3 (foam wiped) + strap", "Ruby asks; Pam answers", "Pam's flat face",
     [("02_ruby", True), ("03_pam", True)], [(470, 1388, 900, 1432)]),
    ("4a", 4, 9.3, 11.8, "Gemini hall (smirk) + broadcast cut", "the robot hands Sofía the mug", "Sofía's smirk at the TV",
     [("04_sofia", True)], []),
    ("5a", 5, 11.8, 13.9, "Gemini key 5 + studio screen DECEASED", "the tag flips to DECEASED", "Ruby SADLY",
     [("05_ruby", True)], []),
    ("5b", "5b", 13.9, 14.5, "code: obituary card", "MISSING struck, DECEASED", "(the cut to Don is the reaction)", [],
     [(160, 849, 920, 1300)]),
    ("6a", 6, 14.5, 18.3, "code V1 + Gemini Don wave L/R, point", "Don waves once, points at his own portrait",
     "Father turns to the TV: Good photo.", [("06b_father", True)], []),
    ("7a", 7, 18.3, 21.2, "code V1 + Gemini Don open, push 1.43x (Father out)", "Don: keep my chair; the nameplate tap", "Client deadpan",
     [("06_don", True), ("06c_client", True)], []),
    ("7b", 7, 21.2, 23.8, "code V1 + Gemini Don stand, wide", "Don: you're welcome; the glance at Father", "Father watches the TV",
     [("07_don", True), ("07b_client", True)], []),
    ("8a", 8, 23.8, 26.4, "code V1, TV break-up", "the obituary on the TV breaks up", "the room does not move",
     [("08_ruby", False)], []),
    ("8b", 8, 26.4, 28.2, "key 3, Ruby close", "Ruby asks: Is everything under control?", "(the remote answers)",
     [("08b_ruby", True)], []),
    ("8c", 8, 28.2, 29.4, "Runway P4 at its own speed", "the Client opens the remote", "his flat face", [], []),
    ("8d", 8, 29.4, 30.0, "Runway P4 end + LED", "click: the light comes on", "\"Now.\"", [("08c_client", True)], []),
    ("8e", 8, 30.0, 30.4, "v10: the office TV close (room without Don): broken, then LIVE CALL clean", "the remote fixed the TV", "-", [], []),
    ("8f", 8, 30.4, 30.8, "Gemini real smile on key 3", "-", "Ruby's real smile", [], []),
    ("9a", 9, 30.8, 33.45, "split: key 3 over the V1 call", "v7: the call opens on Father and the Client; Don pops in from the left, the frame widens; Hi, Dad!", "Father: Not now. Pam freezes",
     [("09a_don", True), ("09b_father", True)], [(40, 830, 240, 876)]),
    ("9b", 9, 33.45, 34.8, "key 3, Ruby close", "Ruby asks: A little tighter, please.", "(the push answers)",
     [("09_ruby", True)], []),
    ("9c", 9, 34.8, 38.75, "split, the call pushes in and holds", "the push; Don's hand at the edge 0.8 s, then lowered",
     "Ruby: Perfect. / Client: Keep it there. / Father: Better.",
     [("10_ruby", True), ("10b_client", True), ("11_father", True)], [(40, 830, 240, 876)]),
    ("9e", 9, 38.75, 39.55, "code V1, TV the Client only", "the TV shows only the Client", "Don deflated", [], []),
    ("10a", 10, 39.55, 40.05, "P5 frame 0, held", "clean Ruby lifts the mug", "(the loop: Pam's hand starts)", [], []),
]
NOT_A_FACE = {                                  # measured pairs that are not faces, checked by eye on the gate sheet
    "5a": [((360, 714), "the mug on the table"), ((312, 725), "the mug on the table")],
    "10a": [((188, 704), "the mug on the table")],
}
UNMEASURED = {"1a": "Ruby's face is under the foam", "8f": "Ruby's eyes are closed (the laugh)",
              "5b": "Don's portrait, centre (x 140-940 px, y 200-740 px): clear of both zones by the code's numbers"}


def eyes(img):
    """measured faces on a 540x960 picture: (x, y, eye distance) per eye pair."""
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV); H, S, V = cv2.split(hsv)
    w = ((V > 215) & (S < 45)).astype(np.uint8)
    n, _, st, c = cv2.connectedComponentsWithStats(w)
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    cand = []
    for i in range(1, n):
        x, y, ww, hh, a = st[i]
        if not (12 <= a <= 900 and 0.45 < ww / max(hh, 1) < 2.2 and a / (ww * hh) > 0.45):
            continue
        if (g[max(0, y - 2):y + hh + 2, max(0, x - 2):x + ww + 2] < 70).sum() < 4:
            continue
        cand.append((c[i][0], c[i][1], ww, hh))
    pairs, used = [], set()
    for i, a in enumerate(cand):
        for j, b in enumerate(cand):
            if j <= i or i in used or j in used:
                continue
            d = abs(a[0] - b[0]); sz = (a[2] + b[2]) / 2
            if abs(a[1] - b[1]) < 0.6 * sz + 2 and 1.1 * sz < d < 3.6 * sz and abs(a[2] - b[2]) < 0.6 * sz and d < 70:
                pairs.append(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, d)); used |= {i, j}
    skin = (((H <= 25) | (H >= 172)) & (S > 25) & (S < 175) & (V > 120))
    out = []
    for x, y, d in pairs:
        r = skin[max(0, int(y + d * 0.35)):int(y + d * 1.1), max(0, int(x - d * 0.9)):int(x + d * 0.9)]
        u = skin[max(0, int(y - d * 0.9)):max(0, int(y - d * 0.35)), max(0, int(x - d * 0.6)):int(x + d * 0.6)]
        hair_or_skin = u.size and (u.mean() > 0.2 or (V[max(0, int(y - d * 0.9)):max(0, int(y - d * 0.35)),
                                                         max(0, int(x - d * 0.6)):int(x + d * 0.6)] < 120).mean() > 0.3)
        if r.size and r.mean() > 0.35 and hair_or_skin:      # skin below, and skin, brow or hair above (not a mug)
            out.append((x, y, d))
    return out


def face_box(x, y, d):
    return (x - d * 1.15, y - d * 0.9, x + d * 1.15, y + d * 1.3)


def in_dead(box):
    x0, y0, x1, y1 = box
    return y1 > 720 or (x1 > 470 and y1 > 380 and y0 < 860)


def gate():
    faults, tiles = [], []
    t = 0.0
    for sid, beat, t0, t1, made, act, react, lines, texts in SHOTS:
        if abs(t0 - t) > 1e-6:
            faults.append(f"{sid}: starts {t0}, the shot before ends {t}")
        t = t1
        if not act or not react:
            faults.append(f"{sid}: G2 needs an action and a reaction")
        for lid, on in lines:
            l = LINES[lid]
            if not (t0 - 1e-6 <= l["start"] and l["end"] <= t1 + 0.05):
                faults.append(f"{sid}: line {lid} {l['start']}-{l['end']} is outside the shot {t0}-{t1}")
        img = cv2.resize(cv2.imread(f"{KEYS}/{sid}.png"), (540, 960), interpolation=cv2.INTER_AREA)
        v = img.copy()
        for f in eyes(img):
            if any(abs(f[0] - x) < 6 and abs(f[1] - y) < 6 for (x, y), _ in NOT_A_FACE.get(sid, [])):
                cv2.circle(v, (int(f[0]), int(f[1])), 10, (128, 128, 128), 2)
                continue
            b = face_box(*f)
            bad = in_dead(b)
            if bad:
                faults.append(f"{sid}: a face at ({f[0]:.0f}, {f[1]:.0f}) is in a dead zone")
            cv2.rectangle(v, (int(b[0]), int(b[1])), (int(b[2]), int(b[3])), (0, 0, 255) if bad else (0, 200, 0), 2)
        for x0, y0, x1, y1 in texts:
            b = (x0 / 2, y0 / 2, x1 / 2, y1 / 2)
            bad = in_dead(b)
            if bad:
                faults.append(f"{sid}: text box {b} is in a dead zone")
            cv2.rectangle(v, (int(b[0]), int(b[1])), (int(b[2]), int(b[3])), (0, 0, 255) if bad else (255, 160, 0), 2)
        cv2.line(v, (0, 720), (540, 720), (255, 0, 255), 2); cv2.rectangle(v, (470, 380), (539, 860), (255, 0, 255), 2)
        lab = np.full((40, 540, 3), 255, np.uint8)
        cv2.putText(lab, f"{sid}  {t0:.1f}-{t1:.1f}" + ("  [eye: " + UNMEASURED[sid][:28] + "]" if sid in UNMEASURED else ""),
                    (6, 28), 0, 0.6, (0, 0, 0), 2)
        tiles.append(cv2.resize(np.vstack([lab, v]), (270, 500), interpolation=cv2.INTER_AREA))
    if abs(t - T["length_s"]) > 1e-6:
        faults.append(f"the shots end at {t}, the film at {T['length_s']}")
    spoken = {lid for s in SHOTS for lid, _ in s[7]}
    for lid in LINES:
        if lid not in spoken:
            faults.append(f"line {lid} is in no shot")
    beats = {b["beat"] for b in T["beats"]}
    for b in beats - {s[1] for s in SHOTS}:
        faults.append(f"beat {b} has no shot")
    while len(tiles) % 10:
        tiles.append(np.full_like(tiles[0], 240))
    cv2.imwrite("/home/claude/out/e01_scenes_gate_v1.png",
                np.vstack([np.hstack(tiles[i:i + 10]) for i in range(0, len(tiles), 10)]))
    return faults


if __name__ == "__main__":
    if "--build" in sys.argv:
        sys.argv = [sys.argv[0]]
        import e01_board
        e01_board.build_v2()
    f = gate()
    print("\n".join(f) if f else "E01 scenes gate: clean")
    sys.exit(1 if f else 0)
