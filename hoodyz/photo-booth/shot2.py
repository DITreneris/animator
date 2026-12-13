"""Photo Booth, shots 2a/2b (Tomas A, 12 Dec: MY AI's neck telescopes, an episode-only drawing; myai.py untouched).
2a: Hoody kneels up on the bench, chin up, taller than the robot (raised, his legs hidden behind the bench top);
    MY AI's head rises on a telescoping neck past his. stage 'a1': on its toes, the neck just out; 'a2': the neck up.
    python3 shot2.py -> stills/s2a1.png, s2a2.png"""
import os, sys, math, importlib.util, cairo
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('f0', os.path.join(HERE, 'frame0.py')); F = importlib.util.module_from_spec(spec); spec.loader.exec_module(F)
A = F.A; W, H = F.W, F.H
from kit import INK, WHITE, NAVY, fs, ell, rr, limb

KNEEL = 120                                   # he kneels up: 120 px taller
def robot_neck(c, lift, toes=0.0, eye='happy', k=1.0, to=None):
    """F.robot's seated MY AI on a layer; the head (above the neck line) lifted by `lift` px on a telescoping neck of
    three nested white tubes; toes: the whole robot up a little (it rises on its toes first)."""
    lay = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); l = cairo.Context(lay)
    l.set_line_cap(cairo.LINE_CAP_ROUND); l.set_line_join(cairo.LINE_JOIN_ROUND)
    F.robot(l, 0, 0.0, eye)
    gy = F.SEAT - 30 + 60 * F.AS; s = F.AS
    neck_y = gy - 280 * s + (A.NECK[1] + 3) * s             # just under the head's bottom edge (head: local -95..85)
    up = toes * 24
    c.save(); c.translate(0, -up)
    c.save(); c.rectangle(0, neck_y, W, H); c.clip(); c.set_source_surface(lay); c.paint(); c.restore()     # body
    if lift > 0:                                              # the neck: three nested tubes, widest at the bottom
        segs = 3; seg = lift / segs
        for i in range(segs):
            wdt = (46 - 9 * i) * s / 2; y1 = neck_y - i * seg + 6; y0 = y1 - seg - 10
            rr(c, F.AX - wdt, y0, 2 * wdt, y1 - y0, 10); fs(c, WHITE, 6)
            c.move_to(F.AX - wdt + 6, y0 + 14); c.line_to(F.AX + wdt - 6, y0 + 14); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    top = gy - 280 * s                                        # the head's own outline as the clip (no body slivers)
    if k != 1.0 or to:                                        # 2b: one neck tube from the body up to the big head's bottom
        hb = to[1] + 88 * s * k
        if hb < neck_y: rr(c, F.AX - 18 * s, hb - 20, 36 * s, neck_y - hb + 30, 10); fs(c, WHITE, 6)
    c.save()
    if k != 1.0 or to:                                        # 2b: the head comes at the lens: k times, centred on `to`
        hc = (F.AX, top - lift - 5 * s); to = to or hc
        c.translate(*to); c.scale(k, k); c.translate(-hc[0], -hc[1])
    c.translate(0, -lift); c.new_path()
    c.rectangle(0, 0, W, top - 95 * s)                                                        # the antenna
    rr(c, F.AX - 113 * s, top - 100 * s, 226 * s, 190 * s, 82 * s)                            # the head, with its outline
    for q in (-1, 1): c.new_sub_path(); c.save(); c.translate(F.AX + q * 110 * s, top); c.scale(27 * s, 43 * s); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.clip(); c.set_source_surface(lay); c.paint(); c.restore()  # head
    c.restore()

HEM = 1362                                    # his hoodie's hem when kneeling (measured, 13 Dec)
def hoody_kneel(c, expr='confident', dx=0.0, dy=0.0):
    """Kneeling up on the bench. 13 Dec (audit: 'knees read as feet'): the seated knees are cut at the hem; his thighs go
    straight down behind the seat's front edge (upright, kneeling), and the arm round MY AI drops behind its body."""
    if HEM - 90 + dy < F.SEAT_TOP:                                             # the thighs, under the hoodie (none while he is
        for x0 in (188, 352):                                                  # still below the bench's top, climbing)
            rr(c, x0 + dx, HEM - 90 + dy, 118, F.SEAT_TOP + 8 - (HEM - 90 + dy) + 4, 20); fs(c, F.R.JEANS, 8)
    c.save(); c.rectangle(0, 0, W, min(HEM + 4 + dy, F.SEAT_TOP + 8)); c.clip(); c.translate(dx, -KNEEL + dy); F.hoody(c, 0, 0.0, expr, back_drop=70); c.restore()   # clip: rising from BEHIND the bench (13 Dec)

