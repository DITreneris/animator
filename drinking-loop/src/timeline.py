"""ONE MORE.: one clock. 225 frames = 7.5 s = five bars of 3/4 at 120 BPM (a beat = 0.5 s).
Frame 0 is the sip: the glass at his lips.

0.0-0.8 sip (the level drops, the jaw dips) | 0.8-1.2 swallow | 1.0-2.4 the sip climbs the tube, the
bellows fill | 2.4-3.3 reward: a warm glow spreads over the brain, the lids droop, the face warms |
3.3-4.5 the brain lets go, the glass is lowered and refills up its stem | 4.5-5.4 refusal: lips pressed,
eye away, chin back | 5.4-5.9 freedom | 5.9-6.4 craving: flickers in the front folds, the brain presses
the cradle | 6.4-7.5 the yank: the brain leans back, the rope snaps taut, the glass is back at his lips."""
import numpy as np

N, FPS, T = 225, 30, 7.5


def sm(x):
    x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)


def win(u, a, b, ramp=0.15):
    return sm((u - a) / ramp) * (1 - sm((u - b) / ramp))


def spring(x, k=5.0, w=8.0):
    """0 -> 1 with an overshoot that settles: brass with weight."""
    x = np.clip(x, 0, 1)
    y = 1 - np.exp(-k * x) * np.cos(w * x)
    e = sm((x - 0.75) / 0.25)
    return y * (1 - e) + e


def bump(u, a, d):
    """A single smooth hump starting at a, lasting d."""
    x = (u - a) / d
    return float(np.sin(np.pi * np.clip(x, 0, 1)) ** 2)


def tug_lift(u):
    """Each tug lifts the glass a little toward him: the lever answers the rope."""
    return sum(0.08 * bump(u, t0 + 0.02, d) for t0, d in ((5.92, 0.20), (6.15, 0.15), (6.33, 0.10)))


