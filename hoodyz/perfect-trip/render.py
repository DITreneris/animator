"""ME + MY AI - Perfect Trip v4. Timed rough: 13 shots, 1080x1920, 30 fps. (v3: render_v3.py, frozen.)
v4 fixes: MORE! moved off Hoody's "whoa" (QA), its bubble only after the haul; Pisa: he pushes the tower with both palms, MY AI holds a
grabber; Paris: no tool (hand on hip, then it poses in his place); Giza staging; her phone smaller; his Rome phone seen from behind;
photo -> next place is a swipe, not a dissolve; every robot tail ends on its dome, not the antenna.
Each place: the live scene (MY AI directs, Hoody loses his role), the shutter, the album photo with its stamp.
Rome: the couple photo, HIS TRIP -> ITS TRIP, the pull back to the phone in Hoody's hands, "THANKS FOR THE PHOTOS!", "ONE MORE?".
Hoody's lines and reactions are Tomas's recorded takes (vo/h_*.wav).
Usage: python3 render.py frames 0 60 ...  |  python3 render.py video  |  python3 render.py final"""
import os, sys, math, subprocess, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import trip_photos as TP
import photo as PH
import tails as TL
import places as P
from trip_photos import R, K, Sh, E, A, tele_arm, backpack_cat, camel, suitcase
from kit import INK, WHITE, NAVY, YEL, rr, fs, ell, limb, hx, lerp, cl, ss, txt
W, H = 1080, 1920
oe = lambda t: 1 - (1 - cl(t)) ** 3

# ---------------- voices: where each line sits (shot index, seconds in); the mix and the lip sync both read this
MORE_AT = float(os.environ.get('MORE_AT', '.1'))                          # v4: "More!" early, "whoa" late: "More" + "whoa" read as "No way"
WHOA_AT = float(os.environ.get('WHOA_AT', '.95'))
MORE_TAKE = os.environ.get('MORE_TAKE', 'ai_more_v4')                     # v4: the v3 take with a +5 dB high shelf over 2.5 kHz (ear-fix: under the new music ASR heard 'No way')
VO = [('h_invite', 0, .07, .8), ('ai_plan', 0, 2.75, .7), ('h_selfie', 2, .1, .8), ('h_proud', 3, .35, .6), ('ai_stepback', 5, .25, .7),
      ('h_huh', 5, 1.25, .6), (MORE_TAKE, 7, MORE_AT, .95), ('h_whoa', 7, WHOA_AT, .6), ('h_effort', 7, 1.55, .5),
      ('h_howtrip', 11, .3, .8), ('ai_thanks', 11, 3.0, .7), ('h_sigh', 11, 4.1, .55), ('h_another', 12, .35, .8)]   # Hoody: Tomas's takes
_ENV = {}
def env(name):
    if name not in _ENV:
        import soundfile as sf, numpy as np
        x, sr = sf.read(os.path.join(HERE, 'vo', name + '.wav')); x = x if x.ndim == 1 else x[:, 0]
        n = sr // 30; m = len(x) // n
        e = 20 * np.log10(np.sqrt((x[:m * n].reshape(m, n) ** 2).mean(1)) + 1e-6)
        lo, hi = np.percentile(e, 35), np.percentile(e, 97)
        _ENV[name] = np.clip(np.convolve(np.clip((e - lo) / (hi - lo + 1e-9), 0, 1), [.2, .6, .2], 'same'), 0, 1) ** 1.3
    return _ENV[name]
def talk(f, name):
    for nm, shot, off, g in VO:
        if nm == name:
            i = f - SHOTS[shot][1] - int(round(off * 30)); e = env(name)
            return float(e[i]) if 0 <= i < len(e) else 0.0
    return 0.0

def flash(c, r):
    """The shutter: a soft white fade (never a full white frame)."""
    if r < 5: c.set_source_rgba(1, 1, 1, .55 * (1 - r / 5)); c.paint()
def edge_pisa(y, q): return 640 + math.tan(math.radians(8)) * (P.GY - 60 - y) + q * 115

# ---------------- the shots
# ---------------- the bench, before and after (the series' home: Perfect Date's park)
BS, BX0, BX1 = 1450, 140, 940                                              # seat height, bench ends (in the zoomed frame)
def bench_scene(c, f):
    R.park(c, f, zoom=1.35, cy=1500)
    R.bench(c, BX0, BX1, BS, BS + 150)
    Sh.cat_one_eye(c, 860, BS - 6, .8, open_eye=False)
def eva_seated(c, x, es, expr='evacalm', tilt=0, pose='coffee', sip=.2, hand_to=None, blink=False):
    c.save(); c.rectangle(0, 0, W, BS + 6); c.clip()
    hand = E.eva(c, x, BS + 250 * es, es, expr, sip=sip, tilt=tilt, pose=pose, hand_to=hand_to, blink=blink); c.restore()
    for q in (-1, 1):
        limb(c, [(x + q * 34 * es, BS + 4), (x + q * 38 * es, BS + 150)], 32 * es, E.TROUS)
        ell(c, x + q * 34 * es, BS + 6, 36 * es, 26 * es); fs(c, E.TROUS, 5)
        ell(c, x + q * 42 * es, BS + 156, 30 * es, 14 * es); fs(c, E.SHOE, 4)
    return hand

