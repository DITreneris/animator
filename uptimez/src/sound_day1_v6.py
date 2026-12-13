"""Day One v4 rough cut 13 sound: sound_day1_v5's mix plus Pam's one word (grill 9 Dec 19:37, "Don.", picked B: no new
TTS). The take is Secret Santa's ss_takes/07.npy ("Don... what would you like Santa to bring?", bf_emma, 48 kHz), cut
after "Don..." at the first pause, at the dialogue's level, on the frame her "Don." bubble opens (day1_film_bp.PAM_LINE).
Usage: python3 sound_day1_v6.py ../sofia-day-one/uptimez_day1_loop_v3_1080.mp4 [gain_db]  -> day1_mix_v6.wav"""
import sys
import numpy as np
import sound_day1_v5 as s5

CUT = 0.31                                                  # the envelope's first dip (20 ms windows 15-18) after "Don..."


def pam_don():
    a = np.load("ss_takes/07.npy")[:int(CUT * s5.SR)].copy()
    n = int(0.04 * s5.SR)
    a[-n:] *= np.linspace(1, 0, n)                          # out on the vowel's tail, no click
    return a / np.sqrt(np.mean(a[:int(0.25 * s5.SR)] ** 2)) * 0.085


def film_time(raw):
    import day1_film_bp as b
    f = next(f for f in range(b.film.OPEN_N, b.film.MID_END) if b.plan(f)["raw"] >= raw)
    return f / s5.FPS


if __name__ == "__main__":
    import day1_film_bp as b
    gain = 10 ** (float(sys.argv[2]) / 20) if len(sys.argv) > 2 else 1.0
    mix = s5.build(sys.argv[1])
    t0 = film_time(b.PAM_LINE[0]) + 0.03
    s5.add(mix, pam_don(), t0)
    mix = 0.89 * np.tanh(mix * gain / 0.89)
    s5.write(mix, "day1_mix_v6.wav")
    print(f"Pam 'Don...' at {t0:.2f} s; peak {np.abs(mix).max():.3f}")
