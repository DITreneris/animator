"""Anatomy gate: Hoody and MY AI hands are the animator Gemini cut-outs.
Usage: python3 anatomy.py
"""
import sys
from math import atan2, cos, degrees, sin
from pathlib import Path

sys.argv = ['film.py']
import film as g

ALLOWED = {'fist', 'reach', 'palm', 'claw'}
KEYS = (0, 36, 70, 94, 175, 218, 265, 295, 434)
HOODY_HAND_KEYS = {0, 70, 265, 295}
HERE = Path(__file__).resolve().parent
NEED = (
    'hoody_H6_bold.png',
    'hoody_H8_bold.png',
    'hoody_H12_bold.png',
    'myai_R1_bold.png',
)


def main():
    bad = []
    film = (HERE / 'film.py').read_text(encoding='utf-8')
    hands = HERE / 'hands'
    for name in NEED:
        if not (hands / name).is_file():
            bad.append(f'A5 missing Gemini hand {name}')
    if 'hands-gemini-v1' not in film:
        bad.append('A5 film.py does not name the Gemini hand library')
    if 'for yy in (-7,1,9)' in film or 'for yy in (-6,1,8)' in film:
        bad.append('A5 film.py still draws the parody knuckle stamp')
    if 'rr(c,-16,-15,32,30,11)' in film or 'rr(c,-22,-18,40,36,13)' in film:
        bad.append('A5 film.py still draws a rounded-rectangle hand')

    kinds = set()
    for i in range(g.NF):
        g.frame(i)
        if not g.HANDLOG:
            continue
        for _, who, kind in g.HANDLOG:
            kinds.add(kind)
            if kind not in ALLOWED:
                bad.append(f'A4 f{i} {who} hand {kind!r}')
        hoody_n = sum(1 for _, who, _ in g.HANDLOG if who == 'hoody')
        ai_n = sum(1 for _, who, _ in g.HANDLOG if who == 'ai')
        if hoody_n > 2:
            bad.append(f'A4 f{i} Hoody has {hoody_n} hands')
        if ai_n > 2:
            bad.append(f'A4 f{i} MY AI has {ai_n} hands')
        for _, who, fore, hand, wrist, sh, target, clamp in g.ARMLOG:
            if clamp:
                bad.append(f'A6 f{i} {who} wrist missed target')
            if who == 'hoody':
                kit = min(g.HOODY_SH, key=lambda p: (p[0] - sh[0]) ** 2 + (p[1] - sh[1]) ** 2)
                if kit is None or ((sh[0] - kit[0]) ** 2 + (sh[1] - kit[1]) ** 2) ** 0.5 > 8:
                    bad.append(f'A6 f{i} Hoody arm does not start at the shoulder')
                off = abs(degrees(atan2(sin(hand - fore), cos(hand - fore))))
                if off > g.WRIST:
                    bad.append(f'A6 f{i} Hoody wrist {off:.0f} deg off forearm')
            else:
                off = abs(degrees(atan2(sin(hand - fore), cos(hand - fore))))
                if off > 8:
                    bad.append(f'A6 f{i} MY AI hand {off:.0f} deg off forearm')
        if i in KEYS:
            if i in HOODY_HAND_KEYS and hoody_n < 1:
                bad.append(f'A4 f{i} Hoody hand missing')
            if i not in {434} and ai_n < 1:
                bad.append(f'A4 f{i} MY AI hand missing')

    out = HERE / 'anatomy'
    out.mkdir(exist_ok=True)
    for i in KEYS:
        g.frame(i).write_to_png(str(out / f'F{i:03}.png'))

    print(f'hands logged kinds | {sorted(kinds)}')
    print(f'A7 sheets | {out}')
    if bad:
        for line in bad[:40]:
            print('FAIL', line)
        if len(bad) > 40:
            print(f'FAIL {len(bad) - 40} more')
        print('ANATOMY FAIL')
        sys.exit(1)
    print('ANATOMY PASS')


if __name__ == '__main__':
    main()