AI_HIDE, AI_UP = 1662, 1310                                               # MY AI behind the bench: only its antenna showing / popped up
def two_shot(c, f, ai_gy, ai_kw, hoody_op, eva_expr='evacalm', nod=0, hoody_gaze=20, eva_x=760, ai_x=540, ai_s=1.1, ai_front=False,
             hoody_expr='hopeful', hoody_rot=0, after_eva=None, lap_phone=True):
    """The bench two-shot that opens and closes the film (so the loop is seamless): MY AI's antenna peeks over the backrest.
    v3: the after-scene and the end use it too (MY AI standing on the bench end = ai_front), so nothing jumps between them."""
    bench_scene_back(c, f)
    if not ai_front:
        c.save(); c.rectangle(0, 0, W, BS - 204); c.clip()              # behind the backrest: only what rises above it shows
        A.myai(c, ai_x, ai_gy, ai_s, **ai_kw); c.restore()
    bench_front(c)
    R.hoody(c, 330, BS, 1.0, expr=hoody_expr, pose='sit', seat=(BX0, BX1), arms=('rest', 'rest'), op=hoody_op, gaze=hoody_gaze, rot=hoody_rot, f=f)
    if ai_front: A.myai(c, ai_x, ai_gy, ai_s, **ai_kw)
    eva_seated(c, eva_x, 1.0, eva_expr, tilt=nod, blink=K.blinking(f, 7))
    if lap_phone:                                                          # v4 fix: her phone lies in her lap in every bench shot (frame 0 too), so
        px = eva_x - 50; rr(c, px - 58, BS - 22, 116, 22, 9); fs(c, hx('1d2130'), 5)   # it is picked up from there, not "from nowhere" (2 viewers)
        rr(c, px - 48, BS - 17, 96, 6, 3); c.set_source_rgb(*hx('5b6b8c')); c.fill()
    if after_eva: after_eva(c)

def s_invite(c, f, r):  # before: "Do you want to go on a trip?" - she nods - MY AI (its antenna there all along) pops up
    pop = R.back((r - 74) / 12) if r >= 74 else 0                         # v4 polish 1: it climbs up over 12 frames with an overshoot, not a 3-frame pop
    peek = 26 * math.sin(math.pi * cl((r - 24) / 8)) + 34 * math.sin(math.pi * cl((r - 44) / 9))   # v3: the antenna twitches up, twice
    peek -= 18 * math.sin(math.pi * cl((r - 66) / 8))                      # v4: a crouch (the antenna dips) before the climb
    two_shot(c, f, lerp(AI_HIDE, AI_UP, pop) - peek,
             dict(eye='focus' if r > 86 else 'wide', arms=('up', 'up') if r < 90 else ('down', 'wave'), talk=talk(f, 'ai_plan')),
             .2 + .8 * talk(f, 'h_invite'), 'charmed' if r >= 62 else 'evacalm',
             math.sin(cl((r - 62) / 12) * math.pi * 2) * .08 if 62 <= r < 74 else 0)
    if r < 78: TL.bubble(c, ['DO YOU WANT TO', 'GO ON A TRIP?'], 10, TL.sit_ear(330), cy=905, cx=430, size=54, bend=-.12)   # up at frame 0; tail stops 20 px beside his ear (v3)
    if r >= 80: TL.bubble(c, ["I'LL PLAN", 'EVERYTHING!'], r - 80, TL.robot_top(540, lerp(AI_HIDE, AI_UP, pop), 1.1, -1, dx=80), cy=740, cx=480, size=58, bend=.1)
def bench_scene_back(c, f):
    R.park(c, f, zoom=1.35, cy=1500)
def bench_front(c):
    R.bench(c, BX0, BX1, BS, BS + 150)
    Sh.cat_one_eye(c, 860, BS - 6, .8, open_eye=False)

_PHOTO = None
def eva_phone(c, turn):
    """Her phone, turned to him: the Rome photo (turn 0 = down, 1 = shown)."""
    if turn <= 0: return
    pw, ph = 184, 300                                                      # v4: smaller, on her side: his body shows
    px, py = 560 - pw / 2, 1215 + (1 - turn) * 380                         # v4 fix: it rises from her lap, full width (narrowing it made an edge-on "stick")
    c.save(); c.rectangle(0, 0, W, BS - 8 + 90 * turn); c.clip()                # the lap line hides it only while it rises (at 0.70+ it cut the phone flat: fixed)
    c.push_group(); limb(c, [(600, 1160), (650, 1330), (px + pw + 4, py + ph * .62)], 30, E.COAT); c.pop_group_to_source()   # her yellow sleeve: it's her phone
    c.paint_with_alpha(cl(turn * 4))                                       # v4 fix: it fades in and out with the phone (it snapped off at turn 0)
    rr(c, px - 10, py - 10, pw + 20, ph + 20, 30); fs(c, hx('1d2130'), 6)
    c.save(); rr(c, px, py, pw, ph, 22); c.clip(); c.translate(px, py); c.scale(pw / W, ph / H); c.set_source_surface(_PHOTO, 0, 0); c.paint(); c.restore()
    ell(c, px + pw + 6, py + ph * .6, 26, 30); fs(c, E.SKIN_E, 5)
    c.restore()
