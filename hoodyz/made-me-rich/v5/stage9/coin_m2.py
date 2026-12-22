"""Stage 9 coin pick, M2 polish (Tomas 14 Dec): open pincer 8-16 shuts on the coin, straight up out of the cup 16-20,
back to itself 20-28, settle 28-32; Hoody holds the cup in one fist, the other hand: flinch 28-32, up 32-40,
palm up 40-48, hold; his pupils on the coin. Its other hand stays down on the door. One clip at 540 px."""
import sys, os, math, subprocess
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import g3, car3, props
g3.SEATED_LEGS[0] = True; car3.CUSHIONS[0] = True; car3.FAR_SEAT_DX[0] = 50; g3.SEAT2[0] = True; car3.STACK_LAYERS[0] = 3
g3.LAP_STYLE[0] = 'cushion'; g3.GRIP_STYLE[0] = 'wrap'; g3.UP_OPT[0] = 'C'; g3.P4[0] = True; props.CUP_P4[0] = True; g3.CASH_SIDE[0] = (-62, .42, 6)
C3, SC, CV = g3.C3, g3.SC, g3.CV
cg = 1770; kd = (cg - SC.VP[1]) / (SC.NEAR_Y - SC.VP[1]); k = 740 / C3.E * kd; mx = 740
hgy = 1900; hk = (hgy - SC.VP[1]) / (SC.NEAR_Y - SC.VP[1]); s = g3.HS * hk; hx_ = 440 + g3.HX9[0]
neck = hgy - 476 * s; shL = (hx_ - (92 * 1.1 * s - 14 * s), neck + 18 * s)
RS = C3.E * .6 / 464 * k; rgy = cg + (C3.STACK_TOP + 60 * C3.E * .6 / 464 - C3.GROUND) * k + (C3.stack_top() - C3.STACK_TOP) * k + g3.SIT_DROP[0] * RS
cup = g3.P4_CUP[0]; CK = g3.T3_CUP_K * hk; mouth = (cup[0] + 8, cup[1] + 40 - 150 * CK)
PL = g3.P.PINCER_L * RS; R = 26 * g3.COIN_K[0] * RS; ROT = -.08
C0 = (mouth[0] + 2, mouth[1] + .35 * R)                                  # the coin standing in the cup, its top out
CDY = .30 * R                                                            # the coin hangs from the pincer's tips by its top: the fingers on its edge, its face clear
C0 = (C0[0], C0[1] + CDY); GRIP = (C0[0], C0[1] - PL - CDY); A = (GRIP[0], GRIP[1] - 40); V = (GRIP[0], mouth[1] - R - PL - CDY - 4); UP = g3.P4_UP2[0]; OVS = (UP[0] + 6, UP[1] - 4)
ease = lambda t: t * t * (3 - 2 * t); lerp = lambda a, b, t: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
L = (112 + 104) * s
HANG = g3.g2.reach(shL, (shL[0] - 40 * s, shL[1] + 300 * s), .88, L)
FLINCH = (HANG[0] + 6, HANG[1] - 14)
CHEST = (shL[0] - 90, shL[1] + 120)                                   # out to his side at the waist, elbow bent, palm up: 'Seriously?' (never above the chest, never across his body)
DOOR = (mx + 70 * RS, cg + (C3.BELT - C3.GROUND) * k - 6); P_DOOR = g3.solve_arm(mx, rgy, RS, 1, DOOR, ROT)[1]   # its other hand stays down on the door (locked)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import hoody_arm_keys as HK
def HKpose(f):
    """(upper arm out, elbow) per frame from Tomas' approved keys 0/32/36/44 (+64): hang to 28, flinch 28-32, up 32-44."""
    ks = [(0, HK.KEYS[0]), (28, HK.KEYS[0]), (32, HK.KEYS[32]), (36, HK.KEYS[36]), (44, HK.KEYS[44]), (64, HK.KEYS[64])]
    for (f0, a0), (f1, a1) in zip(ks, ks[1:]):
        if f0 <= f <= f1:
            t = ease((f - f0) / (f1 - f0)) if f1 > f0 else 0
            return a0[0] + (a1[0] - a0[0]) * t, HK.no_gap(a0[1] + (a1[1] - a0[1]) * t)
    return HK.KEYS[64]
