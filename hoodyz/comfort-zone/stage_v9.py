"""Comfort Zone V9 - the cast on the master scene's marks (G2: the contact sheet). Rigs are the series' own, untouched:
cast_cz2 (Hoody, Eva and their canon hands), perfect-date's MY AI. Nothing is drawn over a rig's hand; props sit at the point the
rig returns. Copied here unchanged, so v1-v8 are not imported: the cat (animatic_v3.cat2) and the feet modes (keys_v1).

  python3 stage_v9.py g2 -> cz9_g2_start.png, cz9_g2_end.png (both wides), cz9_g2_contacts.png (contacts at full size + 270 px)"""
import os, sys, math, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import scene_v9 as SC
from scene_v9 import W, H, INK, hx, ell, fs, rr, txt, F, GL, BACK, MID, FRONT, SEAT_Y, SOFA, HS, AS, CS, A_X, B_X, RX, MARKS
import cast_cz2 as CV
from keyposes import A as AI                                             # MY AI (perfect-date/characters/myai.py)

# ---- feet: slippers, socks or shoes (keys_v1's swap of the rig's shoe, unchanged)
FEET = {'mode': 'shoes'}
_shoe = CV.shoe
def shoe(c, x, y, s, q, k=1.2, toe=0.0):
    m = FEET['mode']; m = m.get(q, 'shoes') if isinstance(m, dict) else m           # a dict: one mode per foot (one foot out of its slipper)
    if m == 'shoes': return _shoe(c, x, y, s, q, k, toe)
    tip = FEET.get('tip', 0)
    c.save(); c.translate(x, y + tip); c.rotate(toe); c.scale(q * s * k, s * k)
    if tip: c.translate(36, 8); c.rotate(.46); c.translate(-36, -8)                # on tiptoe: the heel up, the toes on the floor
    if m == 'slippers':                                                     # HIS SLIPPERS: the same bunny as on the floor (scene_v9.bunny), the same size
        c.scale(SC.BUNNY_K, SC.BUNNY_K); SC.bunny(c)
    else:
        c.move_to(-24, 6); c.curve_to(-26, -14, -4, -16, 10, -10); c.curve_to(26, -6, 36, 0, 36, 8); c.line_to(-24, 8); c.close_path(); fs(c, hx('c9ccd6'), 5)
        c.move_to(-8, -12); c.line_to(-8, 6); c.set_source_rgb(*hx('9aa0b0')); c.set_line_width(4); c.stroke()
    c.restore()
CV.shoe = shoe

# ---- the cat (animatic_v3.cat2, unchanged)
CATFX = {}
TAB, TAB_D, PINK, CREAM = hx('e8a04a'), hx('b56f22'), hx('f29aa6'), hx('fbe7c6')
def cat(c, x, y, s=CS, state='asleep', look=1, tilt=0., tail='up'):
    c.save(); c.translate(x, y); c.scale(s, abs(s))
    w = CATFX.get('wag', 0.)                                                 # opt-in (V9 motion): the tail's tip swings
    if tail == 'low': c.move_to(-82, -22); c.curve_to(-128, -18, -150, -30, -146 + w * .6, -54 - w * .5); c.curve_to(-144 + w * .6, -66 - w * .5, -128 + w * .6, -66 - w * .5, -126 + w * .6, -54 - w * .5)   # V9: the tail curled low on the plaid, clear of the medal
    else: c.move_to(-82, -26); c.curve_to(-150, -30, -150 + w, -110, -108 + w * 1.6, -132); c.curve_to(-96 + w * 1.6, -140, -84 + w * 1.6, -130, -92 + w * 1.6, -118)
    c.set_source_rgb(*INK); c.set_line_width(26); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke_preserve(); c.set_source_rgb(*TAB); c.set_line_width(14); c.stroke()
    ell(c, 0, -34, 92, 42); fs(c, TAB, 8)
    for i in range(4): c.arc(-50 + i * 28, -56, 20, math.pi * 1.2, math.pi * 1.8); c.set_source_rgb(*TAB_D); c.set_line_width(7); c.stroke()
    for q in (0, 1): ell(c, 40 + q * 30, -2, 18, 10); fs(c, CREAM, 6)
    hy_ = -50 - (34 if state in ('awake', 'snuggle') else 0)
    c.save(); c.translate(70, hy_); c.rotate(tilt)
    for q in (-1, 1):
        c.move_to(q * 38, -18); c.line_to(q * 34, -76); c.line_to(q * 6, -34); c.close_path(); fs(c, TAB, 7)
        c.move_to(q * 30, -26); c.line_to(q * 30, -60); c.line_to(q * 14, -36); c.close_path(); c.set_source_rgb(*PINK); c.fill()
    ell(c, 0, 0, 48, 40); fs(c, TAB, 8)
    ell(c, 0, 16, 22, 15); c.set_source_rgb(*CREAM); c.fill()
    c.move_to(-6, 8); c.line_to(6, 8); c.line_to(0, 15); c.close_path(); c.set_source_rgb(*PINK); c.fill()
    for q in (-1, 1):
        for k in (-1, 0, 1): c.move_to(q * 22, 16 + k * 6); c.line_to(q * 62, 10 + k * 12); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
        if state == 'awake': ell(c, q * 17 + look * 4, -4, 8, 10); c.set_source_rgb(*INK); c.fill()
        elif state == 'snuggle': c.arc(q * 17, 0, 9, math.pi + .3, 2 * math.pi - .3); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
        else: c.arc(q * 17, -4, 9, .2, math.pi - .2); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.restore(); c.restore()