def s_after(c, f, r):   # after: "How did you like our trip?" - she turns her phone: the Rome photo. MY AI: "THANKS FOR THE PHOTOS!"
    global _PHOTO
    if _PHOTO is None:
        _PHOTO = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); TP.rome(cairo.Context(_PHOTO), 0, label='ITS TRIP')
    turn = oe((r - 62) / 16)                                               # v4: picked up over 16 frames
    two_shot(c, f, BS - 6, dict(eye='happy', arms=('down', 'wave' if r > 90 else 'down'), talk=talk(f, 'ai_thanks')),
             .2 + .8 * talk(f, 'h_howtrip'), 'charmed', nod=-.15 * turn, eva_x=640, ai_x=880, ai_s=1.0, ai_front=True,
             hoody_expr='hopeful' if r < 96 else 'bored', after_eva=lambda c: eva_phone(c, turn), lap_phone=turn < .4)
    if r < 88: TL.bubble(c, ['HOW DID YOU LIKE', 'OUR TRIP?'], r - 4, TL.sit_ear(330), cy=905, cx=430, size=56, bend=-.12)
    if r >= 90: TL.bubble(c, ['THANKS FOR', 'THE PHOTOS!'], r - 90, TL.robot_top(880, BS - 6, 1.0, 1, dx=80), cy=800, cx=800, size=56, bend=.08)
def s_another(c, f, r): # "...Another trip?" - she lowers the phone; MY AI facepalms, hops over the backrest and hides; the question again
    turn = 1 - oe(r / 14)                                                  # she lowers her phone back into her lap
    fp = 3 <= r < 22                                                       # MY AI's facepalm at "another trip?"
    hop = cl((r - 25) / 6)                                                 # v4 fix: a crouch, then a quick low hop over the backrest (12- and 8-frame arcs hung in the air)
    slide = ss(cl((r - 34) / 12))                                          # v4 polish 1: it sneaks back along the backrest, its head above it,
    sink = ss(cl((r - 45) / 13))                                           # v4: 13 frames (8 read as one jump at 4 fps)                                            # then sinks until only the antenna shows (it never just vanishes)
    PEEK = 1470
    scoot = ss(cl((r - 26) / 16))                                          # she takes back her place on the bench
    if r < 25: ax, agy, a_s, front = 880, BS - 6 + (14 * math.sin(math.pi * cl((r - 21) / 4)) if r >= 21 else 0), 1.0, True
    elif r < 34:
        ax, a_s = lerp(880, 800, hop), lerp(1.0, 1.05, hop)
        agy = lerp(BS - 6, PEEK, hop) - 190 * math.sin(math.pi * hop); front = hop < .5   # above the backrest when it changes layer
    else: ax, agy, a_s, front = lerp(800, 540, slide), lerp(PEEK, AI_HIDE, sink), lerp(1.05, 1.1, slide), False
    kw = (dict(eye='blank', arms=('down', 'chest'), tilt=-12) if fp else
          dict(eye='happy', arms=('down', 'wave')) if r < 3 else dict(eye='focus', arms=('up', 'up'), walk=r * 1.6 if 34 <= r < 48 else None) if 34 <= r < 52 else dict(eye='wide', arms=('up', 'up')))
    two_shot(c, f, agy, kw, .2 + .8 * talk(f, 'h_another'), 'charmed' if r < 52 else 'evacalm', nod=-.15 * turn,
             eva_x=lerp(640, 760, scoot), ai_x=ax, ai_s=a_s, ai_front=front, hoody_expr='bored' if r < 8 else 'hopeful',
             after_eva=lambda c: eva_phone(c, turn), lap_phone=turn < .4)
    if 8 <= r < 52: TL.bubble(c, ['...ANOTHER TRIP?'], r - 8, k=(oe((52 - r) / 5) if r >= 47 else None),   # shrinks away over 5 frames
                              tip=TL.sit_ear(330, -1, y=1100), cy=800, cx=400, size=58, bend=.08)
    if r >= 52: TL.bubble(c, ['DO YOU WANT TO', 'GO ON A TRIP?'], r - 52, TL.sit_ear(330), cy=905, cx=430, size=54, bend=-.12)   # pops; settled by the last frame = frame 0

def s_rome_act(c, f, r):  # MY AI hands Hoody the phone ("you take it") and sits down with Eva: the cameraman is made
    P.rome(c, f, s=.62, cx=540, horizon=1230)
    PH.ledge(c, 200, 1000, 1520)
    k = oe((r - 6) / 14)
    hopk = oe((r - 18) / 16)                                               # v4 fix: it stands clear of the cat box, hands him the phone with the arm
    rx, rgy = lerp(560, 450, hopk), lerp(1840, 1514, hopk) - 120 * math.sin(math.pi * cl((r - 18) / 16))   # on his side, then hops up beside her
    bot = lambda: A.myai(c, rx, rgy, 1.3, eye='happy', arms=('give', 'down') if r < 18 else ('down', 'wave'))   # (it started low behind the box: "lying by the cat" 2/2)
    if hopk >= .5: bot()                                                   # on the ledge: beside her, behind her
    eva_rome(c)
    if hopk < .5: bot()                                                    # on the ground: in front
    hx_ = 160; R.hoody(c, hx_, 1880, 1.0, expr='hopeful' if r < 20 else 'bored', arms=('rest', 'take'), f=f)
    h0 = A.hand_at(560, 1840, 1.3, -1, 'give')
    hp = (lerp(h0[0], hx_ + 200, k), lerp(h0[1] - 20, 1420, k))             # the phone, from its hand to his
    if k > .9:                                                             # v4: his other hand comes up to it: he holds it to shoot
        limb(c, [(hx_ + 70, 1570), (hp[0] - 44, hp[1] + 12)], 32, NAVY)
    rr(c, hp[0] - 40, hp[1] - 70, 80, 140, 16); fs(c, hx('5b6b8c'), 6)       # v4: seen from behind (a case, the lens block, the flash), not a black slab
    rr(c, hp[0] - 32, hp[1] - 60, 34, 44, 10); fs(c, hx('1d2130'), 4)
    for dy in (-48, -26): ell(c, hp[0] - 15, hp[1] + dy, 8, 8); fs(c, hx('8ea0c4'), 2)
    ell(c, hp[0] + 22, hp[1] - 52, 5, 5); c.set_source_rgb(*hx('ffe08a')); c.fill()
    if k > .9: ell(c, hp[0] - 44, hp[1] + 12, 19, 18); fs(c, K.SKIN, 5)
    backpack_cat(c, 900, 1720, .9, 'resigned')
