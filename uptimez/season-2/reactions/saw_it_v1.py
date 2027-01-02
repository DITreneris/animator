"""Season 2 reaction library: the 'I saw it' rows for Pam and Sofía (eyes plan §6: one face each x ON / TO / BACK; D59).
Faces from the libraries (Tomas 2 Jan, faces v2 "darom"):
  Sofía, route B: 361 LISTENING -> 368 IS THAT...? -> 371 POKER FACE (sofia_faces_s2; 368's parameters read off its
  Gemini cut), the gaze turned to the shot's side.
  Pam, her rig's own faces (her Gemini library has one deadpan face): neutral -> peer (over the glasses) -> stare.
Drawn like reaction_library_v2's close-ups (eyes_test_v1's room, the watcher behind the raised blinds at the Client's
mark, his close framing) and measured by eyes plan §3 on the drawn pixels: each pupil is found as what changes
between the face looking ahead and the face looking where the state looks.

  close(who, state, side="left", glass=True) -> 1080 x 1920 BGR      who: "pam" | "sofia"; state: "ON" | "TO" | "BACK"
  measure(who, state, side="left") -> per eye: offset / eye half-width, offset in px on the 270 tile
  python3 saw_it_v1.py <out dir>
"""
import copy, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "split"), os.path.join(HERE, "..", "characters"), os.path.join(HERE, "..", "..", "src")]
_argv = sys.argv[:]; sys.argv = [sys.argv[0], "/tmp/_saw_unused"]
import eyes_test_v1 as E
sys.argv = _argv
import cv2, numpy as np
import sofia_s2 as SS, sofia_faces_s2 as SF
SF.install()
import pam_mf as PM
import reaction_library_v2 as RL

HEAD = RL.HEAD
WHO = {"pam": dict(x=806, s=0.28, base_head=-272.0), "sofia": dict(x=806, s=0.28, base_head=-290.0)}
CAM = (806, 233, 8.2)                                   # reaction_library_v2's close framing at this mark

SOFIA = {"ON": 361, "TO": 368, "BACK": 371}
SF.FACES.setdefault(368, {'name': 'IS THAT...?', 'lids': (0.0, 0.0), 'pupil': 4.2, 'look': (1.3, 0.9), 'closed': None,
                          'brows': ((-29, -26, 6), (-21, -21, 1)), 'mouth': ('o', 6, 0, 0, 0, 0)})   # read off cut/368.png
SOFIA_LOOK = {"ON": (-1.6, 0.0), "TO": (-1.3, 0.9), "BACK": (-1.6, 0.0)}
PAM = {"ON": ("neutral", (-1.6, 0.0)), "TO": ("peer", (-1.0, 0.6)), "BACK": ("stare", (-1.6, 0.0))}
PEER_BROW_DROP = 0.0        # kept at canon (Tomas 2 Jan, A): brows under the fringe read as surprise; dropping them hit the eyes
_N = [0]


def _sofia_face(state, look):
    P = copy.deepcopy(SF.FACES[SOFIA[state]])
    if state == "TO":                                     # 368 mirrored with the gaze: the arched brow on the look's side
        P["brows"] = (P["brows"][1], P["brows"][0]) if look[0] < 0 else P["brows"]
    P["look"] = look
    _N[0] += 1; n = 9000 + _N[0]
    SF.FACES[n] = P
    if SF.F(n) not in SF.sfs.FS_FACES:
        SF.sfs.FS_FACES = tuple(SF.sfs.FS_FACES) + (SF.F(n),)
    return SF.F(n)