def state(c):
    u = (c / FPS) % T
    # the glass: 0 at the lips .. 1 at rest
    p = state_p(c) - (tug_lift(u) if u < YANK[0] else 0.0)
    # the brain's lean (deg, the front lifts): holds through the sip, lets go as the glass goes down,
    # rises with the craving and jerks back on the yank
    lean = 5.0 * (1 - sm((u - 3.3) / 1.0))
    tugs = sum(3.0 * bump(u, t0, d) for t0, d in ((5.92, 0.20), (6.15, 0.15), (6.33, 0.10)))   # three tugs, quicker each time
    if u >= 5.9: lean = tugs
    if u >= 6.42: lean = max(tugs, 5.0 * spring((u - 6.42) / 0.5, 7.0, 11.0))
    # the cognac: drunk at the sip, refilled up the stem at rest
    level = 1 - 0.30 * sm(u / 0.32) - 0.25 * sm((u - 0.40) / 0.32)          # two gulps
    if u >= 3.9:                                                         # fills to the brim, a hair past, trembles, settles
        x = (u - 3.9) / 0.8
        level = 0.45 + 0.59 * sm(x) - 0.04 * sm((u - 4.7) / 0.3) + (0.012 * np.exp(-(u - 4.7) * 6) * np.sin(2 * np.pi * 7 * (u - 4.7)) if u > 4.7 else 0.0)
    refill = win(u, 3.9, 4.9, 0.1)
    # the sip's journey: chin -> tube -> bellows
    slug = float(sm((u - 1.0) / 0.9))                                    # the sip climbs fast ...
    bell = 0.32 * sm((u - 1.65) / 0.3) * (1 - sm((u - 2.15) / 0.3)) - 0.24 * bump(u, 2.15, 1.0)   # ... and the bellows heave with it
    reward = win(u, 1.9, 3.3, 0.25)
    spread = sm((u - 1.9) / 0.6)
    sway = 2.0 * bump(u, 1.85, 1.3)                                      # the drink hits: his head sinks back
    smile_ = bump(u, 2.0, 1.0)
    lids = max(win(u, 2.55, 4.3, 0.3), 0.6 * bump(u, 1.85, 1.3))
    warmth = sm((u - 2.4) / 0.6) * (1 - sm((u - 4.0) / 1.5))
    # the man
    lips_open = 1 - sm((u - 3.3) / 0.25)
    if u >= 6.9: lips_open = sm((u - 6.9) / 0.45)
    press = win(u, 4.5, 6.88, 0.12)
    chin = win(u, 4.6, 7.0, 0.3)
    away = sm((u - 4.7) / 0.2) * (1 - sm((u - 5.92) / 0.08))            # looks away until the first tug ...
    track = sm((u - 5.92) / 0.08) if u >= 5.9 else (1 - sm((u - 2.4) / 0.4))   # ... then the eye flicks to the glass and follows it to his lips
    # the jaw: open on the rim from 7.25 s, two gulps (a half-close between them), closed by 0.85 s
    if u >= 7.2: jaw = sm((u - 7.2) / 0.2)
    elif u < 0.28: jaw = 1.0
    elif u < 0.45: jaw = 1 - 0.5 * bump(u, 0.28, 0.17)
    elif u < 0.68: jaw = 1.0
    else: jaw = 1 - sm((u - 0.68) / 0.17)
    swallow = max(0.4 * bump(u, 0.30, 0.25), 0.4 * bump(u, 0.68, 0.25), bump(u, 0.8, 0.45))
    kick = bump(u, 0.95, 0.3)
    turn = 4.0 * (sm((u - 4.45) / 0.35) * (u < 6.55)) * (1 - sm((u - 6.47) / 0.08))
    back = 8.0 * turn / 4.0
    contact = 1 - sm((u - 3.3) / 0.08)                                   # the rim on his lip: released the instant it leaves
    if u >= 6.85: contact = sm((u - 6.85) / 0.1)
    blink_ = bump(u, 5.5, 0.22)
    crave = win(u, 5.9, 6.75, 0.15)
    swell = bump(u, 6.0, 0.5)
    tilt = 17.0 * (1 - level) / 0.55 * (1 - sm((u - 3.3) / 0.3)) if u < 3.7 else 0.0   # he tips it further as it empties
    shut = 1.0 if u < 0.85 else (1 - sm((u - 0.85) / 0.3) if u < 1.2 else 0.0)        # eyes closed on the sip
    if u >= 7.12: shut = sm((u - 7.12) / 0.12)
    # the rope: slack at rest, taut whenever the brain pulls
    slack = float(sm(1 - lean / 1.2) * sm(p / 0.4))                     # every tug pulls the rope taut
    # the slosh: the liquid lags the glass's turn
    dp = (state_p(c + 0.5) - state_p(c - 0.5)) * FPS
    ring = lambda t0, a, k, f: a * np.exp(-(u - t0) * k) * np.sin(2 * np.pi * f * (u - t0)) if u >= t0 else 0.0
    settle = ring(4.35, 9.0, 6.5, 2.2) + ring(YANK[0] + YANK[1], 6.0, 7.0, 2.6)          # the cognac settles after each landing
    wob = sum(ring(t0, 7.0, 8.0, 9.0) for t0 in (5.97, 6.2, 6.36, 6.48))                 # the rope hums after each snap
    shake = ring(6.48, 1.6, 14.0, 11.0)
    settle += ring(4.65, 5.0, 9.0, 6.0)                                   # the brim trembles
    return dict(u=u, p=float(p), level=float(level), lips_open=float(lips_open), brain=float(lean),
                crave=float(crave), swell=float(swell), reward=float(reward), spread=float(spread),
                slack=slack, pulley=float(-170 * (1 - p)), slug=float(slug), bellows=float(bell),
                lids=float(lids), warmth=float(warmth), press=float(press), chin=float(chin),
                away=float(away), jaw=float(jaw), swallow=float(swallow), kick=float(kick), turn=float(turn), back=float(back), contact=float(contact), blink=float(blink_), refill=float(refill),
                slosh=float(np.clip(-dp * 5 + settle, -14, 14)), tilt=float(tilt), shut=float(shut), track=float(track), wob=float(wob), shake=float(shake), sway=float(sway), smile=float(smile_), grade=float(reward - 0.8 * win(u, 4.6, 6.5, 0.3)), glint=float(bump(u, 6.90, 0.22)), glint_pos=float(np.clip((u - 6.90) / 0.22, 0, 1)), z=max(1.0, 1 + 0.10 * (1 - float(p)) + 0.02 * bump(u, 1.85, 1.3)))   # never below 100 %: nothing outside the painting


def back_out(x, c1=1.1):
    """Eases in, swings ~5 % past, settles: a weighted arm."""
    x = sm(x); c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


YANK = (6.55, 0.36)        # 0.1 s after the rope is taut        # the rope snaps: the glass accelerates the whole way and stops dead at his lips


def state_p(c):
    u = (c / FPS) % T
    if u < 3.3: return 0.0
    if u < YANK[0]: return float(back_out((u - 3.3) / 1.1))
    x = (u - YANK[0]) / YANK[1]
    if x < 1: return float(1 - x * x)
    return float(0.035 * np.sin(np.pi * np.clip((u - YANK[0] - YANK[1]) / 0.22, 0, 1)))   # a small knock back off his lips
