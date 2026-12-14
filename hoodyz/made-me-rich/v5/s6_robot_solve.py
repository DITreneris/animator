"""Stage 6, robot arm v2 (Tomas 13 Dec: "the arm reads as a gripper fixed to its face"): solve MY AI's place, lean and arm
for frame 0 so that the arm reads as an arm.

  - the shoulder shows: it stands clear of the pig's outline (ears included) by the arm's width
  - the elbow is a real bend (inner angle 80-140 deg), below the shoulder->hand line and away from the face
  - the hand (its round end) is clear of the head by a visible gap
  - the short pincer (P.pincer, 34 units) holds the bill's top edge where the long claw did: the grip point, and so the
    bill and the loop seam, stay where they are
MY AI may lean toward the pig (rot, the rig's tip about its feet, up to 17 deg): its arm cannot reach the slot from
beside the pig's ears standing upright (shoulder to grip > 2 x 65 px).
  python3 s6_robot_solve.py      prints the best few and writes stage6/robot_v2_candidates.png"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import cairo
import g2, g4
import props as P

AI, AS = g2.AI, g2.AS
W, H = 1080, 1920
PINCER = 34                      # local units: the new short pincer, hand centre to fingertips


def world(rx, rgy, rot, lx, ly):
    X, Y = lx * AS, -280 * AS + ly * AS
    return (rx + math.cos(rot) * X - math.sin(rot) * Y, rgy + math.sin(rot) * X + math.cos(rot) * Y)


def joints(rx, rgy, rot, pose, q=-1):
    (sx, sy), (ex, ey), (hx_, hy), _ = AI.arm_points(q, pose)
    return world(rx, rgy, rot, sx, sy), world(rx, rgy, rot, ex, ey), world(rx, rgy, rot, hx_, hy)


def pig_mask(px, py):
    M = cairo.ImageSurface(cairo.FORMAT_A8, W, H); c = cairo.Context(M); P.piggy_bank(c, px, py, g2.PIG_K); return M


def covered(M, p, r):
    """True if any point of the circle (p, r) lies on the pig."""
    d = M.get_data(); st = M.get_stride()
    for k in range(16):
        a = 2 * math.pi * k / 16
        for rr in (0, r * .5, r):
            x, y = int(p[0] + rr * math.cos(a)), int(p[1] + rr * math.sin(a))
            if 0 <= x < W and 0 <= y < H and d[y * st + x] > 40: return True
    return False


def inner(sh, el, hd):
    a = math.atan2(sh[1] - el[1], sh[0] - el[0]); b = math.atan2(hd[1] - el[1], hd[0] - el[0])
    return abs(math.degrees((a - b + math.pi) % (2 * math.pi) - math.pi))


def solve(px, py, grip, top, x1, face_gap=150, keep=5):
    """Every (rx, rot, pose) whose hand reaches grip - PINCER (the pincer points down the bill), scored."""
    M = pig_mask(px, py); tgt = (grip[0], grip[1] - PINCER * AS); arm_r = (AI.ARM_W / 2 + 6) * AS; out = []
    rgy = top + 4
    for rx in range(int(grip[0]) + 120, min(int(x1) - 30, int(grip[0]) + 300), 4):
        for rot_d in range(0, -18, -1):
            rot = math.radians(rot_d)
            best = None
            for a1 in range(30, 166, 2):
                for a2 in range(-140, 141, 2):
                    if abs(a2) < 30: continue
                    sh, el, hd = joints(rx, rgy, rot, (a1, a2)); d = math.hypot(hd[0] - tgt[0], hd[1] - tgt[1])
                    if d > 3: continue
                    if best is None or d < best[0]: best = (d, (a1, a2), sh, el, hd)
                    # keep scanning: several poses may reach; score them below
                    sc = score(M, rx, rgy, rot, (a1, a2), sh, el, hd, arm_r, face_gap)
                    if sc is not None: out.append((sc, rx, rot_d, (a1, a2), sh, el, hd, d))
    out.sort(key=lambda t: t[0])
    picked = []
    for o in out:                                                   # distinct places
        if all(abs(o[1] - p[1]) > 12 or abs(o[2] - p[2]) > 3 for p in picked): picked.append(o)
        if len(picked) == keep: break
    return picked


def score(M, rx, rgy, rot, pose, sh, el, hd, arm_r, face_gap):
    if covered(M, sh, arm_r): return None                           # the shoulder must show
    ang = inner(sh, el, hd)
    if not 80 <= ang <= 140: return None                            # a real elbow
    vx, vy = hd[0] - sh[0], hd[1] - sh[1]; t = ((el[0] - sh[0]) * vx + (el[1] - sh[1]) * vy) / (vx * vx + vy * vy)
    ly = sh[1] + t * vy
    if el[1] < ly + 8: return None                                  # the elbow below the shoulder->hand line
    fc = world(rx, rgy, rot, 0, 6)
    gh = math.hypot(hd[0] - fc[0], hd[1] - fc[1]) / AS; ge = math.hypot(el[0] - fc[0], el[1] - fc[1]) / AS
    if gh < face_gap or ge < face_gap: return None                  # a visible gap between hand / elbow and the face
    return abs(rot) * 40 + abs(ang - 110) * .3 - min(gh, 200) * .05   # upright first, a clear right-ish angle, the hand well off the face


if __name__ == '__main__':
    g4.master(lambda: g2.panel_A('slot'))
    (d, rx0, pose0, hp0), rgy, slot, kb = g2.ROBOT_A[0]
    D = g2.SC.DESK; px = slot[0] + 16 * g2.PIG_K; py = slot[1] + 70 * g2.PIG_K
    grip = (slot[0], slot[1] - 110 * kb + 6)
    print('grip', [round(v) for v in grip], 'old hand', [round(v) for v in hp0], 'desk x1', D['x1'])
    res = solve(px, py, grip, D['top'], D['x1'])
    for r in res: print('score %.1f rx %d rot %d deg pose %s shoulder %s elbow %s hand %s' % (r[0], r[1], r[2], r[3], [round(v) for v in r[4]], [round(v) for v in r[5]], [round(v) for v in r[6]]))
