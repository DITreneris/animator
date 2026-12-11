"""Saved to Cloud: the bars and the lines, set from the measured voices (10 Dec, Kokoro, the series' voices).
40 beats of 14 frames (18.7 s). Measured: Bless you. 0.82 · Nice. Shared. (Pam) 0.95 · Nice. Shared. (Don) 0.90 ·
Everything backed up? 1.12 · Saved to cloud. 1.29 · Storage: full. 1.22 · Don't sneeze. 0.75 (s).
Bar 5 takes six beats for its look, look, half a second of nothing and the line; bar 8 five for two lines; bars 2
and 6 give one each (their lines fit four)."""
BEAT = 14
BEATS = (4, 4, 4, 4, 6, 4, 5, 5, 4)
STARTS = [sum(BEATS[:i]) * BEAT for i in range(len(BEATS))]
N = sum(BEATS) * BEAT
F = 1 / 30.0
T = [f * F for f in STARTS]
# (who, line, start s, the most it may take)
LINES = [("LAPTOP", "Bless you.", T[0] + 0.85, 0.90),           # after ACHOO and the slap on the lens
         ("PAM", "Nice. Shared.", T[1] + 0.55, 1.05),          # the laptop's card, then her, not looking up
         ("DON", "Nice. Shared.", T[4] + 1.30, 0.95),          # page 0.45 s, Pam 0.35 s, 0.5 s of nothing, then this
         ("DON", "Everything backed up?", T[5] + 0.25, 1.20),
         ("LAPTOP", "Saved to cloud.", T[6] + 0.90, 1.30),     # after the press and the pull out of the window
         ("LAPTOP", "Storage: full.", T[7] + 0.15, 1.25),
         ("RUSH", "Don't sneeze.", T[7] + 1.53, 0.78)]         # ends with the bar; bar 9 is the ah… ah…


def check():
    ends = T[1:] + [N * F]
    for who, line, t0, fit in LINES:
        bar = max(i for i, t in enumerate(T) if t <= t0)
        assert t0 + fit <= ends[bar] + 1e-6, (line, t0 + fit, ends[bar])


if __name__ == "__main__":
    check()
    print(N, "frames,", round(N * F, 2), "s; bars", [round(t, 2) for t in T])