# ---- his hero face (world_v3's, unchanged): set brows, a grin, eyes to the camera
K = F.K
K.FACES['hero'] = ('open', ('set', 'set'), 'grin')
K.FACES['realise'] = ('big', ('worried', 'worried'), 'flat')                # (faces sheet, Tomas 12 Dec) shots 9-12: shock > realise > disbelief > resent; cold 2/2 read it as a progression
K.FACES['disbelief'] = ('big', ('raised', 'flat'), 'wobble')
K.FACES['resent'] = ('half', ('angry', 'angry'), 'frown')                   # the face carries it; the arms stay as they are (no body variant read, 0/2)
K.FACES['doubt'] = ('open', ('raised', 'flat'), 'meh')                    # (G4 polish) watching the robot take his place: one brow up, the mouth unsure
K.FACES['forced'] = ('open', ('worried', 'worried'), 'grit')              # the last pose: a smile through gritted teeth, the brows giving him away
_mouth = K.mouth
def mouth(c, kind, op):
    if kind != 'grit' or op > 0: return _mouth(c, kind, op)
    rr(c, -32, 58, 64, 26, 9); fs(c, (1, 1, 1), 6)
    for xx in (-16, 0, 16): c.move_to(xx, 59); c.line_to(xx, 83)
    c.move_to(-31, 71); c.line_to(31, 71); c.set_source_rgb(*INK); c.set_line_width(3.5); c.stroke()
K.mouth = mouth
_brow = K.brow
def brow(c, q, kind):
    if kind != 'set': return _brow(c, q, kind)
    c.move_to(q * 74, -36); c.line_to(q * 20, -22); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
K.brow = brow

