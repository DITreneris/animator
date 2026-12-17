"""Stage 9 hardest-move test: the coin pick (C, seated MY AI, po 4 / U2), Tomas 14 Dec. One clip at 540 px.
Timing from the car audit: approach 0-3, into the cup 4-6, close 7-9, lift 10-21; Hoody: gaze +2, smile off +4, brows +6."""
import sys, os, math, subprocess
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import g3, car3, props
from PIL import Image
g3.SEATED_LEGS[0] = True; car3.CUSHIONS[0] = True; car3.FAR_SEAT_DX[0] = 50; g3.SEAT2[0] = True; car3.STACK_LAYERS[0] = 3
g3.LAP_STYLE[0] = 'cushion'; g3.GRIP_STYLE[0] = 'wrap'; g3.UP_OPT[0] = 'C'; g3.P4[0] = True; props.CUP_P4[0] = True; g3.CASH_SIDE[0] = (-62, .42, 6)
C3, SC = g3.C3, g3.SC
cg = 1770; kd = (cg - SC.VP[1]) / (SC.NEAR_Y - SC.VP[1]); k = 740 / C3.E * kd; mx = 740
hk = (1900 - SC.VP[1]) / (SC.NEAR_Y - SC.VP[1])
RS = C3.E * .6 / 464 * k; rgy = cg + (C3.STACK_TOP + 60 * C3.E * .6 / 464 - C3.GROUND) * k + (C3.stack_top() - C3.STACK_TOP) * k + g3.SIT_DROP[0] * RS
cup = g3.P4_CUP[0]; CK = g3.T3_CUP_K * hk; mouth = (cup[0] + 8, cup[1] + 40 - 150 * CK); coin = (mouth[0] + 10, mouth[1] - 4)
PL = g3.P.PINCER_L * RS
OPEN = (coin[0], coin[1] - PL - 30); GRIP = (coin[0], coin[1] - PL); UP = g3.P4_UP[0]; A0 = (OPEN[0] + 20, OPEN[1] - 25)
DOOR = (mx + 70 * RS, cg + (C3.BELT - C3.GROUND) * k - 6); THUMB = (mx + 120 * RS, rgy - 280 * RS - 20 * RS + 40)
ease = lambda t: t * t * (3 - 2 * t)
lerp = lambda a, b, t: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
COIN_R = 26 * g3.COIN_K[0] * RS
sf = lambda q, t, rot=-.08: g3.solve_fine(mx, rgy, RS, q, t, rot)
MODE = os.environ.get('MODE', 'M1')                                                                    # M1: up to its chest (U2), M2: just out of the cup (C), the arm never swings
P_OPEN, P_GRIP, P_UP = sf(-1, OPEN)[1], sf(-1, GRIP)[1], sf(-1, UP)[1]
if MODE == 'M2':
    UP = g3.P4_UP2[0]; P_UP = g3.solve_arm(mx, rgy, RS, -1, UP, -.08, a2r=(-120, -29))[1]
    print('M2 up miss', g3.solve_arm(mx, rgy, RS, -1, UP, -.08, a2r=(-120, -29))[0])
P_A0 = (P_OPEN[0], P_OPEN[1] + (12 if P_OPEN[1] > 0 else -12))                                         # the elbow a little more bent: the pincer back, off the cup
P_DOOR, P_THUMB = g3.solve_arm(mx, rgy, RS, 1, DOOR, -.08)[1], sf(1, THUMB)[1]
print('keys', P_A0, P_OPEN, P_GRIP, P_UP, P_DOOR, P_THUMB)
pl = lambda a, b, t: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
LEAD = 10; seq = []
for f in range(LEAD): seq.append(('open', P_A0))
for f in range(4): seq.append(('open', pl(P_A0, P_OPEN, ease((f + 1) / 4))))                          # 0-3 approach
for f in range(3): seq.append(('open', pl(P_OPEN, P_GRIP, ease((f + 1) / 3))))                        # 4-6 into the cup
for f in range(3): seq.append(('grip', P_GRIP))                                                         # 7-9 close
for f in range(12): seq.append(('up', pl(P_GRIP, P_UP, ease((f + 1) / 12))))                          # 10-21 lift
for f in range(34): seq.append(('up', P_UP))
import silh_test as ST_
hand = lambda p: ST_.hand_rot(mx, rgy, RS, -1, p, -.08, None)
clear = next(i for i, (ph, p) in enumerate(seq) if ph == 'up' and hand(p)[1] + PL + COIN_R < mouth[1] - 2)
print('coin clears the rim at frame', clear, 'of', len(seq))
os.makedirs('stage9/coin_%s' % MODE, exist_ok=True); rep = []
for i, (ph, L) in enumerate(seq):
    o = {'poseL': L, 'clip_y': mouth[1] + 1 if ph in ('grip', 'up') else None}
    d = i - clear
    o['gz'] = 6 if d >= 2 else 0
    o['face'] = 'aghast' if d >= 6 else 'disbelief' if d >= 4 else 'hopeful'
    if ph == 'up' and MODE == 'M2': o['poseR'] = P_DOOR                                                  # M2: its other hand stays on the door: casual
    if ph == 'up' and MODE == 'M1':
        tr = min(1, max(0, (i - clear - 9) / 9)); o['poseR'] = pl(P_DOOR, P_THUMB, ease(tr)); o['thumb'] = tr >= 1
    g3.OVR.clear(); g3.OVR.update(o); g3.REPORT.clear()
    S = g3.T3_frame(ph); f = ('stage9/coin_%s/' % MODE) + '%04d.png' % i; S.write_to_png(f)
    rep.append((i, ph, g3.REPORT[('T3', 'claw miss (%s)' % ph, 'px')]))
g3.OVR.clear()
print('worst claw miss', max(r[2] for r in rep), [r for r in rep if r[2] > 1])
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '30', '-i', 'stage9/coin_%s/%%04d.png' % MODE, '-vf', 'scale=540:960', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', 'stage9/mmr5_s9_coin_%s_540.mp4' % MODE], check=True)