def shot2b(flash=0.0):
    """2b (80-96), Tomas A 12 Dec: the photo freezes on 2a2 itself: the head up on its visible three-tube neck, its real
    size (a 1.55x head 'at the lens' read as floating, the body staying put). The photo's own tight crop is what fills it
    with the head (exterior.photo 2). flash: the white overlay of the flash frames."""
    surf = shot2('a2')
    if flash: c = cairo.Context(surf); c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, 1, flash); c.fill()
    return surf

def shot2(stage='a2', lift=None, toes=1.0, enter=0.0, expr=None, climb=None, body=True, rise=0.0):
    """Film (rough cut): lift/toes/enter/expr override the stage's key values; enter 1 = he is still off the left edge."""
    F.BOXES.clear(); F.STORY.clear()
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    F.booth_set(c); F.bench(c)
    if climb:                                                                  # grill 13 Dec, 4A: he climbs back in, hand first:
        k = climb; hx_, hy_ = 120, F.SEAT_TOP - 10 + 60 * (1 - k)                # his hand grabs the bench's edge from the left,
        limb(c, [(-80, hy_ + 150), (hx_ - 40, hy_ + 18)], 44 * F.S, NAVY)      # the body follows (drawn over it)
        F.canon_hand(c, 'quiet', (hx_, hy_), (.93, .37), 1, w=56 * F.S)
    if body: hoody_kneel(c, expr or ('confident' if stage == 'a1' else 'shock'), dx=-520 * enter, dy=90 * enter + rise)
    robot_neck(c, (0 if stage == 'a1' else 360) if lift is None else lift, toes=toes)
    F.topbar(c, 'ITS PHOTO')
    return surf

if __name__ == '__main__':
    out = os.path.join(HERE, 'stills')
    for st in ('a1', 'a2'): shot2(st).write_to_png(os.path.join(out, 's2' + st + '.png')); print('s2' + st)
    shot2b().write_to_png(os.path.join(out, 's2b.png')); print('s2b')

# ---------------- 3a (96-140): he squeezes in face-first between MY AI and the lens; MY AI pulls the side curtain across ----
import shot3 as S3_
sys.path.insert(0, os.path.join(HERE, '..', 'perfect-date', 'characters')); import myai_claw as CL
def curtain_at(c, t):
    """The side drape pulled in from the left: t 0 = at the frame's edge, 1 = where 3b has it (shot3.EDGE)."""
    edge = lambda y: 40 + (S3_.EDGE(y) - 40) * t
    F.pleated(c, lambda y: -20, edge, 0, H + 30, 7, lw=8, hem=False)      # grill 12 Dec: they re-flow as it is pulled
    return edge

def _trim(pts, frac):
    """The polyline pts cut at `frac` of its length (the telescoping arm coming out of its shoulder)."""
    L = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:])]; goal = sum(L) * frac; out = [pts[0]]
    for (a, b), l in zip(zip(pts, pts[1:]), L):
        if goal >= l: out.append(b); goal -= l
        else: out.append((a[0] + (b[0] - a[0]) * goal / l, a[1] + (b[1] - a[1]) * goal / l)); break
    return out

