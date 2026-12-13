"""Lip sync for the Saved to Cloud loop: pt_lips.py's method (rules-lipsync 3.1) on stc_timing.LINES.
Writes stc_lips.json: {"DON"|"PAM"|"RUSH": [code per 1/12 s]}. Run after any change to the lines or the bars."""
import json
import os
import numpy as np
import sound_pt_loop as S
import stc_timing as SD
from pt_lips import phones

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    steps = int(np.ceil(SD.N * SD.F * 12))
    vis = {w: [""] * steps for w in ("DON", "PAM", "RUSH")}
    for who, text, t0, fit in SD.LINES:
        if who not in vis:                                                 # the laptop has no mouth
            continue
        a = np.abs(S.say(who, text, fit))
        n30 = S.SR // 30
        env = np.array([a[i:i + n30].max() for i in range(0, len(a), n30)])
        voiced = np.where(env > 0.12)[0]
        ts, te = t0 + voiced[0] / 30, t0 + (voiced[-1] + 1) / 30
        s0 = int(round(ts * 12)); s1 = max(int(round(te * 12)), s0 + 1)
        ph = phones(text)
        total = sum(w for _, w in ph)
        bounds, acc = [], 0.0
        for code, w in ph:
            bounds.append((acc / total, (acc + w) / total, code)); acc += w
        n = s1 - s0
        seq = [next(c for a_, b_, c in bounds if a_ <= (i + 0.5) / n < b_ or b_ == 1.0) for i in range(n)]
        for a_, b_, code in bounds:
            if code in ("M", "F"):
                i = min(n - 1, int((a_ + b_) / 2 * n))
                if code not in seq[max(0, i - 1):i + 2]:
                    seq[i] = code
        alt = {"E": "C", "C": "E", "A": "C", "O": "U", "U": "O"}          # a shape held three drawings reads as a stuck mouth
        for i in range(1, n - 1):                                          # (motion gate: 43 % on "New version."): the middle one
            if seq[i - 1] == seq[i] == seq[i + 1] and seq[i] in alt:       # goes to its nearest neighbour
                seq[i] = alt[seq[i]]
        for i in range(n - 1):                                             # and a pair is split the same way when it is a vowel
            if seq[i] == seq[i + 1] and seq[i] in ("A", "U", "E") and (i == 0 or seq[i - 1] != alt[seq[i]]):
                seq[i + 1] = alt[seq[i]]
        for i, code in enumerate(seq):
            vis[who][(s0 + i) % steps] = code
        print(f"{who:5s} {text:22s} {ts:6.2f}-{te:6.2f} (frames {ts*30:5.0f}-{te*30:5.0f})  {''.join(seq)}")
    json.dump(vis, open(os.path.join(HERE, "stc_lips.json"), "w"))


if __name__ == "__main__":
    main()