def eva_rome(c):
    es, ex, TOP = 1.05, 650, 1520
    c.save(); c.rectangle(0, 0, W, TOP + 6); c.clip()
    E.eva(c, ex, TOP + 250 * es, es, 'charmed', sip=.1, tilt=-.1); c.restore()
    for q in (-1, 1):
        limb(c, [(ex + q * 34 * es, TOP + 4), (ex + q * 38 * es, TOP + 200)], 32 * es, E.TROUS)
        ell(c, ex + q * 34 * es, TOP + 6, 36 * es, 26 * es); fs(c, E.TROUS, 5)

def s_open(c, f, r):   # frame 0: the giant face in the phone preview at Pisa - "ONE SELFIE?"
    P.pisa(c, f)
    E.eva_head(c, 900, 1420, 1.0, 'charmed', tilt=-.15)                     # she's in the frame too, squeezed at the edge
    K.hoodie(c, 540, 1080 + 150 * 2.8, 2.8 * 1.1)
    K.hoodyz_head(c, 540, 1080, 2.8, era='young', expr='happy', blink=False, op=.2 + .8 * talk(f, 'h_selfie'))
    phone_ui(c)
    TL.bubble(c, ['ONE SELFIE?'], r + 5, (640, 1262), cy=1130, cx=750, size=54, bend=.1)   # beside the face, short tail to the mouth corner (v2)
    flash(c, r)                                                            # the shutter fires: a hard cut into the photo, no crossfade (v2)
def phone_ui(c):
    """The camera preview: dark rounded corners and a shutter dot."""
    c.rectangle(0, 0, W, H); rr(c, 40, 40, W - 80, H - 80, 70); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.set_source_rgb(*hx('1d2130')); c.fill()
    c.set_fill_rule(cairo.FILL_RULE_WINDING)
    ell(c, 540, 1800, 52, 52); fs(c, WHITE, 8)

def director_frame(c, x, y, s):
    """MY AI's two hands making a director's frame [ ] in front of its face: the perfectionist sizing up the shot."""
    for q in (-1, 1):
        c.move_to(x + q * 30 * s, y - 50 * s); c.line_to(x + q * 74 * s, y - 50 * s); c.line_to(x + q * 74 * s, y + 50 * s); c.line_to(x + q * 30 * s, y + 50 * s)
        c.set_source_rgb(*INK); c.set_line_width(26 * s); c.stroke_preserve(); c.set_source_rgb(*WHITE); c.set_line_width(14 * s); c.stroke()

def s_pisa(c, f, r):   # live: MY AI sizes up the shot (a director's frame), Hoody strikes the pose, its arm telescopes under the overhang
    k = oe((r - 18) / 24); a = oe(r / 10)
    TP.pisa(c, f, k=k, hoody_a=a, photo=False, v4=True)
    c.identity_matrix()
    if r < 16:
        rx, rgy, rs = TP.PISA_AI; director_frame(c, rx, rgy - 280 * rs, rs)
# ---------------- the photo-story look: a title card, slow drift towards Hoody's spot, a soft vignette and grain
KB_TARGET = dict(pisa=(TP.PISA_HX4, 1300), paris=(TP.PARIS_HX4, 1600), giza=(400, 1330), rome=(300, 1400))   # where the drift ends: his spot (Rome: where he isn't)
def memory_filter(c, f):
    g = cairo.RadialGradient(540, 980, 420, 540, 980, 1200); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, .1, .06, .02, .32)
    c.set_source(g); c.paint()
    import random
    rnd = random.Random(f * 7919)
    for _ in range(900):
        x, y = rnd.random() * W, rnd.random() * H; v = rnd.random()
        c.rectangle(x, y, 2, 2); c.set_source_rgba(v, v, v, .07); c.fill()
def photo_surface(fn, **kw):
    """Render an album photo without the series bar (the drift must not scale the bar)."""
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); cc = cairo.Context(S)
    keep = Sh.topbar; Sh.topbar = lambda *a, **k: None
    try: fn(cc, 0, **kw)
    finally: Sh.topbar = keep
    return S
