"""Nobody's arm goes through a sheet or through another person's arm (31 Dec, Tomas: "ranka kiaurai popieriu").

Why no gate stopped 15b's 6.4 (Don's arm through the page Pam holds): da_hand_gate's page says solid(...) is "the rects nothing may
pass through", but its check() reads SOLIDS for shoes and the robot only, and the page was declared a prop; its CROSS compares the two
arms of ONE person; da_hold_gate looks at the holder's own hand; da_arm_gate measures lengths and elbows. Each said "clean".

What is measured, in the drawing's own pixels: every painted sleeve (da_canon_arms.sleeve: shoulder, elbow, cuff, and the hand past it)
and every printed page (da_props.minutes, with its turn), then only geometry. The drawing ORDER is not asked: an arm that reaches across a
sheet is a fault in front of it as well as behind it.
  THROUGH  a reaching arm of someone who does not hold the page crosses it for more than 6 units
  OWN      the holder's sleeve (not the hand) lies on the page for more than 14 units
  ARMS     arms of two people touch or cross, with their thickness, the bent ones AND the hanging ones (31 Dec, second round: Don's reach
           over Pam's hanging arm passed, because arms at rest were not in the list), and the thing in the hand counts as the hand
  OWNER    the page is in nobody's hand, or in another hand than the film's list says (OWNER, one line per shot)
  COVERS   a hanging arm runs under the page and its hand comes out below it
  AIR      the holder's hand does not touch the page
  NOT MEASURED  a page, or an arm, that the list promises and the drawing has not: a fault, never a pass
Not seen here (say it): Father's, Mom's and the robot's arms, the plan on the desk (hands lie on it on purpose), hands without a sleeve."""
import math

OWNER = {"6.1": "pam", "6.2": "pam", "6.4": "don", "6.5": None, "6.7": None, "6.8": "don", "7.2": "pam"}   # who has the minutes, shot by shot
ARMS, PAGES, REST, ON, NO = {}, [], {}, [False], [0]


def install():
    import da_canon_arms as CA
    import da_layouts as L
    if ON[0]:
        return
    ON[0] = True
    s0, m0, l0 = CA.sleeve, L.dpr.minutes, CA.lay

    def big(k):
        try:
            return k.c.get_target().get_width() > 100
        except Exception:
            return True

    def sleeve(k, S_, el, W_, wr, col, crease=True):
        if CA.CUR[0] and big(k):
            t_ = k.c.get_target(); SIZE[:] = [t_.get_width(), t_.get_height()]
            m = k.c.get_matrix(); z = math.hypot(m.xx, m.yx); n = math.dist(el, W_) or 1
            tip = (W_[0] + (W_[0] - el[0]) / n * 20, W_[1] + (W_[1] - el[1]) / n * 20)
            ARMS[CA.CUR[0]] = [m.transform_point(*p) for p in (S_, el, W_, tip)] + [z]
        return s0(k, S_, el, W_, wr, col, crease)

    def minutes(k, x, y, s=1.0, ang=0.0):
        if big(k):
            m = k.c.get_matrix(); ca, sa = math.cos(ang), math.sin(ang)
            PAGES[:] = [([m.transform_point(x + a * 40 * s * ca - b * 60 * s * sa, y + a * 40 * s * sa + b * 60 * s * ca) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], math.hypot(m.xx, m.yx), 1)]
        return m0(k, x, y, s, ang)

    def lay(k, who, pose, side, sx, sy, *a, **kw):
        if pose == "rest" and big(k):
            m = k.c.get_matrix(); REST_Z[0] = math.hypot(m.xx, m.yx); REST[(who, side)] = ([m.transform_point(sx + side * u * 14, sy + u * 112) for u in (0, 1)], bool(PAGES))
        return l0(k, who, pose, side, sx, sy, *a, **kw)
    c0 = CA.chand

    def chand(k, hx, hy, w, skin, seed, d, side):
        if big(k):
            m = k.c.get_matrix(); z = math.hypot(m.xx, m.yx); n = math.hypot(*d) or 1; u = (d[0] / n, d[1] / n)
            ARMS[("client", 1 if hx > 0 else -1)] = [m.transform_point(hx + u[0] * q, hy + u[1] * q) for q in (-46, -23, 0, 24)] + [z]
        return c0(k, hx, hy, w, skin, seed, d, side)
    CA.sleeve, L.dpr.minutes, CA.lay, CA.chand = sleeve, minutes, lay, chand


def reset():
    ARMS.clear(); REST.clear(); del PAGES[:]


def _inside(p, Q):
    s = [(b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]) for a, b in zip(Q, Q[1:] + Q[:1])]
    return all(v > 0 for v in s) or all(v < 0 for v in s)


def _on(pts, Q):
    """how long (pixels) the line lies inside the page"""
    n = 0.0
    for a, b in zip(pts, pts[1:]):
        d = math.dist(a, b); N = max(2, int(d)); n += d / N * sum(_inside((a[0] + (b[0] - a[0]) * (i + .5) / N, a[1] + (b[1] - a[1]) * (i + .5) / N), Q) for i in range(N))
    return n


