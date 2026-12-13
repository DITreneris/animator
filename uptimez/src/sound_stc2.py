"""Sound for cut 2 (shot list v1): sound_stc's synths, bed, room and master, with the effects moved to the new cut's
contact frames. The lines are cut 2's (stc_cut2 sets stc_timing.LINES). Usage: python3 sound_stc2.py OUT.wav"""
import sys
import stc_cut2 as C                                      # first: the cut's lines and its hands set-up
import sound_stc as SS
import sound_pt_loop as S

F = 1 / 30.0
SS.SFX = [
    (lambda: SS.rustle(0.9, 50, 1), 0.0, 0.30),                  # 1: the pages blow out of the Cloud
    (S.pat, 11 * F, 0.55),                                       # the pink page slaps the lens
    (lambda: S.whoosh(0.7), 21 * F, 0.22),                       # 2: the gust through the window
    (lambda: SS.rustle(0.7, 30, 2), 21 * F, 0.18),
    (lambda: SS.rustle(0.9, 26, 3), 56 * F, 0.16),               # 4: pages past Pam
    (lambda: S.whoosh(0.5), 98 * F, 0.20),                       # 6: the pink page past her hand
    (lambda: S.whoosh(0.4), 126 * F, 0.18),                      # 7: in through his door
    (S.pat, 139 * F, 0.40),                                      # it lands on his desk
    (lambda: S.whoosh(0.4), 197 * F, 0.10),                      # 10: the horns come up in his fist (the cut)
    (lambda: S.whoosh(0.3), 224 * F, 0.12),                      # 11: up, with the horns
    (lambda: S.gasp(0.3), 266 * F, 0.28),                        # 12: RUSH out of breath
    (lambda: S.gasp(0.3), 266 * F + 0.6, 0.22),
    (SS.click, C.PRESS * F, 0.55),                               # 15: CLICK.
    (SS.ok_chime, 346 * F, 0.30),                                # 16: Saved to cloud
    (lambda: SS.rustle(1.0, 28, 4), 364 * F, 0.18),              # 17: the pages leave the laptop
    (lambda: S.whoosh(0.6), 392 * F, 0.16),                      # 18: out of the window
    (SS.warn_ding, 438 * F, 0.34),                               # 20: Storage: full
    (lambda: SS.inhale(0.4), 534 * F, 0.45),                     # 22: ah...
    (lambda: SS.inhale(0.42), 546 * F, 0.55),                    # ah... (to the seam)
    (SS.achoo, -0.12, 0.95),                                     # ...CHOO on frame 0
]

if __name__ == "__main__":
    SS.main(sys.argv[1])