# ---- the cast on their marks
def hoody(c, x, expr='hero', arms=('hip', 'pointfwd'), feet='slippers', gaze=14, step=None, tiptoe=0, wet=False, step_l=None, crouch=0.0, free=None, head=None, air=0.0):
    if wet: ell(c, x + 4, MID + 12, 128, 17); c.set_source_rgba(.55, .75, 1, .3); c.fill_preserve(); c.set_source_rgba(.75, .88, 1, .55); c.set_line_width(3); c.stroke()   # a puddle under him
    SC.shadow(c, x, MID, 78 * HS * (1 - min(.5, air / 300.)), .3 * (1 - min(.6, air / 200.)))   # air: in a jump the shadow stays on the floor and shrinks
    FEET['mode'] = feet; FEET['tip'] = tiptoe; saved = dict(CV.FREE); CV.FREE.update(free or {})
    out = CV.hoody2(c, x, MID - tiptoe - air, HS, expr, 'light', gaze=gaze, arms=arms, step=step, step_l=step_l, crouch=crouch, head=head); CV.FREE.clear(); CV.FREE.update(saved); FEET['mode'] = 'shoes'; FEET['tip'] = 0
    if wet:                                                              # soaked: drops fall off his hood, sleeves and hem
        for dx, dy, k in ((-98, -150, 1.), (100, -158, 1.), (-44, -206, .9), (36, -202, .9), (-92, -96, .7), (104, -84, .7), (-40, -150, .7), (-150 * 0 + 60, -120, .6)):   # (G4 polish) water running OFF him: drips under his cuffs and hem, smaller drops falling below them (drops on his body read as sweat)
            c.save(); c.translate(x + dx, MID + dy); c.scale(k, k); c.move_to(0, -13); c.curve_to(9, 0, 8, 10, 0, 10); c.curve_to(-8, 10, -9, 0, 0, -13); c.close_path()
            c.set_source_rgb(*hx('9fd0ff')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke(); c.restore()
    return out

EVA_X = MARKS['eva_behind_sofa'][0]
EVA_HIP = GL - 285                                                       # the line she bends at, hidden behind the sofa's back (its top is GL - 310)
def unlean(pt, a):
    """A point on the set -> the rig's own (unmirrored, unleaned) coordinates, so an arm target can be given on the set."""
    dx, dy = pt[0] - EVA_X, pt[1] - EVA_HIP; ca, sa = math.cos(-a), math.sin(-a)
    return (EVA_X - (dx * ca - dy * sa), EVA_HIP + dx * sa + dy * ca)
# Her two poses (pose sheet eva_v9, Tomas 12 Dec: one hand on the phone, the free fist on her hip; nothing crosses her body):
#   him    - the rig's own 'out1': the phone level at arm's length, at Hoody (silhouette test 2/2 "photographing him")
#   selfie - a selfie WITH the robot: she leans her head to it, the arm long and up, the phone upright over them both
EVA_POSE = dict(him=dict(rig='him', lens=(EVA_X + 232 * HS + 30, BACK - 690 * HS + 112 * HS - 26)),
                selfie=dict(rig='selfie', a=.22, head=.16, phone=(338, 945), tilt=1.3, lens=(334, 928)))
_s = EVA_POSE['selfie']
CV.EVA_PH['him'] = lambda x, hy, sh_y, waist_y, s: ((x - 232 * s, sh_y - 30 * s), math.pi / 2, ((x + 70 * s, waist_y + 8 * s), -1, 'fist', -1))   # 'out1' with the phone 27 px higher: clear of the seated robot's antenna
CV.EVA_PH['selfie'] = lambda x, hy, sh_y, waist_y, s: (unlean(_s['phone'], _s['a']), math.pi / 2 - _s['tilt'] - _s['a'], ((x + 70 * s, waist_y + 8 * s), -1, 'fist', -1))
def eva(c, expr='evacalm', pose='him', gaze=26, flash=0.0):
    """Behind the sofa, mirrored (she faces right). Drawn before the sofa (it hides her from the hips down). flash: her phone's flash fires."""
    p = EVA_POSE.get(pose) or dict(rig=pose, lens=(EVA_X + 182 * HS, BACK - 690 * HS + 112 * HS + 46 * HS)); a = p.get('a', 0.); x = EVA_X   # any other name is the rig's own pose (the older sheets' 'out2')
    def fig(): c.save(); c.translate(x, BACK); c.scale(-1, 1); c.translate(-x, -BACK); CV.eva2(c, x, BACK, HS, expr, pose=p['rig'], gaze=-gaze, head_tilt=-p.get('head', 0.)); c.restore()
    if a:
        c.save(); c.rectangle(-400, EVA_HIP, W + 800, H); c.clip(); fig(); c.restore()                           # her hips and legs stand as they are
        c.save(); c.translate(x, EVA_HIP); c.rotate(a); c.translate(-x, -EVA_HIP); c.rectangle(-400, -400, W + 800, EVA_HIP + 400); c.clip(); fig(); c.restore()   # she bends at the hips
    else: fig()
    if flash:                                                            # the flash, at the phone, in her own layer (the rig's flash is a grey disc in a still)
        fx, fy = p['lens']; g = cairo.RadialGradient(fx, fy, 6, fx, fy, 120); g.add_color_stop_rgba(0, 1, 1, .92, .85 * flash); g.add_color_stop_rgba(1, 1, 1, .9, 0)
        ell(c, fx, fy, 120, 120); c.set_source(g); c.fill()
        for i in range(8):
            t = i * math.pi / 4 + .2; r1 = 62 if i % 2 == 0 else 38
            c.move_to(fx + 14 * math.cos(t), fy + 14 * math.sin(t)); c.line_to(fx + r1 * math.cos(t), fy + r1 * math.sin(t)); c.set_source_rgba(1, 1, 1, flash); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        ell(c, fx, fy, 15, 15); c.set_source_rgba(1, 1, 1, flash); c.fill()

def medal_on_chest(c, x, gy):
    """The same medal, the same size as on the hook, on a short ribbon round its neck: high on the chest, clear of the cat."""
    k = SC.MEDAL_K; cy = gy - 280 * AS + 128 * AS
    for q, col in ((-1, '33bfff'), (1, 'd63a32')):
        c.move_to(x + q * 50 * AS, gy - 280 * AS + 86 * AS); c.line_to(x + q * 26 * AS, gy - 280 * AS + 86 * AS); c.line_to(x + q * 2, cy - 30 * k); c.line_to(x + q * 20 * k, cy - 22 * k); c.close_path(); fs(c, hx(col), 4)
    ell(c, x, cy, 44 * k, 44 * k); fs(c, F.GOLD, 6); ell(c, x, cy, 30 * k, 30 * k); c.set_source_rgb(*hx('ffe27a')); c.fill()
    txt(c, '1', x, cy + 2 * k, 44 * k, hx('a8780f'), lw=0)

# ---- ROBOT_SIT, variant A2 (Tomas, 12 Dec: "A as the base"): the rig's own head, body and arms; the pelvis on the cushion; legs drawn
# in front of the cushion with the rig's limb; one slipper lower and turned out; the plaid as cloth; the cat asleep under its hand
SINK = 10                                                                # the pelvis sinks this far into the cushion
SEAT_GY = SEAT_Y + SINK + 60 * AS                                        # the rig's ground line when its body bottom rests on the seat
ARM_REST = (62, -50)                                                     # the elbow out, the forearm down, the hand flat on the cushion
ARM_CAT = (45, -119)                                                     # the elbow out towards the sofa's arm, the hand down on the cat's back (its own side: nothing crosses its chest)
CAT_LAP = (RX + 12, SEAT_Y + 46)                                         # the cat on the plaid: faces left, its head low, under the medal

def plaid_lap(c, x, top, w=236, h=44):
    """Cloth over its knees: a soft top over the thighs, sides that fall, a wavy hem, three folds; checks 1.5x bigger."""
    def path():
        c.move_to(x - w / 2 + 6, top + 10); c.curve_to(x - w / 4, top - 8, x + w / 4, top - 6, x + w / 2 - 4, top + 12)
        c.curve_to(x + w / 2 + 10, top + h * .5, x + w / 2 + 4, top + h * .8, x + w / 2 - 6, top + h + 6)
        c.curve_to(x + w / 3, top + h + 12, x + w / 5, top + h - 8, x + 4, top + h + 4)
        c.curve_to(x - w / 6, top + h + 14, x - w / 3, top + h - 10, x - w / 2 + 8, top + h - 2)
        c.curve_to(x - w / 2 - 8, top + h * .7, x - w / 2 - 6, top + h * .4, x - w / 2 + 6, top + 10); c.close_path()
    path(); c.set_source_rgb(*hx('c23b33')); c.fill()
    c.save(); path(); c.clip()
    for k in range(-2, 3): c.move_to(x + k * 54 - 4, top - 12); c.line_to(x + k * 60 - 4, top + h + 30); c.line_to(x + k * 60 + 10, top + h + 30); c.line_to(x + k * 54 + 8, top - 12); c.close_path()
    for k in (0, 1): c.rectangle(x - w, top + 22 + k * 46, 2 * w, 11)
    c.set_source_rgba(1, .92, .8, .55); c.fill()
    for fx, dx in ((x - 64, -8), (x + 6, 4), (x + 70, 10)):
        c.move_to(fx, top + 26); c.curve_to(fx + dx, top + 50, fx + dx * 1.5, top + 70, fx + dx * 2, top + h + 16); c.set_source_rgba(.35, .06, .05, .4); c.set_line_width(4); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.restore(); path(); c.set_source_rgb(*INK); c.set_line_width(8); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()

def robot_seated(c, medal=True, plaid=True, cat_on=True, slip=True, x=RX, wave=False, kick=(0., 0.), **kw):   # kick (V9 motion, opt-in): its lower legs swing up, its slippers show
    """wave: it waves at her phone with its far hand (the selfie); its other hand stays on the cushion, the cat sleeps on."""
    pet = cat_on and not wave
    gy = SEAT_GY; hipy = SEAT_Y + SINK - 6
    kw.setdefault('eye', 'happy'); kw.setdefault('tilt', 7 if cat_on else 0)
    c.save(); c.translate(x, SEAT_Y + 6); c.scale(1, .22); c.arc(0, 0, 96, 0, 2 * math.pi); c.restore(); c.set_source_rgba(.16, .26, .12, .45); c.fill()   # the cushion dips under it
    c.save(); c.rectangle(0, 0, W, H); c.rectangle(x - 62, hipy + 8, 124, 400); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.clip(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
    AI.myai(c, x, gy, AS, arms=(ARM_REST, None if pet else ('wave' if wave else ARM_REST)), **kw); c.restore()   # only the rig's standing legs are masked; the hands stay whole
    ell(c, x, hipy + 64, 84, 13); c.set_source_rgba(.1, .2, .08, .22); c.fill()                                 # (G4 polish) its legs' shadow on the sofa's front
    feet = []
    for q, drop, toe in ((-1, 0, 0.), (1, 9, .28)):
        hip = (x + q * 34 * AS, hipy); knee = (x + q * 42 * AS, hipy + 20); foot = (knee[0] + (4 if q > 0 else 0), knee[1] + 51 + (drop - 9 if q > 0 else 0))
        kq = kick[0 if q < 0 else 1]
        if kq: L_ = foot[1] - knee[1]; foot = (knee[0] + q * L_ * math.sin(kq) * .5, knee[1] + L_ * math.cos(kq))   # the shin swings out and up
        AI.limb(c, [hip, knee, foot], 34 * AS + 14, INK); AI.limb(c, [hip, knee, foot], 34 * AS, AI.WHITE); feet.append((foot, q, toe))
        c.arc(knee[0], knee[1], 15 * AS, math.pi * 1.1, math.pi * 1.9); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    for (fx, fy), q, toe in feet:
        if slip: FEET['mode'] = 'slippers'; shoe(c, fx + q * 6, fy + 4, AS, q, 1.1, toe * q); FEET['mode'] = 'shoes'
        else: ell(c, fx, fy + 6, 22 * AS, 12 * AS); fs(c, AI.WHITE, 6)
    if medal: medal_on_chest(c, x - 4, gy)
    if plaid: plaid_lap(c, x, hipy + 2)
    if cat_on:
        ell(c, CAT_LAP[0] - 4, CAT_LAP[1] + 3, 78, 10); c.set_source_rgba(.25, .03, .03, .35); c.fill()            # (G4 polish) the cat's contact shadow on the plaid
        cat(c, *CAT_LAP, -CS, 'asleep', tail='low')
    if pet:
        c.save(); c.translate(x, gy - 280 * AS); c.scale(AS, AS); c.set_line_cap(cairo.LINE_CAP_ROUND); AI.arm(c, 1, ARM_CAT); c.restore()   # its own arm, after the cat: the hand rests on the cat's back
    return gy

CAT_AT = dict(right=(MARKS['cat'][0], SEAT_Y), left=(206, SEAT_Y))

def frame(c, hoody_=None, eva_=('evacalm', 'him'), robot=None, cat_='right', medal='hook', plaid='back', slippers='hoody', weather=None, fx=None):
    """ONE function draws every state of the scene (G3 on): the set, then each cast member and prop in its state.
    hoody_: dict(x, expr, arms, feet, gaze, step, tiptoe, wet) | eva_: (expr, pose[, gaze, flash]) | robot: ('stand', x, y, kw) or ('seat', kw)
    cat_: right / left / lap / seatplaid | medal: 'hook', None, 'chest', ('free', cx, cy, spin, trail, limp[, 'front'])
    slippers: hoody / floor / floorR (his right foot is out, the left still in) / robot | fx: dict(bolt, jerk, spark, hit=(x, y))."""
    fx = fx or {}; SC.void(c); B = {}
    if weather: SC.cloud(c, B_X + (weather[2] if isinstance(weather, tuple) and len(weather) > 2 else 0), 392, rain=weather if not isinstance(weather, tuple) else weather[0], t=0 if not isinstance(weather, tuple) else weather[1])   # (amount, frame[, x drift])   # weather=(amount, frame) in motion                    # (the sign went 80 px up) the cloud sits just above its plate
    B['sign'] = SC.sign(c, jerk=fx.get('jerk', 0.), spark=fx.get('spark', False))
    if fx.get('bolt'): c.set_source_rgba(.75, .85, 1, .16); c.paint()                      # the lightning lights the sky
    if fx.get('bolt'): SC.bolt(c, B_X + 120, 400, SC.SIGN[0] + SC.SIGN[2] / 2 + 6, SC.SIGN[1] - SC.SIGN[3] / 2 - 12)   # onto the plate's right corner, by the post
    if medal == 'hook': SC.medal(c, *SC.A['medal'], rot=SC.ENVS.get('sway', 0.))
    SC.arrow(c)
    if not SC.ENVS.get('lamp_off'): SC.glow(c)
    SC.rug(c); B['label'] = SC.label(c); SC.zone_line(c)
    SC.lamp(c)
    if callable(eva_): eva_(c)                                                            # a pose drawn by a pose sheet (eva_v9), before it is approved into the film
    elif eva_: eva(c, *eva_)
    SC.sofa(c)
    if plaid == 'back': SC.plaid(c, *SC.A['plaid'])
    SC.cup(c, *SC.A['cup'])
    if cat_ in CAT_AT: cat(c, *CAT_AT[cat_], CS, 'awake', look=1)
    elif isinstance(cat_, tuple): cat(c, cat_[1], cat_[2], CS, 'awake', look=1)              # in motion: ('at', x, y) is drawn at that point
    if robot and robot[0] == 'seat':
        robot_seated(c, medal=(medal == 'chest'), plaid=(plaid == 'lap'), cat_on=(cat_ == 'lap'), slip=(slippers == 'robot'), **dict(robot[1]))
    if plaid == 'seat': plaid_lap(c, RX, SEAT_Y + SINK - 4)                              # left on the cushion when it hops down
    if isinstance(plaid, tuple): SC.plaid(c, *plaid[1:])                                  # in motion (V9): ('at', cx, cy, w, h, rot), over the seated robot
    if cat_ == 'seatplaid': cat(c, RX - 6, SEAT_Y + 46, CS, 'awake', look=1, tail='low')  # the cat stays on it, awake, watching
    if slippers in ('floor', 'floorL'): SC.slipper(c, *SC.A['slipperL'], q=-1)
    if slippers in ('floor', 'floorR'): SC.slipper(c, *SC.A['slipperR'])
    free = isinstance(medal, tuple) and medal[0] == 'free'
    if free and medal[-1] != 'front': SC.medal_free(c, *medal[1:6])
    if robot and robot[0] == 'stand':
        _, x, y, kw = robot; kw = dict(kw); held = kw.pop('held', None); air = kw.pop('air', 0)
        SC.shadow(c, x, y + air, 62 - air * .3, .3)
        if held:                                                                          # the medal hangs from its fist by the ribbon: drawn first, the hand over it
            q = -1 if held == 'L' else 1; h = AI.hand_at(x, y, AS, q, kw['arms'][0 if q < 0 else 1]); SC.medal(c, h[0], h[1] + 8)
        AI.myai(c, x, y, AS, **kw)
        if medal == 'chest': medal_on_chest(c, x, y - kw.get('bob', 0))                   # (V9 motion, opt-in) it puts the medal on standing up
        if slippers == 'robot':
            FEET['mode'] = 'slippers'
            for q in (-1, 1): shoe(c, x + q * 34 * AS, y - 2, AS, q, 1.1)
            FEET['mode'] = 'shoes'
    if hoody_: hoody(c, **hoody_)
    if free and medal[-1] == 'front': SC.medal_free(c, *medal[1:6])
    if fx.get('hit'):                                                                     # a contact mark where it lands
        hx_, hy_ = fx['hit']
        for a in range(7):
            t = math.pi + a * math.pi / 6; c.move_to(hx_ + 30 * math.cos(t), hy_ + 18 * math.sin(t)); c.line_to(hx_ + 64 * math.cos(t), hy_ + 40 * math.sin(t))
            c.set_source_rgb(1, .95, .7); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    return B

def stage(c, beat):
    if beat == 'start': return frame(c, hoody_=dict(x=A_X), robot=('stand', *MARKS['robot_start'], dict(eye='happy', look=(16, -6))))
    return frame(c, hoody_=dict(x=B_X, expr='deadpan', arms=('rest', 'ease'), feet='socks', gaze=-20), eva_=('laugh', 'him'),
                 robot=('seat', dict(look=(14, -4))), cat_='lap', medal='chest', plaid='lap', slippers='robot', weather=1)

def shot(state, bar='HIS MEDAL'):
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S); frame(c, **state)
    g = cairo.RadialGradient(540, 960, 560, 540, 960, 1300); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, .05, .5)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill(); F.topbar(c, bar); return S

