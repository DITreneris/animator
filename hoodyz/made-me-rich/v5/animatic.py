"""My AI Made Me Rich v5, stage 8: the blocking animatic (silent but for the voices). Key poses on their frames, hard cuts,
no in-betweens, timed by timing.py.
  shot 1      the stage 6 first second, every frame (s6_strip.frame), F43-F59 its last state
  shots 2-13  each shot's G4 key pose held; a bubble shows from its line's start (timing.LINES)
  shot 14     the G4 key pose with "I said make ME rich!", then "You said 'make me rich'.", then its end pushed in on the
              pincer (14e, the G5 seam camera) for its last 10 frames, so frame 785 runs into frame 0
  python3 animatic.py     writes stage8/keys/*.png, stage8/mmr5_animatic.mp4 (1080x1920, 30 fps, voices) and a 540 px copy,
                          stage8/cuts.json, and prints every key's frames and any gate miss (faces, safe zone, tails)"""
import os, sys, json, subprocess, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.argv = sys.argv[:1]
import g2, g4, timing as T
import s6_strip as S6

OUT = os.path.join(HERE, 'stage8'); KEYS = os.path.join(OUT, 'keys'); os.makedirs(KEYS, exist_ok=True)
LINE_AT = {l[4]: l[3] for l in T.LINES if l[4]}                                         # bubble text -> its start frame
END_PUSH = 10                                                                           # shot 14's last frames on the seam camera


def shot_span(n): return [(a, b) for k, a, b in T.SHOTS if k == n][0]


ALIVE = {'4', '5', '7', '12'}                                                    # stage 10: held shots redrawn per frame (breath, blinks, sway, wag)
FILM_N = 786
BLINK_OFF = 760                                                                     # the blink clock's offset: blinks in the held CUs of Eva (7, 12) and in 5 and 14, none on the seam frames


def alive(f):
    """Stage 10: the film's clock into the shared rigs (opt-in globals), periods that divide the loop so the seam holds;
    alive(None) switches them off."""
    import kit as K_; from cast import AI as A_; import cast as C_
    K_.FRAME[0] = None if f is None else f + BLINK_OFF; A_.SWAY[0] = None if f is None else f * 45 / (FILM_N / 17)
    C_.ST.CATFX['wag'] = 0. if f is None else 12 * math.sin(2 * math.pi * 30 * f / FILM_N)


def breath(z, f, a):
    """A held shot breathes: the camera's zoom +-0.4 % over 2 s, about the shot's own centre."""
    return (z[0] * (1 + .004 * math.sin(2 * math.pi * (f - a) / 60)), z[1], z[2])


def _talk_track():
    """Stage 10: MY AI's talk 0..1 per film frame, from its own lines' loudness (RMS per frame, peak = 1, a light smooth)."""
    import numpy as np, soundfile as sf
    out = {}
    for fn, who, shot, f0, *_ in T.LINES:
        if who != 'MY AI': continue
        y, sr = sf.read(os.path.join(HERE, 'vo', 'final', fn + '.wav'))
        if y.ndim > 1: y = y.mean(1)
        n = int(len(y) * T.FPS / sr) + 1; hop = sr / T.FPS
        r = np.array([np.sqrt(np.mean(y[int(i * hop):int((i + 1) * hop)] ** 2)) if int(i * hop) < len(y) else 0 for i in range(n)])
        r = r / (r.max() or 1); r = np.convolve(r, [.25, .5, .25], 'same')
        for i, v in enumerate(r): out[f0 + i] = max(out.get(f0 + i, 0), float(min(1, v * 1.2)))
    return out


