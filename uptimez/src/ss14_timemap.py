"""Secret Santa v14: v13 time -> v14 time (the cuts and the APPROVED hold of ss14-timing-v1.md). One source for the
picture (ss14_animatic) and the mix (ss14_sound), so every sound is placed by the same map as its picture (lesson 228)."""
CUTS = [(1.40, 1.60), (4.97, 5.17), (18.92, 19.22), (20.99, 21.29), (35.44, 36.04)]   # v13 seconds; s4's -1.0 undone
HOLD = (40.40, 1.00)              # APPROVED: the print just down, held (Q5): the room alone under it (rules-sound 1)
V13_END = 1285 / 30.0


def segments():
    """[(v13 start, v13 end) or ("hold", v13 t, seconds)] in order."""
    out, t = [], 0.0
    for a, b in sorted(CUTS + [(HOLD[0], HOLD[0])]):
        if a > t:
            out.append((t, a))
        if (a, b) == (HOLD[0], HOLD[0]):
            out.append(("hold", HOLD[0], HOLD[1]))
        t = b
    out.append((t, V13_END))
    return out


def m14(t13):
    """v14 time of a v13 moment; None inside a cut. A moment at the hold point is before the hold."""
    acc = 0.0
    for seg in segments():
        if seg[0] == "hold":
            if t13 > seg[1]:
                acc += seg[2]
            continue
        a, b = seg
        if a <= t13 < b:
            return acc + (t13 - a)
        if t13 >= b:
            acc += b - a
    return None if t13 < V13_END else acc


def duration():
    return sum(s[2] if s[0] == "hold" else s[1] - s[0] for s in segments())
