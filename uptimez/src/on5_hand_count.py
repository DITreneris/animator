"""Office Noir 5: count the hands each board draws (Tomas 30 Nov: "how many hands has Don?").

Spies on hands_ps.draw, maps every hand to frame pixels, groups hands drawn on the same spot (one wrist), and
reports per shot: draws, hands in frame, and any wrist with more than one hand that is not a known rim layer.
Run: python3 on5_hand_count.py  (exit 1 on a stacked wrist)."""
import sys
import traceback

import hands_ps as hp
import on5_board_b05 as b

W, H = 540, 960
LOG = []
_orig = hp.draw


def _spy(k, shape, x, y, w, *a, **kw):
    dx, dy = k.c.user_to_device(x, y)
    st = [f.name for f in traceback.extract_stack()[:-1] if "/src/" in f.filename and not f.filename.endswith("hands_ps.py")]
    owner = next((n for n in reversed(st) if n in ("santa", "cop", "don", "sofia", "father", "client", "mom", "pam",
                                                  "_gloved_arm", "heel", "doff")), st[-1] if st else "?")
    LOG.append(dict(shape=shape, x=dx, y=dy, w=w, owner=owner, rim=kw.get("rim", False), caller=st[-1] if st else "?"))
    return _orig(k, shape, x, y, w, *a, **kw)


SHOTS = [("5.4a", lambda o: b.shot54("a", o, 1)), ("5.4bx", lambda o: b.shot54("bx", o, 1)), ("5.4c", lambda o: b.shot54("c", o, 1)),
         ("5.5", lambda o: b.shot55(o, 1)), ("5.6b", lambda o: b.shot56(o, 1, "b")),
         ("5.7a", lambda o: b.shot57("a", o, 1)), ("5.7ax", lambda o: b.shot57("ax", o, 1)), ("5.7ay", lambda o: b.shot57("ay", o, 1)),
         ("5.7b", lambda o: b.shot57("b", o, 1)), ("5.7bx", lambda o: b.shot57("bx", o, 1)), ("5.7by", lambda o: b.shot57("by", o, 1)),
         ("5.8a", lambda o: b.shot58("a", o, 1)), ("5.8b", lambda o: b.shot58("b", o, 1)),
         ("5.9a", lambda o: b.shot59("a", o, 1)), ("5.9b", lambda o: b.shot59("b", o, 1)),
         ("5.10a", lambda o: b.shot510("a", o, 1)), ("5.10b", lambda o: b.shot510("b", o, 1)),
         ("5.10c", lambda o: b.shot510("c", o, 1)), ("5.10d", lambda o: b.shot510("d", o, 1)),
         ("6.2b", lambda o: b.shot62b(o, 1)),              # (before the door shots: it shares 5.9b's hand gate)
         ("6.1a", lambda o: b.shot510("61a", o, 1)), ("6.1b", lambda o: b.shot510("61b", o, 1)),
         ("6.2a", lambda o: b.shot510("62a", o, 1)), ("6.3", lambda o: b.shot510("63", o, 1)),
         ("7.1", lambda o: _s7("1", o)), ("7.2", lambda o: _s7("72", o)), ("7.3a", lambda o: _s7("3a", o)),
         ("7.3b", lambda o: _s7("3b", o)), ("7.4", lambda o: _s7("4", o)), ("7.5a", lambda o: _s7("5", o)),
         ("7.5b", lambda o: _s7("75", o)), ("0.0a", lambda o: _s7("0.0a", o)), ("0.0b", lambda o: _s7("0.0b", o))]


def _s7(beat, out):
    """Scene 7 and the loop's frame 0 with their approved flags (7 Dec polish)."""
    import on5_board_b00 as z
    b.V7FIX[0] = b.V7KEYS[0] = b.LEASH7[0] = True
    z.CU0[0] = (2.2, 230, 330); z.G75[0] = 1.06
    grey = b.SOFIA_GREY[0]; b.SOFIA_GREY[0] = False
    try:
        if beat == "72":
            return b.shot72(out, 1)
        if beat == "75":
            return z.shot75(out, 1)
        if beat.startswith("0."):
            return z.shot0(beat, out, 1)
        return b.shot7(beat, out, 1)
    finally:
        b.V7FIX[0] = b.V7KEYS[0] = b.LEASH7[0] = False
        z.CU0[0] = None; b.SOFIA_GREY[0] = grey


def main(only=None):
    hp.draw = _spy
    b.SOFIA_GREY[0] = True
    bad = 0
    for name, fn in SHOTS:
        if only and name not in only:
            continue
        LOG.clear()
        try:
            fn("/tmp/_count.png")
        except Exception as e:                                    # a shot that will not draw alone is reported, not hidden
            print("%-6s ERROR %s" % (name, str(e).splitlines()[0][:90]))
            continue
        groups = []
        for r in LOG:                                             # pixels at scale 1; one wrist = within 8 px
            for g in groups:
                if abs(g[0]["x"] - r["x"]) < 8 and abs(g[0]["y"] - r["y"]) < 8:
                    g.append(r)
                    break
            else:
                groups.append([r])
        inside = [g for g in groups if -20 < g[0]["x"] < W + 20 and -20 < g[0]["y"] < H + 20]
        stacked = [g for g in inside if len(g) > 1]
        per = {}
        for g in inside:
            per[g[0]["owner"]] = per.get(g[0]["owner"], 0) + 1
        print("%-6s draws %d, hands in frame %d  %s" % (name, len(LOG), len(inside),
                                                           ", ".join("%s %d" % kv for kv in sorted(per.items()))))
        for g in stacked:
            print("       STACKED at (%d, %d): %s" % (g[0]["x"], g[0]["y"], " + ".join("%s %s w%.1f" % (r["owner"], r["shape"], r["w"]) for r in g)))
            bad += 1
    hp.draw = _orig
    return bad


if __name__ == "__main__":
    sys.exit(1 if main(sys.argv[1:] or None) else 0)