def main():
    shots = {str(s[0]): s for s in g4.shots()}
    TALK = _talk_track(); from cast import AI as _AI           # stage 10: the antenna glows and the visor squashes with MY AI's voice
    keys = []                                                                           # (first frame, last frame, png)
    misses = []

    def put(f0, f1, name, surf, fails):
        p = os.path.join(KEYS, name + '.png'); surf.write_to_png(p); keys.append((f0, f1, p))
        if fails: misses.append('%s (F%d-%d): %s' % (name, f0, f1, '; '.join(fails)))

    # shot 1: every frame of the first second
    g2.PREV_POSE[0] = None; g4.master(lambda: g2.panel_A('slot')); cam0 = g4.seam_cam(g2.CLAW0[0])
    a, b = shot_span('1')
    for f in range(a, b + 1):
        _AI.TALK[0] = TALK.get(f, 0.0); alive(f)
        surf, fails, _ = S6.frame(min(f, 59), cam0)
        _AI.TALK[0] = 0.0
        put(f, f, 's01_f%02d' % f, surf, fails)
    # stage 8 round 2 (mute test, 14 Dec: no viewer saw the million, the coin taken, the 777, or where the $100 came from):
    # each story action gets its own key: (first frame, master, label)
    import g3, scene as SC_
    def casino(st):
        SC_.CASINO_STATE[0] = st; S_ = SC_.draw('casino', bar=False)[0]; SC_.CASINO_STATE[0] = 'rest'; return S_
    EXTRA = {
        '2': [(60, g4.master(lambda: g3.T1_insert('rest')), None), (90, g4.master(lambda: g3.T1_insert('777')), None)],
        '3': [(105, g4.vector(lambda c: g4.m_home_highfive(c, True, 'greedy')), 'OUR MONEY'),
              (135, g4.vector(lambda c: g4.m_home_highfive(c, True, 'doubt', robot_dx=200)), 'ITS MONEY')],
        '5': [(195, g4.master(lambda: g3.T2()[0][1]), None), (225, g4.master(lambda: g3.T2()[1][1]), None), (240, g4.master(lambda: g3.T2()[2][1]), None)],
        '8': [(360, g4.vector(lambda c: g3.T3_frame('open')), None), (380, g4.vector(lambda c: g3.T3_frame('grip')), None), (395, g4.vector(lambda c: g3.T3_frame('up')), None)],
        '10': [(480, casino('coin'), None), (505, casino('777'), None)],
        '13': [(630, g4.master(lambda: g2.panel_B('drift')), 'ITS MONEY'), (665, g4.master(lambda: g2.panel_B('landed')), 'OUR MONEY')],
    }
    # stage 9 (17 Dec): shots 6, 8 and 9 are their approved motion (stage9/street_b.py), frame by frame; 11 from 20 Dec (swing_t7.py)
    sys.path.insert(0, os.path.join(HERE, 'stage9')); import street_b as SB
    import swing_t7 as T7                                                              # stage 9 T7 (20 Dec, Tomas: "good"): shot 11, the swing and bill2
    import highfive_t6 as T6                                                          # stage 9 T6 (20 Dec, Tomas: A, "proceed"): shot 3, the missed high five, the laptop tucked and carried out
    import shades_t8 as T8                                                            # stage 9 T8 (20 Dec, Tomas: D, "Proceed"): shot 13, Eva's chin and glint, the bill into the cup, ITS -> OUR on F26
    import slot_t10 as T10                                                            # stage 9 T10 (20 Dec, Tomas: "proceed", the audit's correlated fixes only): shots 2 and 10, the slot
    import seam_t9 as T9                                                              # stage 9 T9 (20 Dec, Tomas: "proceed"): shot 14, the walk-in, the pinch, the push onto the seam
    MOTION = {'3': (T6.shot3, lambda lf: {'Hoody': (330, 905 - T6.leap(lf))}, None, T6.label3), '2': (T10.shot2, lambda lf: {}), '10': (T10.shot10, lambda lf: {}), '13': (T8.shot13, lambda lf: shots['13'][5], None, T8.label13), '6': (SB.shot6, lambda lf: {}), '8': (SB.shot8, lambda lf: shots['8'][5] if lf >= SB.WALK else {'MY AI': shots['8'][5]['MY AI']}), '9': (SB.shot9, lambda lf: {'Hoody': shots['9'][5]['Hoody']} if lf >= 10 else {}),
              '11': (T7.shot11, lambda lf: {'Hoody': (360, 1150)} if lf >= 52 else {}),
              '14': (T9.shot14, lambda lf: shots['14'][5] if lf >= T9.GRIP else {'Hoody': shots['14'][5]['Hoody']}, T9.bubbles)}
    for n, spec in MOTION.items():
        fn, faces = spec[:2]; bub = spec[2] if len(spec) > 2 else None; lab = spec[3] if len(spec) > 3 else None
        sh = shots[n]; a, b = shot_span(n); bubbles = sh[6]
        for f in range(a, b + 1):
            _AI.TALK[0] = TALK.get(f, 0.0); alive(f)
            M, z = fn(f - a); shown = bub(f - a, bubbles) if bub else [t for t in bubbles if LINE_AT.get(t[0], a) <= f]
            surf, fails = g4.render((sh[0], sh[1], M, z, lab(f - a) if lab else sh[4], faces(f - a), shown, sh[7])); put(f, f, 's%02d_m%02d' % (int(n), f - a), surf, fails)
    _AI.TALK[0] = 0.0; alive(None)
    # shots 2-13: the key pose(s) held; a bubble from its line's frame
    for n in [str(i) for i in range(2, 14)]:
        if n in MOTION: continue
        sh = shots[n]; a, b = shot_span(n); bubbles = sh[6]
        if n in EXTRA:
            ks = EXTRA[n]
            for i, (s0, M, lab) in enumerate(ks):
                e0 = ks[i + 1][0] - 1 if i + 1 < len(ks) else b
                shown = [t for t in bubbles if LINE_AT.get(t[0], a) <= s0]
                for j, ls in enumerate(sorted(set([s0] + [LINE_AT[t[0]] for t in bubbles if t[0] in LINE_AT and s0 < LINE_AT[t[0]] <= e0]))):
                    nxt = [x for x in sorted(set([LINE_AT[t[0]] for t in bubbles if t[0] in LINE_AT])) if x > ls]
                    le = min([e0] + [x - 1 for x in nxt])
                    sh_ = (sh[0], sh[1], M, sh[3], lab or sh[4], sh[5], [t for t in bubbles if LINE_AT.get(t[0], a) <= ls], sh[7])
                    if n in ALIVE:
                        for f in range(ls, le + 1):
                            alive(f); surf, fails = g4.render(sh_[:3] + (breath(sh[3], f, a),) + sh_[4:]); put(f, f, 's%02d_k%d%s_%03d' % (int(n), i, chr(97 + j), f), surf, fails)
                        alive(None)
                    else:
                        surf, fails = g4.render(sh_); put(ls, le, 's%02d_k%d%s' % (int(n), i, chr(97 + j)), surf, fails)
            continue
        starts = sorted(set([a] + [LINE_AT[t[0]] for t in bubbles if t[0] in LINE_AT and a < LINE_AT[t[0]] <= b]))
        for i, s in enumerate(starts):
            e = starts[i + 1] - 1 if i + 1 < len(starts) else b
            shown = [t for t in bubbles if LINE_AT.get(t[0], a) <= s]
            if n in ALIVE:
                for f in range(s, e + 1):
                    alive(f); surf, fails = g4.render(sh[:3] + (breath(sh[3], f, a),) + sh[4:6] + (shown,) + sh[7:]); put(f, f, 's%02d_k%d_%03d' % (int(n), i, f), surf, fails)
                alive(None)
            else:
                surf, fails = g4.render(sh[:6] + (shown,) + sh[7:])
                put(s, e, 's%02d_k%d' % (int(n), i), surf, fails)
    # shot 14 (before T9): the two lines, then the push onto the seam
    if '14' not in MOTION:
     sh = shots['14']; she = shots['14e']; a, b = shot_span('14')
     h_at, ai_at = LINE_AT['I said make ME rich!'], LINE_AT["You said 'make me rich'."]
     bub_h, bub_ai = [t for t in sh[6] if t[1] == 'Hoody'], [t for t in sh[6] if t[1] == 'MY AI']
     for name, s, e, bub, base in (('s14_k0', a, h_at - 1, [], sh), ('s14_k1', h_at, ai_at - 1, bub_h, sh),
                                   ('s14_k2', ai_at, b - END_PUSH, bub_ai, sh), ('s14_k3', b - END_PUSH + 1, b, [], she)):
         surf, fails = g4.render(base[:6] + (bub,) + base[7:]); put(s, e, name, surf, fails)

    # the film: concat with durations, the voice track under it
    seq = os.path.join(OUT, 'seq'); os.makedirs(seq, exist_ok=True)                    # one link per frame: exact cuts (the concat demuxer's durations moved five cuts a frame early)
    for fn in os.listdir(seq): os.remove(os.path.join(seq, fn))
    keys.sort(key=lambda k_: k_[0])
    for f0, f1, p in keys:
        for f in range(f0, f1 + 1): os.symlink(p, os.path.join(seq, '%04d.png' % f))
    assert len(os.listdir(seq)) == T.FRAMES
    vt = os.path.join(HERE, 'vo', 'final', 'voice_track.wav'); mp4 = os.path.join(OUT, 'mmr5_animatic.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '30', '-i', os.path.join(seq, '%04d.png'), '-i', vt, '-vf', 'format=yuv420p',
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709',
                    '-c:a', 'aac', '-b:a', '192k', '-frames:v', str(T.FRAMES), '-shortest', mp4], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', mp4, '-vf', 'scale=540:960', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-c:a', 'copy',
                    os.path.join(OUT, 'mmr5_animatic_540.mp4')], check=True)
    cuts = [x[1] for x in T.SHOTS]
    json.dump({'cuts': cuts, 'holds': {'4': 'his palm up (a deliberate hold)', '7': 'Eva CU', '12': 'Eva CU', '14': 'the deadpan'},
               'camera_moves': {'1': [28, 38], '14': [shot_span('14')[0] + T9.PUSH, shot_span('14')[1]]}, 'motion': {n: list(shot_span(n)) for n in MOTION}}, open(os.path.join(OUT, 'cuts.json'), 'w'), indent=1)
    for f0, f1, p in keys[59:]: print('F%03d-%03d  %s' % (f0, f1, os.path.basename(p)))
    print('keys %d (shot 1: 60 frames), film %d frames' % (len(keys), T.FRAMES))
    print('\n'.join(misses) if misses else 'GATE: no face / safe-zone / tail miss on any key')


if __name__ == '__main__':
    main()