_PHOTOS = {}
def kenburns(c, place, r, d, f, **kw):
    if place in ('pisa', 'paris', 'giza'): kw = dict(kw, v4=True)                   # v4: the photos match the live shots
    if place not in _PHOTOS: _PHOTOS[place] = photo_surface(getattr(TP, place), **kw)
    t = ss(cl(r / d)); z = 1 + .09 * t; tx, ty = KB_TARGET[place]
    c.save(); c.translate(tx, ty); c.scale(z, z); c.translate(-tx, -ty); c.set_source_surface(_PHOTOS[place], 0, 0); c.paint(); c.restore()
    memory_filter(c, f)
def s_photo(place, d):
    def shot(c, f, r):
        kenburns(c, place, r, d, f)
        flash(c, r)
    shot.__name__ = f's_{place}_photo'; return shot
def focus_box(c, k):
    cx, cy, half, L = 720, 840, lerp(360, 250, k), 64
    for col, lw in ((INK, 15), (WHITE, 8)):
        for sx in (-1, 1):
            for sy in (-1, 1):
                c.move_to(cx + sx * half, cy + sy * (half - L)); c.line_to(cx + sx * half, cy + sy * half); c.line_to(cx + sx * (half - L), cy + sy * half)
                c.set_source_rgb(*col); c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT)
