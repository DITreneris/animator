"""MMR v6 part 2, shot 14 (21 Dec; PLAN.md row 14, Q3 A: 3.2 s = 96 frames): v5 stage9/seam_t9.shot14 (the walk-in, the
pincer onto the bill, "I said make ME rich!" / "You said 'make ME rich'.", the push onto the seam) plus MY AI's free hand
pointing at its own chest on ME: g4.M14_FREE raises the arm (F56-62), the Gemini point H8 is laid while it is there
(F62-79), the arm goes back down (F80-86). Hoody's hands: Gemini H4, drawn in place.
F80-92 the pincer lifts the bill out of his cup (g4.M14_LIFT), the push F86-95 ends on the lifted claw (frame 0's place);
F87-95 the street dissolves into frame 0 round the claw (the last frame IS frame 0: part 2 loops seamlessly);
ME on a yellow pill in both bubbles (g4.BUBBLE_HI); MY AI's text reads 'make ME rich'.
  python3 shot14.py     key stills -> keys/shot14_stills.png"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); V5 = os.path.join(HERE, '..', '..', 'v5')
sys.path.insert(0, V5); sys.path.insert(0, os.path.join(V5, 'stage9')); sys.path.insert(0, os.path.join(HERE, '..', 'gemini_hands'))
import g2, g4, seam_t9 as T9

N = 140; UP0, UP1, DN0, DN1 = 56, 62, 100, 106                                          # round 2 (audit: the punchline read 0.7 s, the snatch lost in the dissolve): +44 frames
LIFT0, LIFT1, LIFT = 100, 114, 130                                                      # "You said 'make ME rich'." F67-113 (1.5 s) -> the lift F100-114 -> the empty cup held F116-132 -> dissolve
BUB_END = 114                                                                            # MY AI's bubble off as the bill is out (v5's PUSH cut it at 86)
PUSH0, PUSH1 = 102, 116                                                                  # the push onto the claw, done before the dissolve
MIX0 = 133                                                                               # 21 Dec (Tomas: seamless, the claw match): F87-95 the street dissolves into frame 0 round the claw, which stays put                                                       # the pincer lifts the bill out of the cup (master px), the camera following onto the seam
POINT = (10, 150)
FACES = {'Hoody': (328, 1189), 'MY AI': (525 - 50, 1148)}                                # 21 Dec tails: measured in this shot (v5's dict had Hoody 40 px high, MY AI 85 px right): Hoody's tip beside his ear at mouth height; MY AI's 50 px in, so its tip lands on its face screen's edge (as shot 1)                                                                       # AS units from its shoulder line: the hand at its medallion (H8's work frame)


def ease(x): x = min(1.0, max(0.0, x)); return x * x * (3 - 2 * x)


def point_u(f):
    if f < UP0 or f >= DN1: return 0.0
    if f < UP1: return ease((f - UP0) / (UP1 - UP0))
    if f < DN0: return 1.0
    return 1 - ease((f - DN0) / (DN1 - DN0))


def lift(f): return LIFT * ease((f - LIFT0) / (LIFT1 - LIFT0))


def camera(f):
    """v5's camera to F85; then the push onto the seam, ending where frame 0 has the claw: on the lifted claw."""
    if f < PUSH0: return T9.SH14
    c0 = T9.camera(95); end = (c0[0], c0[1], c0[2] - LIFT)                               # seam_cam is the claw minus a fixed offset: the lifted claw, LIFT px higher
    u = ease((f - PUSH0) / (PUSH1 - PUSH0)); return tuple(a + (b - a) * u for a, b in zip(T9.SH14, end))


_SH = []


def _sh14():
    if not _SH: _SH.append({str(s[0]): s for s in g4.shots()}['14'])
    return _SH[0]


def _bubbles(f):
    sh = _sh14()
    if f >= BUB_END: return []
    return [(t.replace("'make me rich'", "'make ME rich'"),) + tuple(b[1:]) for b in T9.bubbles(min(f, T9.PUSH - 1), sh[6]) for t in [b[0]]]   # Q3: ME in capitals (its take says it so)


ITS_AT = 108                                                                             # round 3 (audit: ITS while the bill still sat in his cup): OUR until the pincer has it out, ITS from F108 (frame 0 is ITS: the seam holds)


def render(f, label=None, bubbles=True):
    import h4, h8
    if label is None: label = 'ITS MONEY' if f >= ITS_AT else 'OUR MONEY'
    u = point_u(f); g4.M14_FREE[0] = (POINT[0], POINT[1], u) if u > 0 else None; g2.STEPS_HANDS[0] = h4.draw_in_pair()
    g4.M14_LIFT[0] = lift(f); g4.BUBBLE_HI[0] = 'ME'
    try:
        M, _ = T9.shot14(f); z = camera(f); sh = _sh14()
        S, fails = g4.render((14, 'F%d' % f, M, z, label, FACES if bubbles else {}, _bubbles(f) if bubbles else [], False))
    finally: g4.M14_FREE[0] = None; g2.STEPS_HANDS[0] = None; g4.M14_LIFT[0] = 0.0; g4.BUBBLE_HI[0] = None
    if u >= 1.0: h8.lay(S, z)
    if f >= MIX0:                                                                          # the dissolve: frame 0 (part 1 shot 7's frame0(), H1 hand) over the street, the bar on top
        import cairo
        if HERE not in sys.path: sys.path.insert(0, HERE)
        import shotR
        t = ease((f - MIX0 + 1) / (N - MIX0)); c = cairo.Context(S)
        c.set_source_surface(shotR.p7().frame0(), 0, 0); c.paint_with_alpha(t); g4._bar(c, label)
    return S, fails


def still(fs=(56, 66, 80, 99, 104, 108, 113, 116, 124, 132, 135, 139)):
    from PIL import Image, ImageDraw
    sh = Image.new('RGB', (len(fs) * 216, 384 + 250), 'white'); d = ImageDraw.Draw(sh)
    for i, f in enumerate(fs):
        S, _ = render(f); S.write_to_png('/tmp/p14.png'); im = Image.open('/tmp/p14.png').convert('RGB')
        sh.paste(im.resize((216, 384)), (i * 216, 24)); sh.paste(im.crop((380, 900, 980, 1500)).resize((216, 216)), (i * 216, 414)); d.text((i * 216 + 6, 6), 'F%d' % f, fill='black')
    out = os.path.join(HERE, 'keys', 'shot14_stills.png'); sh.save(out); return out


if __name__ == '__main__':
    print(still())