seq = []
for f in range(65):
    o = {'one_hand': True, 'clip_y': mouth[1] + 1, 'coin_dy': CDY}
    if f < 8: ph, hand, opn = 'open', A, .55
    elif f < 16: t = ease((f - 7) / 8); ph, hand, opn = 'open', lerp(A, GRIP, t), .55 * (1 - ease(max(0, (f - 13) / 3)))   # shuts only on arrival
    elif f < 20: ph, hand, opn = 'grip', lerp(GRIP, V, ease((f - 15) / 4)), 0
    elif f < 28: ph, hand, opn = 'up', lerp(V, OVS, ease((f - 19) / 8)), 0
    elif f < 32: ph, hand, opn = 'up', lerp(OVS, UP, ease((f - 27) / 4)), 0
    else: ph, hand, opn = 'up', UP, 0
    if f < 16: o['coin_in_cup'] = C0; o['no_tip_coin'] = True
    if f >= 26:                                                                            # 16 Dec: it looks the coin over (a turn, 28-36) and holds it out to its side, away from the chain
        u = min(1, (f - 26) / 8); o['pang'] = math.pi / 2 - .75 * ease(u)
        if 28 <= f <= 36: o['coin_sx'] = max(.12, abs(math.cos(math.pi * (f - 28) / 8)))
    o['opn'] = opn
    # Hoody: eyes on the coin from 22, smile off 24, brows 26 (+2/+4/+6 after it clears the rim at ~20)
    o['gz'] = 0 if f < 22 else min(18, 4.5 * (f - 21))
    o['face'] = 'hopeful' if f < 24 else 'disbelief' if f < 26 else 'aghast'
    od, ed = HKpose(f); Hh, Eh = HK.arm_key(shL, s, od, ed)
    bd = min((-1, 1), key=lambda b_: math.hypot(*(p - q for p, q in zip(CV.F.ik2(shL, Hh, 112 * s, 104 * s, b_)[0], Eh))))
    if f >= 46: Hh = (Hh[0], Hh[1] + 3 * math.sin(2 * math.pi * (f - 46) / 18))                    # the hold breathes
    fr = (Hh, 'palm' if f >= 40 else None); o['freeBd'] = bd; o['freeTs'] = 1                                         # the thumb on top (Tomas 14 Dec)
    if f in (38, 39): o['head'] = {'blink': True}                                                     # a blink before the helpless gesture
    if f >= 40: o['gz'] = -12                                                                         # from the coin to his own empty palm
    o['freeL'] = fr; o['poseR'] = P_DOOR; o['R_door'] = True                                          # the elbow low at his side, the forearm out: one bend all through (no flip)
    seq.append((ph, hand, o))
def poses():
    """The whole M2 sequence with the solved claw pose per frame: [(state, OVR dict)] (also used by the still keys)."""
    out = []
    for ph, hand, o in seq:
        o = dict(o); o['poseL'] = g3.solve_fine(mx, rgy, RS, -1, hand, ROT, a2r=(-170, -29))[1]; out.append((ph, o))
    return out


if __name__ == '__main__':
    os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    os.makedirs('stage9/coin_M2b', exist_ok=True); prev = None; worst = 0; rep = []
    for i, (ph, hand, o) in enumerate(seq):
        b = g3.solve_fine(mx, rgy, RS, -1, hand, ROT, a2r=(-170, -29))
        if prev and abs(b[1][0] - prev[0]) + abs(b[1][1] - prev[1]) > 40: rep.append(('jump', i, prev, b[1]))
        prev = b[1]; worst = max(worst, b[0]); o['poseL'] = b[1]
        g3.OVR.clear(); g3.OVR.update(o); g3.REPORT.clear()
        S = g3.T3_frame(ph); S.write_to_png('stage9/coin_M2b/%04d.png' % i)
        rep.append((i, ph, round(b[0], 1), g3.REPORT.get(('T3', 'cup fist miss (%s)' % ph, 'px'))))
    g3.OVR.clear()
    print('worst claw miss', round(worst, 1)); print([r for r in rep if r[0] == 'jump' or (isinstance(r[2], float) and r[2] > 1)])
    print('cup fist miss', max(r[3] for r in rep if r[0] != 'jump' and r[3] is not None))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '30', '-i', 'stage9/coin_M2b/%04d.png', '-vf', 'scale=540:960', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', 'stage9/mmr5_s9_coin_M2b_540.mp4'], check=True)