def s_title(c, f, r):  # the memory begins: PERFECT TRIP · NOV 2026 for 0.6 s, then the phone's viewfinder opens on Pisa (v2: no empty second)
    P.pisa(c, f); c.set_source_rgba(1, 1, 1, .45 * cl((20 - r) / 8) + .12); c.paint(); memory_filter(c, f)
    a = cl(r / 5) * cl((18 - r) / 5)
    c.select_font_face('Inter', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    for text, size, y, col in (('PERFECT TRIP', 96, 900, INK), ('NOV 2026', 58, 996, hx('374151'))):
        c.set_font_size(size); e = c.text_extents(text)
        c.move_to(540 - e.width / 2 - e.x_bearing, y + 4); c.set_source_rgba(1, 1, 1, .6 * a); c.text_path(text); c.fill()
        c.move_to(540 - e.width / 2 - e.x_bearing, y); c.set_source_rgba(*col, a); c.show_text(text)
    if r >= 15: focus_box(c, ss(cl((r - 15) / 10)))
    if r >= 14:                                                            # the camera opens: dark rounded corners and the shutter dot
        c.push_group(); phone_ui(c); c.pop_group_to_source(); c.paint_with_alpha(ss(cl((r - 14) / 10)))

def s_paris(c, f, r):  # live: "STEP BACK!" - Hoody backs away and shrinks into an extra; MY AI steps in, finger to the spire
    sw = ss(cl((r - 16) / 34))                                             # v4 fix: as he backs off, MY AI steps forward (two opposite depth moves:
    rx, rgy, rs, hz = lerp(900, TP.PARIS_AI4[0], sw), lerp(1760, TP.PARIS_AI4[1], sw), lerp(1.25, TP.PARIS_AI4[2], sw), 1640   # he read as shrinking in place)
    tipxy = (500, 760); s = ((hz - 10) - tipxy[1]) / 1370
    P.paris(c, f, s=s, cx0=tipxy[0], horizon=hz)
    w = ss(cl((r - 8) / 66))                                               # he walks back, slowly (2.2 s), looking back at the robot
    hs = lerp(1.0, .5, w); hx_, hgy = lerp(640, TP.PARIS_HX4, w), hz + 240 * hs   # v4 fix: up the path to the tower, his feet on the ground for his size
    def him():                                                             # (he went to x 200, y hz+40: too high for his size, read as shrinking)
        ell(c, hx_, hgy + 4, 70 * hs, 13 * hs); c.set_source_rgba(.25, .3, .2, .25); c.fill()   # his contact shadow walks with him
        R.hoody(c, hx_, hgy, hs, step=r * .45 if 0 < w < 1 else None, expr='hopeful' if w < .6 else 'bored', arms=('rest', 'rest'), gaze=24 * w, f=f)
    if w >= .5: him()                                                      # once he's far back, Eva is in front of him
    E.eva(c, 400, 1900, .9, 'impressed' if r > 50 else 'evacalm', sip=.2, gaze=18 if r > 46 else -6, blink=K.blinking(f, 7))
    if w < .5: him()
    point = r < 50                                                         # v4 (Tomas, a): no tool - hand on its hip, foot tapping, then it poses in his place: the far arm
    A.myai(c, rx, rgy, rs, eye='focus' if point else 'happy', arms=('hip', TP.up_pose(ss(cl((r - 50) / 8)))), tilt=-4, talk=talk(f, 'ai_stepback'),
           walk=r * 1.6 if 16 < r < 50 else None)   # rises over 8 frames, no snap (a pointing hand met his: a handshake; a hand by its head: a phone call)
    backpack_cat(c, 210, 1720, .9, 'shocked' if r > 30 else 'suspicious')
    TL.bubble(c, ['STEP BACK!'], r - 4, TL.robot_top(rx, rgy, rs, -1, dx=80), cy=1010, cx=720, bend=.08)

GIZA_MEET, EVA_FREE = (820, 1600), (834, 1534)                         # v4: where the hands meet (Eva's shoulder 874/1332: 273 px, her arm 291); her free hand in 'coffee'
_REACH = {}
def _reach(x, gy, s, tgt):
    """MY AI's arm angles that put its screen-right hand on tgt (searched within the rig's joint limits)."""
    key = (round(x, 1), gy, s, tgt)
    if key not in _REACH:
        _REACH[key] = min(((a1, a2) for a1 in range(0, 166, 2) for a2 in range(-140, 141, 2)),
                          key=lambda p: math.dist(A.hand_at(x, gy, s, 1, p), tgt))
    return _REACH[key]
def s_giza(c, f, r):   # live: "MORE!" - the camel (rope round the bags) hauls Hoody back to the luggage; MY AI takes Eva's hand
    P.egypt(c, f, s=.72, cx0=600, horizon=1460)
    Y0 = round(WHOA_AT * 30) - 1                                           # v4: the yank lands on his "whoa"
    d = ss(cl((r - Y0) / 30))                                              # v4 fix: dragged across the sand over 1 s, no overshoot (the yank read as a jump 3x: changed the gesture)
    rope_to = camel(c, 150, 1500, .42, f, pull=lerp(14, 38, cl(d)))       # the camel leans back as the rope goes taut
    for (x, y, w_, h, col, a) in ((250, 1530, 110, 80, '3f7fd6', 0), (262, 1450, 84, 62, 'e8b23a', .25), (330, 1530, 70, 110, '5aa84f', 0)):
        if y == 1530: ell(c, x, y + 3, w_ * .6, 9); c.set_source_rgba(.45, .3, .1, .25); c.fill()          # contact shadow under the bags
        c.save(); c.translate(x, y); c.rotate(a); suitcase(c, 0, 0, w_, h, col); c.restore()
    if r < 18:                                                             # "MORE!": MY AI hands him the bags first
        bx = lerp(560, 480, oe(r / 12)); suitcase(c, bx, 1640, 110, 80, 'e85a4f')
    hxp, hgy, hs = lerp(560, 400, d), lerp(1860, 1530, d), lerp(.95, .52, d)
    exh = ss(cl((r - 40) / 24))                                            # he wears out: leans further, the knees go deeper
    ell(c, hxp, hgy + 4, 62 * hs / .52 * .52 + 8, 12 * hs / .52 + 3); c.set_source_rgba(.45, .3, .1, .28); c.fill()        # his shadow: feet on the sand
    # v4 fix: the heel skid line read as a stick at his leg (2/2); the dust puffs carry the drag
    hands, _ = R.hoody(c, hxp, hgy, hs, legs=('drag2' if exh > .5 else 'drag') if d > .03 else 'dangle', expr='shock' if d < .9 else 'wince', arms=('out', 'down'), rot=-(.32 + .12 * exh) * d, f=f)
    if d > .05:
        c.move_to(*hands[0]); c.line_to(*rope_to); c.set_source_rgb(*hx('8a5a2e')); c.set_line_width(6); c.stroke()
        ell(c, hands[0][0], hands[0][1], 17, 14); c.set_source_rgb(*hx('8a5a2e')); c.set_line_width(6); c.stroke()      # the loop round his fist
        ell(c, rope_to[0], rope_to[1] + 14, 22, 16); c.stroke()                                                          # the halter on the camel
        limb(c, [(hands[0][0] - 2, hands[0][1] - 8), (hands[0][0] - 17, hands[0][1] - 3)], 9, K.SKIN)                    # his thumb over the rope
    if d > .9: Sh.sweat(c, 450, 1260, .7)
    if d >= 1.0:                                                           # the trailing toe keeps scuffing: small puffs
        for k in range(3): ell(c, hxp + 58 + k * 22, hgy - 4 - (k % 2) * 8, 10 - k + 3 * math.sin(r * .5 + k), 6); c.set_source_rgba(.92, .82, .62, .7); c.fill()
    if .05 < d < 1.0:                                                      # dust kicked up where his heels drag
        for k in range(6): ell(c, hxp + 30 + k * 24, hgy - 6 - (k % 2) * 10, 26 * (1 - d) + 8, 16 * (1 - d) + 5); c.set_source_rgba(.92, .82, .62, .8); c.fill()
    m = oe((r - 34) / 18)
    rx = lerp(700, 630, m)                                                 # v4: further left, off Eva's coat
    # v4 fix: the hand-hold never read (her arm stretched 180 px down to its hand, a long yellow strap; no viewer saw a hand-hold).
    # Now she rests her hand on its dome, delighted with it: her arm reaches there bent (130 px from her shoulder, her arm is 291).
    k = ss(cl((m - .45) / .55))
    pat = (rx + 40, 1860 - 368 * 1.3)                                      # on top of its dome (v4: the dome's side read as pointing 2/2)
    ex = lerp(950, 860, k)                                                 # she steps in to it, so the arm bends down onto the dome
    free = (ex + EVA_FREE[0] - 950, EVA_FREE[1])
    E.eva(c, ex, 1880, 1.0, 'laugh' if m > .9 else 'impressed', sip=.1, tilt=-.2 * m, pose='holdlow', walk=r * 1.4 if 0 < k < 1 else None,
          hand_to=(lerp(free[0], pat[0], k), lerp(free[1], pat[1], k)))
    sigh = math.sin(cl(r / 8) * math.pi) * 22 if r < 8 else 0             # a shoulder-drop sigh before MORE!
    A.myai(c, rx, 1860 + sigh, 1.3, eye='focus' if r < 30 else 'happy', arms=('wave', 'down'), tilt=6 * m, talk=talk(f, MORE_TAKE))
    if k > 0:                                                              # her hand over its dome (drawn after the robot), the sleeve from behind her
        hx2, hy2 = lerp(free[0], pat[0], k), lerp(free[1], pat[1], k)
        ell(c, hx2, hy2, 19, 17); fs(c, E.SKIN_E, 5)
    backpack_cat(c, 210, 1720, .9, 'disapproving')
    MB = round(WHOA_AT * 30) + 6                                           # v4 (Tomas, a): heard where it is, the bubble only once the camel has hauled him clear
    if r >= MB: TL.bubble(c, ['MORE!'], r - MB, TL.robot_top(rx, 1860, 1.3, -1, dx=80), cy=980, cx=640, bend=.04)   # above MY AI, the tail to its dome

def s_rome(c, f, r):   # the couple photo, drifting; the label switches after it lands
    kenburns(c, 'rome', r, 60, f)
    flash(c, r)

def s_reveal(c, f, r): # pull back: the photo is on the phone in Hoody's hands. "THANKS FOR THE PHOTOS!"
    z = 1 + 1.2 * (1 - oe(r / 12))                                         # from the screen out to the whole picture
    c.save(); c.translate(400, 1480); c.scale(z, z); c.translate(-400, -1480)
    TP.rome_reveal(c, f)
    c.restore()
    if r < 12: Sh.topbar(c, 'ITS TRIP')

def s_more(c, f, r):   # "ONE MORE?" - his hopeful face; MY AI's facepalm; then the loop to the giant face
    P.rome(c, f, s=.62, cx=540, horizon=1230)
    K.hoodie(c, 420, 1080 + 150 * 2.3, 2.3 * 1.1)
    K.hoodyz_head(c, 420, 1080, 2.3, era='young', expr='hopeful', blink=False, op=.2 + .8 * talk(f, 'h_more_STANDIN'))
    R.bubble(c, ['ONE MORE?'], r - 1, (480, 1230), cy=600, cx=560, size=62)
    fp = r >= 16
    A.myai(c, 900, 1760, 1.1, eye='blank' if fp else 'happy', arms=('down', 'chest' if fp else 'down'), tilt=-12 if fp else 0)

DUR = [120, 30, 48, 60, 30, 81, 30, 69, 27, 45, 60, 156, 60]   # v4: back to 27.2 s (Tomas: 'slow, dull'); the +0.6 s holds of polish 2 are gone
FNS = [s_invite, s_title, s_open, s_pisa, s_photo('pisa', 30), s_paris, s_photo('paris', 30), s_giza, s_photo('giza', 27), s_rome_act, s_rome, s_after, s_another]
SHOTS = []; _t = 0
for fn, d in zip(FNS, DUR): SHOTS.append((fn, _t, _t + d)); _t += d
NF = _t
_BLINK0 = K.blinking
def _loop_blink(f, seed):
    """v3: blink windows of NF/12 frames, so the whole blink pattern repeats exactly at the loop point (a blink never crosses the seam)."""
    P_ = NF // 12; g = f % NF; w = g // P_
    import random; o = random.Random(w * 31 + seed).randint(0, P_ - 8); return o <= g % P_ < o + 3
K.blinking = _loop_blink
TRIP = range(1, 11)                                                       # the "memory": title card to the Rome photo
XF = 6                                                                    # crossfade frames between trip shots, photo-story style

# v4 (Tomas: "no dynamics"): a camera punch on every gag hit, synced with a hit in the mix; a shake on the camel's yank.
# (shot, frame in shot, anchor, shake). Anchors sit at the edge of the nearest bubble so no text box leaves the safe zone.
PUNCH = [('s_invite', 76, (540, 1500), 0), ('s_paris', 4, (960, 1700), 0), ('s_giza', round(WHOA_AT * 30) - 1, (630, 1700), 14),
         ('s_after', 90, (960, 1500), 0), ('s_another', 3, (880, 1500), 0)]
def PUNCH_TIMES():
    by = {fn.__name__: a for fn, a, b in SHOTS}; return [(by[nm] + r0) / 30 for nm, r0, _, _ in PUNCH]
def punch_at(fn, r):
    for nm, r0, anc, shake in PUNCH:
        t = r - r0
        if fn.__name__ == nm and 0 <= t < 12:
            env = cl((t + 1) / 2) if t < 2 else (1 - (t - 2) / 10) ** 2
            return 1 + .06 * env, anc, shake * env * (1 if t % 2 == 0 else -1)
    return None
def render_shot(i, f):
    fn, a, b = SHOTS[i]
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    c.save(); fn(c, f, f - a); c.restore(); return S

def draw(f):
    i = next(k for k, (fn, a, b) in enumerate(SHOTS) if a <= f < b)
    fn, a, b = SHOTS[i]; r = f - a
    nb = len(TL.BOXES); S = render_shot(i, f)
    pu = punch_at(fn, r)
    if pu:
        z, (ax_, ay_), sh = pu
        S2 = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c2 = cairo.Context(S2)
        c2.translate(ax_ + sh, ay_); c2.scale(z, z); c2.translate(-ax_, -ay_); c2.set_source_surface(S, 0, 0); c2.paint(); S = S2
        for j in range(nb, len(TL.BOXES)):                                 # the text boxes move with the camera (safe.py reads them)
            lab, x1, y1, x2, y2 = TL.BOXES[j]
            TL.BOXES[j] = (lab, ax_ + sh + z * (x1 - ax_), ay_ + z * (y1 - ay_), ax_ + sh + z * (x2 - ax_), ay_ + z * (y2 - ay_))
    c = cairo.Context(S)
    photo_now = fn.__name__.endswith('_photo') or fn is s_rome
    if i in TRIP and i - 1 in TRIP and r < XF and fn not in (s_open, s_pisa) and not photo_now and SHOTS[i - 1][0].__name__.endswith('_photo'):   # v4: the photo swipes away (no dissolve)
        prev = render_shot(i - 1, a - 1); u = ss((r + 1) / (XF + 1))
        cur = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); cc = cairo.Context(cur); cc.set_source_surface(S, 0, 0); cc.paint()
        c.set_source_surface(cur, (1 - u) * W, 0); c.paint(); c.set_source_surface(prev, -u * W, 0); c.paint()
        ex = (1 - u) * W; g = cairo.LinearGradient(ex, 0, ex + 46, 0)     # v4 fix: the photo is a card sliding off over the next place: its shadow
        g.add_color_stop_rgba(0, 0, 0, 0, .38); g.add_color_stop_rgba(1, 0, 0, 0, 0); c.rectangle(ex, 0, 46, H); c.set_source(g); c.fill()   # (a bare seam read as a glitch)
    label = 'ITS TRIP' if (fn is s_rome and r >= 14) or fn is s_after or (fn is s_another and r < 52) else 'HIS TRIP'   # v3: it flips back once MY AI is hidden, so the last frame is frame 0
    pop = (r - 14, 24) if fn is s_rome and r >= 14 else (r - 52, 7) if fn is s_another and r >= 52 else None   # ITS pops at Rome; HIS pops back at the end
    topbar(c, label, pop)
    if fn.__name__.endswith('_photo') or fn is s_rome:                    # the stamp thumps down at the shutter (drawn over the bar's level, unscaled)
        pass
    return S