def myai_pulling(c, hand, part, reach=1.0):
    """F.robot's MY AI with its screen-left arm drawn by us up to `hand` (the curtain's edge): part 'body' (arm left out),
    then 'arm' (the two rig bones and its mitt, drawn last: it pulls the drape from in front of him and of the drape)."""
    s = F.AS; gy = F.SEAT - 30 + 60 * s
    if part == 'body':
        A.myai(c, F.AX, gy, s, eye='happy', look=(-16, 0), arms=(None, 'hip')); return
    sh = (F.AX - A.SHOULDER[0] * s, gy - 280 * s + A.SHOULDER[1] * s)
    # Tomas A (12 Dec): the arm TELESCOPES like 2a's neck. Audit 12 Dec (A): it leaves ITS shoulder and rises up the right
    # side of his head (seen coming from the robot), over his head, and ends in MY AI's CLAW gripping the drape's edge
    # in front of the drape (the series prop myai_claw).
    p1 = (860, 740); p2 = (540, 470)                          # clear of his hair (top ~575, right ~800): over, not on it
    segs = {'arm_back': [((sh, p1), 1.05)], 'arm': [((p1, p2), .92), ((p2, (hand[0] + 50, hand[1])), .82)]}[part]
    if reach < 1.0:                                                            # film: the arm still telescoping out
        full = [sh, p1, p2, (hand[0] + 50, hand[1])]; tr = _trim(full, max(.02, reach)); ks = (1.05, .92, .82)
        segs_all = [((a, b), ks[i]) for i, (a, b) in enumerate(zip(tr, tr[1:]))]
        segs = segs_all[:1] if part == 'arm_back' else segs_all[1:]
        if part == 'arm' and not segs: return
        end = tr[-1]
    for (a0, a1), k in segs:
        wdt = A.ARM_W * s * k
        for wd, col in ((wdt + 14, INK), (wdt, WHITE)):
            c.new_path(); c.move_to(*a0); c.line_to(*a1); c.set_source_rgb(*col); c.set_line_width(wd); c.set_line_cap(1); c.stroke()
        L = math.hypot(a1[0] - a0[0], a1[1] - a0[1]); ux, uy = (a1[0] - a0[0]) / L, (a1[1] - a0[1]) / L
        for j in (1, 2):                                                       # the tubes' rims
            mx, my = a0[0] + ux * L * j / 3, a0[1] + uy * L * j / 3
            c.new_path(); c.move_to(mx - uy * wdt / 2, my + ux * wdt / 2); c.line_to(mx + uy * wdt / 2, my - ux * wdt / 2)
            c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    if part == 'arm_back': return
    if reach < 1.0:
        for q in tr[1:-1]: ell(c, q[0], q[1], A.ARM_W * s * .6, A.ARM_W * s * .6); fs(c, WHITE, 6)
        a0, a1 = tr[-2], tr[-1]; ang = math.atan2(a1[1] - a0[1], a1[0] - a0[0]) + math.pi
        CL.draw(c, end[0], end[1], ang + math.pi, s * .95, 1.0, gap=12); return                  # the claw open, on its way
    for q in (p1, p2): ell(c, q[0], q[1], A.ARM_W * s * .6, A.ARM_W * s * .6); fs(c, WHITE, 6)   # the joints
    CL.draw(c, hand[0] + 50, hand[1], math.pi, s * .95, 0, gap=12)                               # the claw ON the edge

def hoodie_close(c, x, y):
    """His hoodie at close range under the big head: the shoulder line, the hood round the neck, the drawstrings."""
    c.new_path(); c.move_to(x - 300, H + 40); c.curve_to(x - 300, y + 330, x - 250, y + 250, x - 120, y + 230)
    c.line_to(x + 120, y + 230); c.curve_to(x + 250, y + 250, x + 300, y + 330, x + 300, H + 40); c.close_path(); fs(c, F.NAVY, 8)   # to the frame's bottom (audit)
    ell(c, x, y + 236, 150, 46); c.set_source_rgb(*F.hx('121a30')); c.fill()                     # the hood, bunched
    for q in (-1, 1):
        c.move_to(x + q * 34, y + 270); c.line_to(x + q * 30, y + 360); c.set_source_rgb(*WHITE); c.set_line_width(9); c.set_line_cap(1); c.stroke()

def shot3a(stage='1', t=None, push=1.0, reach=1.0, expr=None):
    """3a1: his face pushed in at the lens (big), MY AI's arm up over him to the drape's edge; 3a2: the drape pulled most
    of the way (on to 3b's line), his face behind it but one eye, MY AI still holding the edge."""
    F.BOXES.clear(); F.STORY.clear()
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    F.booth_set(c); F.bench(c)
    t = (.22 if stage == '1' else .9) if t is None else t
    hx_, hy_ = 470, 1010                                        # his face, close to the lens: 1.35x his frame-0 head
    hx_, hy_ = hx_ + (1 - push) * 260, hy_ + (1 - push) * 330; hk = 1.35 - (1 - push) * .35   # film: he pushes in
    edge = lambda y: 40 + (S3_.EDGE(y) - 40) * t
    hand = (edge(470) + 20, 470)
    myai_pulling(c, hand, 'body')
    if reach > 0: myai_pulling(c, hand, 'arm_back', reach)                                    # up behind his head
    c.save(); c.translate(hx_, hy_); c.scale(hk / 1.35, hk / 1.35); c.translate(-hx_, -hy_)
    hoodie_close(c, hx_, hy_)                                                                 # his shoulders, close
    KY = F.C.K                                                 # chars' kit: where the 'young' era is registered (regress loads another kit first)
    KY.hoodyz_head(c, hx_, hy_, F.S * 1.35, era='young', expr=expr or ('forced' if stage == '1' else 'shock'), gaze=0)
    c.restore()
    curtain_at(c, t)
    if reach > 0: myai_pulling(c, hand, 'arm', reach)                                         # over him and the drape
    F.topbar(c, 'ITS PHOTO')
    return surf

if __name__ == '__main__':
    for st in ('1', '2'): shot3a(st).write_to_png(os.path.join(HERE, 'stills', 's3a' + st + '.png')); print('s3a' + st)
