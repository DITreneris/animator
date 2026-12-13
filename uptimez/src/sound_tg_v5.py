"""Sound for "Raises for Everyone" v5 (tg_anim5.py). v4's sound (sound_tg.py's v2 mix + sound_tg_open.py's tail) with
the opening re-cut for joke A1 (Tomas 13 Dec: "A1", then "tvarkom" on the bite-less payoff):
  0.20 the wind-up: a short whoosh up        0.48 the slam: thunk + plates rattle + the gravy wobble
  0.50 the leg pops off (pop)                0.52-1.0 it flies (a whoosh)
  1.02 the catch: a meaty slap in the palm   1.15 the glint: a small ding
  1.50 his line "Raises for everyone! Sign here." (v4's take settings), after the payoff: over the wide and the note
       insert (it ends before Sofía's 3.95). v4 had it at 0.12 over the cold open.
Everything after 2.6 is v4's, take for take and effect for effect (sound_tg.LINES[1:] and its fx list, the bed, the
duck, the room). Nothing of sound_tg / sound_tg_open is edited. Writes tg_mix_v5.wav and tg_lips_v5.json.
  KOKORO_DIR=... python3 sound_tg_v5.py"""
import json

import numpy as np
import soundfile as sf

import sound_tg as S
import sound_xmas as sx
import sound_tg_open as O
import tg_anim5 as M

SR = S.SR
LINE0 = ("DON", "Raises for everyone! Sign here.", 1.50, 3.85, ("am_onyx", 1.0))
D0 = S.DUR                                         # v4's animatic length (36.6): the loop tail starts here
SHIFT, SHIFT_AT = M.SHIFT, 3.9                     # A+C (Tomas 13 Dec): the insert 1 s longer; all after 3.9 (v4 film
SIGN_AT = M.S2_T0 + M.NOTE_AT + 0.05               # time) moves SHIFT later. "Sign here." is cut from Don's take at its
SPLIT = 1.20                                       # pause (1.20 s in) and lands on the note's pop


def RS(t):
    r = S.R(t)
    return r + SHIFT if r >= SHIFT_AT - 1e-6 else r