_BAR = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, 560)
BARK = (956 - 64) / (1044 - 36)                                           # v3: the bar (x 36-1044 with its stroke) into x 64-956
def _map(x, y): return 64 + (x - 36) * BARK, 222 + (y - 222) * BARK
def topbar(c, label, pop=None):
    """The series bar (shared kit untouched), drawn off-screen and scaled into the safe zone; registered for safe.py."""
    cc = cairo.Context(_BAR); cc.set_operator(cairo.OPERATOR_CLEAR); cc.paint(); cc.set_operator(cairo.OPERATOR_OVER)
    Sh.topbar(cc, label); box = [36, 218, 1044, 364]
    if pop is not None:
        t, d = pop
        if t < d:
            cc.select_font_face('Lilita One'); cc.set_font_size(58); w = max(200, cc.text_extents(label).width + 96); iy = 222 + 69
            q = t / d; mx, my = ss(cl(q / .6)), ss(cl((q - .4) / .6))      # v4 fix: it pops 1.9x BELOW the bar, centred (1.25x in the bar was unreadable at
            k = 1 + 1.1 * (1 - mx)                                         # phone size), slides right under the bar, then rises into its place: never over
            px_, py_ = lerp(540, 1020 - w / 2, mx), lerp(iy + 150, iy, my)   # ME + MY AI, back to 1x before it reaches the bar
            old = 'HIS TRIP' if label == 'ITS TRIP' else 'ITS TRIP'          # the old label stays in the bar until the new one lands on it (an empty pill read as a glitch 2/2)
            rr(cc, 1020 - w - 10, iy - 50, w + 20, 100, 50); cc.set_source_rgb(*WHITE); cc.fill()   # the flying pill lands on an empty slot
            if my < .5:
                rr(cc, 1020 - w, iy - 44, w, 88, 44); fs(cc, YEL, 7); txt(cc, old, 1020 - w / 2, iy, 58, INK, lw=0)
            cc.save(); cc.translate(px_, py_); cc.scale(k, k)
            rr(cc, -w / 2, -44, w, 88, 44); fs(cc, YEL, 7); txt(cc, label, 0, 0, 58, INK, lw=0); cc.restore()
            box = [min(36, px_ - w * k / 2 - 4), 218, max(1044, px_ + w * k / 2 + 4), max(364, py_ + 44 * k + 4)]
    c.save(); c.translate(64, 222); c.scale(BARK, BARK); c.translate(-36, -222); c.set_source_surface(_BAR, 0, 0); c.paint(); c.restore()
    TL.BOXES.append(('topbar ' + label, *_map(box[0], box[1]), *_map(box[2], box[3])))

if __name__ == '__main__':
    if sys.argv[1:2] == ['frames']:
        for f in map(int, sys.argv[2:]): draw(f).write_to_png(os.path.join(HERE, f'chk_{f:03d}.png'))
    else:
        CRF, PRESET = ('14', 'slow') if sys.argv[1:2] == ['final'] else ('18', 'veryfast')
        p = subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt bgra -s {W}x{H} -r 30 -i - -vf format=yuv420p -c:v libx264 -crf {CRF} -preset {PRESET} -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 {os.path.join(HERE, "tmp_video.mp4")}'.split(), stdin=subprocess.PIPE)
        for f in range(NF): p.stdin.write(bytes(draw(f).get_data()))
        p.stdin.close(); assert p.wait() == 0; os.rename(os.path.join(HERE, 'tmp_video.mp4'), os.path.join(HERE, 'video.mp4')); print('video ok', NF)
