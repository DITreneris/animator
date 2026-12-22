"""MMR v6 H3 (21 Dec): the begging hand of the 4 -> 5 match cut = ONE Gemini paint (poses/H3/H3b_gemini_t1.jpg: Gemini
painted the open palm up, the cup left out; H3a's room paint reached for the sill with the back of the hand: not used).
The same cut is the empty begging hand at the end of shot 4 (from F14, the 'palm' frames) and, in shot 5 F0-OUT5,
the palm the cup stands on (the rig's cup is drawn first, the painted fingers over its foot). Drawn in place through
g2.STEPS_HANDS (callable), riding the wrist; the forearm's turn since the paint is applied about the wrist.

  python3 h3.py      builds poses/H3/H3_cut_R.png + anchor, and the match stills
"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__)); V5 = os.path.join(HERE, '..', '..', 'v5')
sys.path.insert(0, V5); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', 'part1'))
import gcut
D = os.path.join(HERE, 'poses', 'H3')
_S = {}


def build():
    import shutil, g2, g3, g4, shot4_5 as T
    shutil.copy(os.path.join(D, 'H3b_gemini_t1.jpg'), os.path.join(D, 'H3_gemini_t1.jpg'))
    J = json.load(open(os.path.join(D, 'H3b_work.json'))); json.dump(J, open(os.path.join(D, 'H3_work.json'), 'w'))
    g2.STEPS_HANDS[0] = []; g2.STEPS_DEV[0] = True; g2.STEPS_BEG[0] = dict(t=1.0, off=T.BEG)
    try: g4.master(lambda: g3.T2()[0][1]); wr, d = g2.STEPS_HANDS[0][1]
    finally: g2.STEPS_HANDS[0] = None; g2.STEPS_DEV[0] = False; g2.STEPS_BEG[0] = None
    A = gcut.build(D, 'H3', [(wr, d)], ['R'], ring=6, cuff=14, near=40, outline=True)
    A['R']['dir'] = d; json.dump(A, open(os.path.join(D, 'H3_anchor.json'), 'w'), indent=1); return A


def draw_in(c, wr, d):
    import g2
    if ONLY_PALM[0] and not g2.CUP_ON_PALM[0]: return                                    # shot 5: only the palm the cup stands on (the other hand is off frame then)
    _draw(c, wr, d)


ONLY_PALM = [False]


def render4(f):
    """Shot 4 frame f: the high-five palm (H2's cut) while it is up ('fan', F0-13), the H3 begging hand from F14."""
    import g2, g4, shot4_5 as T, h2
    d, z = T.shot4(f); g2.STEPS_HANDS[0] = h2.draw_in if T.pose4(f)[1] == 'fan' else draw_in
    try: return g4.render((4, 'F%d' % f, d, z, 'ITS MONEY', {}, [], False))
    finally: g2.STEPS_HANDS[0] = None


def render5(f):
    """Shot 5 frame f with Gemini hands: the H3 palm under the cup while it is held out (STEPS_BEG t > .5), H4's
    hands (the cup in the fist, the other hand on the knee) after."""
    import g2, g3, g4, shot4_5 as T, h4
    u = 1 - T.ease((f - T.OUT5[0]) / (T.OUT5[1] - T.OUT5[0]))
    if u > T.SWAP:
        ONLY_PALM[0] = True
        try: M, z = on(lambda: T.shot5(f))
        finally: ONLY_PALM[0] = False
        return g4.render((5, 'F%d' % f, M, z, 'ITS MONEY', {}, [], False))
    _, z = T.shot5(f)
    g2.STEPS_BEG[0] = dict(t=u, off=T.BEG, swap=T.SWAP) if u > 0 else None
    h4.FINGERS[0] = h4.ROTATE[0] = u > 0                                                                 # while the cup comes down: the fingers alone (the painted cup body fits the knee pose only)
    try: return h4.render((5, 'F%d' % f, None, z, 'ITS MONEY', {}, [], False), lambda: T.coin_key(f), pair=0)   # round 2: the coin plays (shot4_5.coin_key; v5's T2 key 0 held it)
    finally: g2.STEPS_BEG[0] = None; h4.FINGERS[0] = h4.ROTATE[0] = False


def _draw(c, wr, d):
    """g2.hoody_arm's hand, drawn in place (master px under the panel's own transforms): the cut at the wrist, turned
    by the forearm's angle against the painted frame's."""
    import cairo
    A = (_S.get('A') or _S.setdefault('A', json.load(open(os.path.join(D, 'H3_anchor.json')))))['R']
    if 'cut' not in _S: _S['cut'] = cairo.ImageSurface.create_from_png(os.path.join(D, 'H3_cut_R.png'))
    m = c.get_matrix(); c.save(); c.set_matrix(cairo.Matrix(m.xx, m.yx, m.xy, m.yy, m.x0, m.y0))
    dev = c.user_to_device(*wr); c.identity_matrix()
    sx = math.hypot(m.xx, m.yx)                                                          # the context's scale (the camera's z for a vector panel)
    w0 = A['wrist_master']; a0 = math.atan2(A['dir'][1], A['dir'][0]); a1 = math.atan2(d[1], d[0])
    c.translate(*dev); c.scale(sx, sx); c.rotate(a1 - a0)
    c.translate(A['cut_tl_master'][0] - w0[0], A['cut_tl_master'][1] - w0[1]); c.scale(A['cut_scale'], A['cut_scale'])
    c.set_source_surface(_S['cut'], 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()


def on(fn):
    """Run fn with the H3 hand drawn in place of every g2.hoody_arm hand."""
    import g2
    g2.STEPS_HANDS[0] = draw_in
    try: return fn()
    finally: g2.STEPS_HANDS[0] = None


if __name__ == '__main__':
    import g4, shot4_5 as T
    from PIL import Image
    print(build())
    ims = []
    for sh, f in ((4, 0), (4, 10), (4, 14), (4, 22), (4, 29), (5, 0), (5, 6), (5, 12), (5, 20), (5, 30)):
        if sh == 4:
            S, _ = render4(f)
        else:
            S, _ = render5(f)
        S.write_to_png('/tmp/h3.png'); ims.append(Image.open('/tmp/h3.png').convert('RGB').resize((360, 640)))
    o = Image.new('RGB', (360 * len(ims), 640)); [o.paste(im, (i * 360, 0)) for i, im in enumerate(ims)]
    o.save(os.path.join(D, 'H3_match_stills.png'))