def _x(a, b, c, d):
    o = lambda p, q, r: (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
    return o(a, b, c) * o(a, b, d) < 0 and o(c, d, a) * o(c, d, b) < 0


def check(sid, owner="list"):
    out = []; own = OWNER.get(sid) if owner == "list" else owner
    for Q, z, *_ in PAGES:                                   # a hanging arm under the page's edge, its hand out below: read as "through" as well
        for w, (A, over) in REST.items():
            n = _on(A, Q) / z
            if n > 22 and not over:
                out.append("COVERS the page hides %s's hanging %s arm, %.0f of it, the hand comes out under it" % (w[0], "left" if w[1] < 0 else "right", n))
    if not ARMS:                                             # (all arms at rest)
        return out + (["NOT MEASURED: no bent arm in this drawing"] if own else [])
    if own and not PAGES:
        out.append("NOT MEASURED: %s should hold the page, there is none" % own)
    for Q, z, *_ in PAGES:
        if own is None:
            out.append("OWNER a page in the picture that the list does not have")
        c = lambda A: min(math.dist(A[2], q) for q in [(Q[i][0] + (Q[(i + 1) % 4][0] - Q[i][0]) * u / 8, Q[i][1] + (Q[(i + 1) % 4][1] - Q[i][1]) * u / 8) for i in range(4) for u in range(8)])
        h = min(ARMS, key=lambda w: c(ARMS[w]) - (20 * z if w[0] == own else 0))
        if own and (h[0] != own or c(ARMS[h]) > 34 * z):
            out.append("OWNER the page is by %s's hand (%.0f away), the list says %s" % (h[0], c(ARMS[h]) / z, own))
        H = ARMS[h]; gap = min((0 if _inside(p, Q) else c([0, 0, p])) for p in [(H[2][0] + (H[3][0] - H[2][0]) * u / 6, H[2][1] + (H[3][1] - H[2][1]) * u / 6) for u in range(7)]) / z
        if own and gap > 7:
            out.append("AIR the hand that holds the page is %.0f away from it" % gap)
        for w, A in ARMS.items():
            n = _on(A[:3] if w == h else A[:4], Q) / z
            if w == h and n > 14:
                out.append("OWN %s's sleeve lies on the page, %.0f" % (w[0], n))
            if w != h and n > 6 and w[0] != h[0]:
                out.append("THROUGH %s's %s arm crosses the page, %.0f" % (w[0], "left" if w[1] < 0 else "right", n))
    return out + limbs(sid)


HALF = 7.5                                                   # half a sleeve
BY = {("7.2", "pam", "don"): "she walks past in front of him: her whole body covers him, nobody reaches"}


def _seg(a, b, c, d):
    if _x(a, b, c, d):
        return 0.0
    def pt(p, q, r):
        L2 = (r[0] - q[0]) ** 2 + (r[1] - q[1]) ** 2 or 1; t = max(0, min(1, ((p[0] - q[0]) * (r[0] - q[0]) + (p[1] - q[1]) * (r[1] - q[1])) / L2)); return math.hypot(p[0] - q[0] - t * (r[0] - q[0]), p[1] - q[1] - t * (r[1] - q[1]))
    return min(pt(a, c, d), pt(b, c, d), pt(c, a, b), pt(d, a, b))


def limbs(sid):
    """any two people's arms nearer than their own thickness"""
    out = []; L = {w: (A[:4], A[4]) for w, A in ARMS.items()}
    for w, (A, _o) in REST.items():
        L.setdefault(w, (A, REST_Z[0]))
    W = sorted(L)
    for i, a in enumerate(W):
        for b in W[i + 1:]:
            if a[0] == b[0] or (sid, a[0], b[0]) in BY or (sid, b[0], a[0]) in BY:
                continue
            (A, za), (B, zb) = L[a], L[b]
            if HID and (sid, a) in HID: A = A[:2]              # (behind the plan from the elbow on: nothing of it is seen)
            if HID and (sid, b) in HID: B = B[:2]
            A, B = _vis(A), _vis(B)
            if len(A) < 2 or len(B) < 2:
                continue
            ext = lambda w: HELD.get(w[0], 0) if w in ARMS else 0
            if ext(a) and len(A) > 3:
                n = math.dist(A[-2], A[-1]) or 1; A = A + [tuple(p + (p - q) / n * ext(a) * za for p, q in zip(A[-1], A[-2]))]
            if ext(b) and len(B) > 3:
                n = math.dist(B[-2], B[-1]) or 1; B = B + [tuple(p + (p - q) / n * ext(b) * zb for p, q in zip(B[-1], B[-2]))]
            d = min(_seg(p, q, r, s) for p, q in zip(A, A[1:]) for r, s in zip(B, B[1:])) / za
            if d < 2 * HALF - 2:
                out.append("ARMS %s's %s arm on %s's %s arm (%.0f between the bones, %.0f needed)" % (a[0], "left" if a[1] < 0 else "right", b[0], "left" if b[1] < 0 else "right", d, 2 * HALF - 2))
    return out


HID = set()


def _vis(P):
    """the part of an arm inside the picture (a close shot shows no more)"""
    Q = [(a[0] + (b[0] - a[0]) * u / 12, a[1] + (b[1] - a[1]) * u / 12) for a, b in zip(P, P[1:]) for u in range(13)]
    return [q for q in Q if -4 <= q[0] <= SIZE[0] + 4 and -4 <= q[1] <= SIZE[1] + 4]


SIZE = [540, 960]
REST_Z, HELD = [1.0], {}                                     # HELD: who -> how far a held thing reaches past the fingers, in units