def _draw(who, state, side, look_override=None):
    w = WHO[who]
    def watcher(k, who_, state_, var):
        s = w["s"]; feet = HEAD - w["base_head"] * s
        if who == "pam":
            face, look = PAM[state]
            look = look_override if look_override is not None else ((-look[0], look[1]) if side == "right" else look)
            if look_override is not None and face == "peer":
                face = "neutral"                           # peer's gaze is built in: its 'ahead' reference is neutral
            if face != "peer" or not PEER_BROW_DROP:
                return PM.pam(k, w["x"], feet, s, "stand", face, look=look, badge=False)
            orig = PM._brows
            PM._brows = lambda c, x, y, l, r, w_=3.4: orig(c, x, y + PEER_BROW_DROP, l, r, w_)
            try:
                return PM.pam(k, w["x"], feet, s, "stand", face, look=look, badge=False)
            finally:
                PM._brows = orig
        look = SOFIA_LOOK[state]
        look = look_override if look_override is not None else ((-look[0], look[1]) if side == "right" else look)
        return SS.sofia(k, w["x"], feet, s, "stand", _sofia_face(state, look), (0, 0))
    keep_cam, keep_w = E.CAM, E.watcher
    E.CAM, E.watcher = CAM, watcher
    try:
        return E.render("client", "ON", "b")
    finally:
        E.CAM, E.watcher = keep_cam, keep_w


def close(who, state, side="left", glass=True):
    im = _draw(who, state, side)
    return RL._glass_over(im, "left") if glass else im


