"""The Onboarding v22 (8 Dec): the mix on the v22 cut. sound_ob_mix.py is not touched (v19 and v21 mix from it).
v22 is a cut list over v21's drawings (ob_anim.EDL), so every cue of sound_ob_mix anim=10 is given here by its SOURCE
shot and second, and lands on the v22 drawing that shows it; a cue whose drawings were cut is dropped and printed.
New cues: the opening (the door, the frame slips, caught in one hand, hung on its nail) and the payment insert 7.2
(the card on the reader, then the beep with the green screen).
Music: the sparse vibes bed A (sound_ob_music), 28 bars over 60.75 s, about 110 bpm (the grill of 7 Dec: faster);
28 bars end on the dominant, so the loop turns back into the first chord. Ducked ahead of every line, cut dead by the
cannon, back with the stamp, as in v19.
  python3 sound_ob_mix_v22.py [OUT.wav]"""
import json
import os
import sys
import numpy as np
import soundfile as sf
import sound_ob_mix as m
import sound_ob_music as om

SR, fx, so, si, sx, bm = m.SR, m.fx, m.so, m.si, m.sx, m.bm
BARS = 28
TOL = 4                                                       # drawings: a cue this far inside a trimmed head still plays


def main(out, T, edl, takes="ob_voices/film_v10", music="A", voices_only=False):
    S = {s["shot"]: s for s in T["shots"]}
    total = T["total"]; L = int(round(total * SR))
    vox = np.zeros(L); fl, fr = np.zeros(L), np.zeros(L)
    pos, n = {}, 0                                            # (source shot, drawing) -> the film's drawing
    for shot, lst in edl:
        for j, key in enumerate(lst):
            pos.setdefault(key, n + j)
        n += len(lst)
    dropped = []

    def src(shot, off=0.0):
        """The film's second for a cue at `off` seconds into source shot `shot`; None when those drawings were cut."""
        i = max(0, int(round(off * 12)))
        for d in range(i, i + TOL + 1):
            if (shot, d) in pos:
                return pos[(shot, d)] / 12.0 + (off if off < 0 else off - i / 12.0 if d == i else 0.0)
        dropped.append((shot, off)); return None

    def cut(shot, off=0.0):                                   # by the v22 shot's own clock
        return S[shot]["t0"] + off

    def said(shot, off=0.0):
        return S[shot]["line"]["t1"] + off

    def put(a, t, pan=0.0, g=1.0):
        if t is None or voices_only:
            return
        a = np.asarray(a, dtype=np.float64)
        i0 = max(0, int(round(t * SR))); a = a[:max(0, L - i0)]
        fl[i0:i0 + len(a)] += a * g * (1 - max(0, pan)); fr[i0:i0 + len(a)] += a * g * (1 + min(0, pan))

    for s in T["shots"]:
        if "line" in s:
            a = so.room(sf.read("%s/%s.wav" % (takes, s["line"]["take"]))[0].astype(np.float64), 0.10)
            i0 = int(round(s["line"]["t0"] * SR)); vox[i0:i0 + len(a)] += a[:L - i0]

    # ---- 1.1, the new opening (20 drawings): door, steps, the slam, the wire, the catch, the nail
    put(fx(m.door(0.5), 0.14), cut("1.1", 0.05), -0.5)
    put(fx(bm.steps(2, 0.28), 0.10), cut("1.1", 0.42), -0.4)
    put(fx(sx.thunk(0.25, 90), 0.42), cut("1.1", 0.58), -0.5)                    # the door hits its stop; the wall shakes
    put(fx(si.servo(0.22, 700, 760), 0.05), cut("1.1", 0.72), -0.2)              # the frame's wire, slipping
    put(fx(sx.whoosh(0.16), 0.08), cut("1.1", 0.80), -0.1)                       # it falls
    put(fx(sx.thunk(0.10, 240), 0.30), cut("1.1", 1.00), -0.1)                   # into his hand
    put(fx(sx.thunk(0.15, 220), 0.25), cut("1.1", 1.33), 0.0)                    # onto its nail; it swings once
    # ---- the cues of anim=10, by source shot
    put(fx(si.servo(0.14, 300, 520), 0.07), src("2.2", 0.0), 0.0)
    put(fx(m.snap(), 0.45), src("2.2", 0.12), 0.0)                               # the paddle
    put(fx(bm.buzzer(0.30), 0.13), src("2.2", 0.16), 0.0)
    put(fx(m.paper(), 0.22), said("3.1", 0.12), -0.4)                            # the drawing springs shut
    put(fx(so.swish(0.25), 0.11), src("3.9", 9 / 12.0), 0.2)                     # the vest
    put(fx(sx.rustle(0.22), 0.09), src("4.3", 0.12), 0.0)                        # the roll changes hands
    put(fx(sx.thunk(0.12, 150), 0.20), src("4.4", 0.80), 0.3)
    put(fx(m.shredder(S["4.5"]["d"] - 0.2), 0.30), src("4.5", 0.05), 0.2)
    put(fx(so.swish(0.2), 0.10), src("6.1", 0.25), 0.3)                          # the tablet changes hands
    put(fx(si.tick(1800), 0.12), src("6.3", 0.36), 0.0)                          # his finger on the screen
    put(fx(bm.chime((660, 880)), 0.14), src("6.4", 0.03), 0.0)
    put(fx(sx.rustle(0.3), 0.09), src("6.8", 0.05), 0.2)                         # her CV, into the pack
    put(fx(sx.rustle(0.35), 0.09), src("6.8", 0.70), 0.1)
    put(fx(sx.rustle(0.25), 0.08), src("6.8", 1.45), -0.3)                       # his hand takes it
    put(fx(si.tick(2400), 0.12), cut("7.2", 0.40), -0.1)                         # his card, on the reader
    put(fx(bm.chime((880, 1175), 0.09, 0.45), 0.16), cut("7.2", 0.52), 0.0)      # the beep, with the green screen
    put(fx(si.servo(0.3, 300, 460), 0.08), src("7.3", 0.0), 0.2)
    put(fx(sx.whoosh(0.14), 0.12), cut("7.4", 0.0), 0.2)                         # one dollar: the fist (the cut starts on it)
    put(fx(si.servo(0.4, 260, 380), 0.08), src("8.1", 0.0), -0.2)
    put(fx(si.rattle(0.3), 0.12), said("8.1", -0.05), -0.1)                      # the bin, into the cannon
    tf = np.arange(int(0.5 * SR)) / SR
    fz = np.random.default_rng(5).standard_normal(len(tf)) * (0.5 + 0.5 * np.sin(2 * np.pi * 30 * tf)) * np.minimum(1, tf / 0.05)
    put(fx(fz, 0.025), cut("8.2", -0.55), 0.3)                                   # the fuse
    put(fx(sx.boom(), 0.50), src("8.2", 0.08), 0.0)
    put(fx(m.toot(), 0.16), src("8.2", 0.22), -0.1)
    put(fx(sx.rustle(0.9), 0.07), src("8.2", 0.3), 0.0)                          # it comes down
    put(fx(sx.rustle(0.3), 0.06), cut("9.1", 0.05), 0.4)                         # Pam, collecting; nothing near her line
    put(fx(sx.rustle(0.15), 0.07), cut("10.1", 0.52), -0.2)                      # the strip, in his fingers
    put(fx(sx.rustle(0.2), 0.07), src("10.3", 0.30), -0.3)                       # into his pocket
    put(fx(bm.steps(2, 0.3), 0.09), src("10.3", 0.62), -0.4)
    put(fx(m.door(0.45), 0.14), src("10.4", 0.05), -0.5)
    put(fx(sx.whoosh(0.2), 0.14), src("10.4", 0.52), -0.3)
    put(fx(sx.thunk(0.3, 70), 0.50), src("10.4", 0.70), -0.3)                    # the stamp, on the glass
    put(fx(si.lock(), 0.18), src("10.4", 0.70), -0.3)
    put(fx(sx.rustle(0.15), 0.08), src("10.5", 0.34), -0.3)                      # only the strip, out of his pocket
    put(fx(bm.steps(2, 0.30), 0.10), src("10.5", 0.62), -0.4)                    # into the film's first steps
    info = {}
    if not voices_only:
        tn = m.rng.standard_normal(L)                                             # the room, all the way through
        tn = si.lp(tn, 60) * 0.5 + np.sin(2 * np.pi * 100 * np.arange(L) / SR) * 0.02
        fl += fx(tn, 0.012); fr += fx(np.roll(tn, 7919), 0.012)
    if music and not voices_only:
        bl, br, bar = om.bed(total, BARS, music)
        env = si.lp(np.abs(vox), int(0.06 * SR))
        duck = si.lp(1 - 0.6 * np.clip(env / 0.05, 0, 1), int(0.08 * SR))
        la = int(0.25 * SR)
        duck = si.lp(np.minimum(duck, np.concatenate([duck[la:], np.ones(la)])), int(0.05 * SR))
        gate = np.ones(L)
        i0, i1 = int(src("8.2", 0.08) * SR), int(src("10.4", 0.70) * SR)
        gate[i0:i1] = 0.0
        n_ = int(0.012 * SR); gate[i0 - n_:i0] = np.linspace(1, 0, n_)
        k_ = int(0.12 * SR); gate[i1:i1 + k_] = np.linspace(0, 1, k_)
        g = om.GAIN[music]
        ml, mr = bl[:L] * duck * gate * g, br[:L] * duck * gate * g
        fl += ml; fr += mr
        talk = env > 0.02
        db = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)
        info = dict(bars=BARS, bpm=round(240 / bar, 1), off=[round(i0 / SR, 2), round(i1 / SR, 2)],
                    voice_over_music_db=round(db(vox[talk]) - db((ml[talk] + mr[talk]) / 2), 1),
                    music_between_lines_db=round(db(((ml + mr) / 2)[(~talk) & (gate > 0.99)]), 1))
        print("music", info)
    st = np.stack([fl + vox, fr + vox], axis=1)
    st = np.tanh(st * 1.15) / 1.15
    sf.write(out, st.astype(np.float32), SR)
    print("wrote", out, "%.2f s" % total, "dropped cues:", dropped)
    return out


if __name__ == "__main__":
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import ob_anim as A
    assert A.V == "v22", A.V
    raw = "/tmp/ob22/mix_v22_raw.wav"; os.makedirs("/tmp/ob22", exist_ok=True)
    json.dump(A.T, open("/tmp/ob22/timing_v22.json", "w"), indent=1)
    main(raw, A.T, A.EDL)
    bm.master(raw, sys.argv[1] if len(sys.argv) > 1 else "/tmp/ob22/ob_anim_mix_v22.wav")
