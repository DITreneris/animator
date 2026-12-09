"""Lip sync for the Prompt Telephone loop: the repo's method (tg_visemes.py from day1_visemes.py; lessons 85, 256,
273; docs/rules-lipsync.md). Each line's phonemes (Kokoro's phonemizer) are spread over the VOICED span of its own
take as the mix places it (sound_pt_loop.say and LINES: measured, not typed), vowels longer, every m/b/p and f/v
kept as a drawing, on the 12 fps drawing grid. Writes pt_lips.json: {"DON"|"PAM"|"RUSH": [code per 1/12 s]} over
one loop. Run after any change to the lines or the bar length:  python3 pt_lips.py"""
import json
import os
import numpy as np
import sound_pt_loop as S
from tg_visemes_map import MAP, VOWELS, SKIP

HERE = os.path.dirname(os.path.abspath(__file__))


def phones(text):
    out = []
    for ch in S.K.tokenizer.phonemize(text, "en-us"):
        if ch == "ː" and out:
            out[-1][1] += 1.0
        elif ch not in SKIP:
            out.append([MAP.get(ch, "C"), 2.2 if ch in VOWELS else (1.3 if MAP.get(ch) == "M" else 1.0)])
    return out


def main():
    steps = int(round(S.P.L * 12))
    vis = {w: [""] * steps for w in ("DON", "PAM", "RUSH")}
    for who, text, t0, fit in S.LINES:
        if who not in vis:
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
        for i, code in enumerate(seq):
            vis[who][(s0 + i) % steps] = code
        print(f"{who:5s} {text:34s} {ts:6.2f}-{te:6.2f}  {''.join(c for c, _ in ph)} -> {''.join(seq)}")
    # word cues for Don's first line: its three shouts are the take's three voiced stretches (gaps at the "!")
    who, text, t0, fit = S.LINES[0]
    x = S.say(who, text, fit)
    hop = S.SR // 100
    e = np.array([np.sqrt(np.mean(x[i:i + 4 * hop] ** 2)) for i in range(0, len(x) - 4 * hop, hop)])   # 40 ms RMS, 10 ms hop
    n = len(e)
    order = [i for i in np.argsort(e) if 0.15 * n < i < 0.92 * n]    # the two deepest dips, 0.3 s apart: the "!"s
    d1 = order[0]
    d2 = next(i for i in order if abs(i - d1) > 30)
    d1, d2 = sorted((d1, d2))
    v0 = int(np.argmax(e > 0.1 * e.max()))
    cues = {"BOLD!": t0 + (v0 + 0.5 * (d1 - v0)) / 100, "AUTHENTIC!": t0 + (d1 + 3) / 100, "VIRAL!": t0 + (d2 + 3) / 100}
    print("cues", {k_: round(v, 2) for k_, v in cues.items()})
    vis["cues"] = cues
    json.dump(vis, open(os.path.join(HERE, "pt_lips.json"), "w"))


if __name__ == "__main__":
    main()