def split(a):
    """Don's one take at the quietest 40 ms between 1.05 and 1.35 s (the pause before "Sign here.")"""
    import numpy as np
    h = int(0.04 * SR)
    lo, hi = int(1.05 * SR), int(1.35 * SR)
    e = [np.sqrt(np.mean(a[i:i + h] ** 2)) for i in range(lo, hi, h // 2)]
    cut = lo + int(np.argmin(e)) * (h // 2) + h // 2
    return a[:cut], a[cut:]


def catch_slap():
    t = S.tt(0.12)
    return (S.lp(S.rng.standard_normal(len(t)), 3) * 0.6 + np.sin(2 * np.pi * 180 * t) * 0.4) * np.exp(-t * 40)


def bed_loop(music, t_in, t_end):
    """Bed 2 phased onto the loop: v4's strum (S.bed's chords and picking) laid on a grid that ends exactly on the
    last eighth of IV at t_end, so frame 0's I (bed 1 starts on I at 0.0) is the next chord, not a restart. No end
    fade: the last plucks ring on and S.add wraps their tail past the end onto frame 0 (Tomas 13 Dec, seam fix)."""
    e = 60 / 104 / 2
    chords = [(196, 247, 294, 392), (147, 220, 294, 370), (165, 247, 330, 392), (131, 196, 262, 330)]
    n = 32 * (int((t_end - t_in) / (32 * e)) + 1)               # whole progressions, the last eighth is IV's 8th
    for i in range(n):
        t = t_end - (n - i) * e
        if t < t_in - 1e-6:
            continue
        f = chords[(i // 8) % 4][[0, 2, 1, 3, 2, 1, 3, 2][i % 8]]
        S.add(music, S.pl(f), t, 0.5 if i % 2 == 0 else 0.32)


def mix():
    total = int(round(M.DURATION * SR))
    voice = np.zeros(total)
    takes = []
    for who, txt, t0, slot, how in [LINE0] + S.LINES[1:]:
        old = S.R(t0)
        t0 = RS(t0)
        slot = S.T.remap_end(slot, S.tg_sb.PANELS)
        slot = slot + SHIFT if slot >= SHIFT_AT else slot
        a = S.make_line(who, txt, how)
        takes.append((who, txt, old, a))                  # the lips keep v4's clock (tg_anim5's shifted panels)
        if txt.startswith("Raises for everyone"):
            a1, a2 = split(a)
            S.add(voice, a1, t0)
            S.add(voice, a2, SIGN_AT)
            end = SIGN_AT + len(a2) / SR
            slot = M.S2_T1
            print(f"{who} {'(split) Sign here.':38s} {SIGN_AT:5.2f}-{end:5.2f}")
            continue
        S.add(voice, a, t0)
        end = t0 + len(a) / SR
        print(f"{who} {txt:38s} {t0:5.2f}-{end:5.2f} slot {slot:5.2f}", "OK" if end <= slot + 0.1 else "LATE")
    fx = np.zeros(total)

    def addf(a, t, g=1.0):
        S.add(fx, a, RS(t), g)
    addf(sx.whoosh(0.18), 0.20, 0.18)                             # A1: the wind-up
    addf(sx.thunk(0.25, 90), 0.48, 0.9)                           # A1: the slam on the form
    addf(O.rattle(SR), 0.47, 1.0)                                 # plates jump
    addf(O.wobble(SR), 0.50, 1.0)                                 # the gravy wobbles
    addf(S.pop(), 0.50, 0.45)                                     # the leg pops off
    addf(sx.whoosh(0.45), 0.54, 0.22)                             # it flies
    addf(catch_slap(), 1.02, 0.5)                                 # into his palm
    addf(S.ding(), 1.15, 0.12)                                    # the glint
    S.add(fx, sx.thunk(0.12, 160), SIGN_AT - 0.04, 0.35)          # A+C: the note slapped onto the form
    addf(sx.rustle(0.3), 2.65, 0.25)                              # v4 from here on: 2, paper
    addf(sx.thunk(0.2, 110), 8.07, 0.7)
    addf(sx.thunk(0.16, 120), 8.45, 0.4)
    addf(S.pop(), 8.9, 0.35)
    addf(S.buzz(), 9.62, 0.22)
    for tp_ in (11.3, 11.55, 11.8, 12.05):
        addf(S.si.tick(1500), tp_, 0.25)
    addf(sx.scrape(0.5, 30), 16.05, 0.25)
    addf(S.rip(), 17.05, 0.45)
    addf(S.crunch(), 20.48, 0.5)
    addf(S.pop(), 21.8, 0.35)
    addf(sx.rustle(0.4), 22.7, 0.3)
    addf(S.pop(), 23.45, 0.3)
    addf(S.sweep(), 27.4, 0.3)
    addf(S.ding(), 28.65, 0.3)
    addf(sx.whoosh(0.2), 30.6, 0.3)
    addf(sx.scrape(0.5, 30), 30.9, 0.25)
    addf(S.scratch(0.7), 33.15, 0.5)
    addf(sx.thunk(0.3, 70), 34.0, 1.0)
    S.add(fx, O.fwip(SR), D0 + SHIFT + 0.02, 1.0)                 # the loop tail (sound_tg_open): the form drops
    S.add(fx, O.pat(SR), D0 + SHIFT + 0.29, 1.0)
    music = np.zeros(total)
    S.add(music, S.bed(RS(16.15)), 0.0, 1.0)
    bed_loop(music, RS(31.55), M.DURATION)                        # through the tail to the seam, ends on IV
    room = S.lp(S.rng.standard_normal(total), 160) * 0.05
    venv = S.lp(np.abs(voice), 4800)
    duck = 1 - 0.55 * np.clip(venv / 0.05, 0, 1)
    out = voice + fx * duck + music * 0.14 * duck + room * duck
    out = np.tanh(out * 1.6) / 1.6
    out /= max(1.0, np.max(np.abs(out)) / 0.85)
    # the seam: no fade; bed 2 runs to the last frame and rings over into frame 0 (bed_loop)
    sf.write("tg_mix_v5.wav", np.stack([out, out], 1).astype(np.float32), SR)
    nf = int(round((M.DURATION - SHIFT) * 30))             # v4's clock (the lips json tg_visemes_v5 reads)
    lips = {"DON": [0.0] * nf, "SOF": [0.0] * nf, "PAM": [0.0] * nf, "ROB": [0.0] * nf, "lines": []}
    hop = SR // 30
    for who, txt, t0, a in takes:
        e = np.array([np.sqrt(np.mean(a[j:j + hop] ** 2)) for j in range(0, len(a), hop)])
        e = e / e.max()
        f0 = int(round(t0 * 30))
        for j, v in enumerate(e):
            if f0 + j < nf:
                lips[who][f0 + j] = round(float(v), 3)
        lips["lines"].append([who, txt, round(t0, 3), round(t0 + len(a) / SR, 3)])
    json.dump(lips, open("tg_lips_v5.json", "w"))
    print("peak", round(float(np.max(np.abs(out))), 3), "s", round(total / SR, 3))


if __name__ == "__main__":
    mix()