def measure(who, state, side="left"):
    """eyes plan §3 on the pixels: pupils = what differs between looking ahead and looking as the state looks"""
    a = _draw(who, state, side, look_override=(0.0, 0.0)).astype(int)
    b = _draw(who, state, side).astype(int)
    ga, gb = a.mean(2), b.mean(2)
    white_a = (a.min(2) > 225).astype(np.uint8)
    n, L, st, cen = cv2.connectedComponentsWithStats(white_a)
    cand = [i for i in range(1, n) if 300 < st[i, 4] < 60000 and 0.4 < st[i, 2] / st[i, 3] < 2.5]
    pairs = [(abs(st[i, 1] - st[j, 1]) + abs(st[i, 4] - st[j, 4]) / 50.0, i, j)      # the two eyes: a level, equal pair
             for ii, i in enumerate(cand) for j in cand[ii + 1:] if abs(st[i, 0] - st[j, 0]) > 40]
    eyes = list(min(pairs)[1:]) if pairs else []
    res = []
    for i in sorted(eyes, key=lambda i: st[i, 0]):
        x, y, ww, hh, _ = st[i]
        blob = (L == i).astype(np.uint8)
        cs, _ = cv2.findContours(blob, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        filled = np.zeros_like(blob); cv2.drawContours(filled, [cv2.convexHull(np.vstack(cs))], -1, 1, -1)   # hull: a pupil on the rim counts
        inner = cv2.erode(filled, np.ones((5, 5), np.uint8)).astype(bool)          # off the eye's own outline
        cen = []
        for g in (ga, gb):
            ys, xs = np.nonzero(inner & (g < 90))
            cen.append((xs.mean(), ys.mean()) if len(xs) > 5 else None)
        if None in cen:
            res.append(None); continue
        dx, dy = cen[1][0] - cen[0][0], cen[1][1] - cen[0][1]
        res.append((abs(dx) / (ww / 2.0), float(np.hypot(dx, dy)) * 270 / 1080, dx))
    return res


def continuity(who, frames=None):
    """costume gate: between the three states only the face may change (eyes, brows, lids, mouth). Every changed
    pixel must lie inside the face box built from the measured eyes; glasses, earrings, hair, collar never move."""
    frames = frames or {st: _draw(who, st, "left").astype(int) for st in ("ON", "TO", "BACK")}
    a = frames["ON"]
    white = (a.min(2) > 225).astype(np.uint8)
    n, L, st, _ = cv2.connectedComponentsWithStats(white)
    cand = [i for i in range(1, n) if 300 < st[i, 4] < 60000 and 0.4 < st[i, 2] / st[i, 3] < 2.5]
    pairs = [(abs(st[i, 1] - st[j, 1]) + abs(st[i, 4] - st[j, 4]) / 50.0, i, j)
             for ii, i in enumerate(cand) for j in cand[ii + 1:] if abs(st[i, 0] - st[j, 0]) > 40]
    _, i, j = min(pairs)
    x0, x1 = min(st[i, 0], st[j, 0]), max(st[i, 0] + st[i, 2], st[j, 0] + st[j, 2])
    y0, eh = min(st[i, 1], st[j, 1]), max(st[i, 3], st[j, 3])
    ew = (x1 - x0) / 2
    box = (int(x0 - 0.25 * ew), int(y0 - 1.3 * eh), int(x1 + 0.25 * ew), int(y0 + 3.2 * eh))
    bad = 0
    for k, b in frames.items():
        d = np.abs(b - a).max(2) > 40
        d[box[1]:box[3], box[0]:box[2]] = False
        bad = max(bad, int(d.sum()))
    return bad, box


def main(out):
    os.makedirs(out, exist_ok=True)
    rows, lines = [], []
    for who in ("pam", "sofia"):
        tiles = []
        for st in ("ON", "TO", "BACK"):
            im = close(who, st)
            m = measure(who, st)
            ok = all(r is not None and r[0] >= 0.40 and r[1] >= 4 and r[2] < 0 for r in m) and len(m) == 2
            txt = "  ".join("-" if r is None else "%.0f%% %.1fpx" % (r[0] * 100, r[1]) for r in m)
            lines.append("%s %s: %s  %s" % (who, st, txt, "PASS" if ok else "FAIL"))
            t = cv2.resize(im[200:1500], (300, 361), interpolation=cv2.INTER_AREA)
            t = cv2.copyMakeBorder(t, 44, 4, 4, 4, cv2.BORDER_CONSTANT, value=(255, 255, 255))
            cv2.putText(t, "%s %s" % (who, st), (6, 18), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1, cv2.LINE_AA)
            cv2.putText(t, "%s %s" % (txt, "PASS" if ok else "FAIL"), (6, 38), cv2.FONT_HERSHEY_SIMPLEX, 0.38,
                        (0, 120, 0) if ok else (0, 0, 200), 1, cv2.LINE_AA)
            tiles.append(t)
            cv2.imwrite(os.path.join(out, "saw_%s_%s.png" % (who, st)), im)
        rows.append(np.hstack(tiles))
    cv2.imwrite(os.path.join(out, "saw_it_v1_sheet.png"), np.vstack(rows))
    for who in ("pam", "sofia"):
        bad, box = continuity(who)
        lines.append("%s costume continuity (pixels changed outside the face box %s): %d  %s" % (who, box, bad, "PASS" if bad < 50 else "FAIL"))
    fr = {st: _draw("pam", st, "left").astype(int) for st in ("ON", "TO", "BACK")}          # plant: a collar button off in one state
    fr["BACK"] = fr["BACK"].copy(); fr["BACK"][1400:1440, 520:560] = 255
    lines.append("plant (a patch on the coat in one state): %s" % ("caught" if continuity("pam", fr)[0] >= 50 else "MISSED"))
    keep = dict(SOFIA_LOOK), dict(PAM)                     # plants: the gate must fail a weak look and a wrong side
    SOFIA_LOOK["ON"] = (-0.3, 0.0); weak = measure("sofia", "ON")
    PAM["ON"] = ("neutral", (1.6, 0.0)); wrong = measure("pam", "ON")
    SOFIA_LOOK.update(keep[0]); PAM.update(keep[1])
    bad1 = any(r is None or r[0] < 0.40 or r[1] < 4 for r in weak)
    bad2 = any(r is None or r[2] > 0 for r in wrong)
    lines.append("plant weak look (sofia -0.3): %s; plant wrong side (pam +1.6): %s" % ("caught" if bad1 else "MISSED", "caught" if bad2 else "MISSED"))
    open(os.path.join(out, "saw_it_v1_measure.txt"), "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "/tmp/saw")