def draw(beat, bar=None):
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S); B = stage(c, beat)
    g = cairo.RadialGradient(540, 960, 560, 540, 960, 1300); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, .05, .5)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    F.topbar(c, bar or ('HIS MEDAL' if beat == 'start' else 'ITS MEDAL')); return S, B

if __name__ == '__main__':
    from PIL import Image, ImageDraw
    def pil(S): return Image.frombuffer('RGBA', (W, H), bytes(S.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB')
    S0, _ = draw('start'); S1, _ = draw('end')
    S0.write_to_png(os.path.join(HERE, 'cz9_g2_start.png')); S1.write_to_png(os.path.join(HERE, 'cz9_g2_end.png'))
    a, b = pil(S0), pil(S1)
    crops = [('Hoody in his slippers, mark A', a, (430, 1300, 790, 1560)), ('Eva: phone in two hands', a, (220, 880, 620, 1240)),
             ('the cat on the seat, the robot at its start mark', a, (130, 1100, 560, 1560)), ('robot seated: pelvis, slippers, plaid, cat', b, (200, 1020, 580, 1560)),
             ('the cup on the left arm', b, (60, 1180, 260, 1380)), ('the medal on its chest', b, (290, 1100, 470, 1280)), ('Hoody in socks, mark B', b, (690, 1300, 960, 1560))]
    cw, chh = 540, 0
    tiles = []
    for t, im, box in crops:
        cr = im.crop(box); k = min(2.0, cw / cr.width); cr = cr.resize((int(cr.width * k), int(cr.height * k))); tiles.append((t, cr))
    rows = [tiles[0:2], tiles[2:4], tiles[4:7]]
    Hh = sum(max(t[1].height for t in r) + 34 for r in rows) + 500
    out = Image.new('RGB', (1620, Hh), (22, 22, 22)); d = ImageDraw.Draw(out); y = 0
    for r in rows:
        x = 0
        for t, cr in r: d.text((x + 6, y + 10), t, fill=(255, 255, 0)); out.paste(cr, (x, y + 34)); x += cr.width + 12
        y += max(t[1].height for t in r) + 34
    d.text((6, y + 4), '270 px (phone feed): start | end', fill=(255, 255, 0)); out.paste(a.resize((270, 480)), (0, y + 20)); out.paste(b.resize((270, 480)), (282, y + 20))
    out.save(os.path.join(HERE, 'cz9_g2_contacts.png')); print('ok')
