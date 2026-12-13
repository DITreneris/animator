"""Comfort Zone V9 - G3, the object tests: every transfer as key stills (who takes it, from where, to where).
  python3 g3_v9.py -> cz9_g3_slippers.png, cz9_g3_seat.png, cz9_g3_medal_fall.png, cz9_g3_medal_pickup.png (v2, after the G3 audit: the bounce variant is dropped)"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import stage_v9 as ST, scene_v9 as SC
from scene_v9 import W, H, GL, MID, FRONT, SEAT_Y, HS, AS, A_X, B_X, RX, MARKS, LINE_X, HOOK
from PIL import Image, ImageDraw, ImageFont

R0 = ('stand', *MARKS['robot_start'], dict(eye='happy', look=(16, -6)))
OUT = dict(x=B_X, feet='socks', arms=('diag2', 'hip'), expr='confident')   # (G4 polish) his face moves on: pride (1) > optimism (3-5) > doubt (6-9) > hope (10) > shock (11-18) > let down (19) > a forced smile (20)
DOUBT = dict(OUT, expr='doubt', gaze=-22)                  # outside: the hero fist on his zone side, for her camera
SEAT = ('seat', dict(look=(14, -4)))
COMFY = dict(robot=SEAT, cat_='lap', plaid='lap', slippers='robot')
MD = 44 * SC.MEDAL_K                                                    # the disc's radius
HOOKC = (HOOK[0], HOOK[1] + 20 + 94 * SC.MEDAL_K)                       # the disc's centre on the hook
EVA_BOT = ('laugh', 'selfie', 14, 1.0)                                  # (Tomas 12 Dec) at the medal moment she takes a selfie WITH the robot; the flash fires and the bar turns to ITS MEDAL
EVA_HIM = ('laugh', 'him', 26, 1.0)                                    # ... and back to him at the very end: the photo that becomes frame 0

SLIPPERS = [
 ('1 he poses in his slippers', dict(hoody_=dict(x=A_X), robot=R0)),
 ('2 his foot slips out of its slipper', dict(hoody_=dict(x=A_X, step=(LINE_X + 46, MID - 26), feet={-1: 'slippers', 1: 'socks'}, arms=('hip', 'pointfwd')), robot=R0, slippers='floorR')),
 ('3 outside in socks; the slippers stay', dict(hoody_=OUT, robot=R0, slippers='floor')),
 ('4 the robot walks to them', dict(hoody_=OUT, robot=('stand', 480, FRONT, dict(eye='happy', look=(18, 12), walk=1.2)), slippers='floor')),
 ('5 it stands in his slippers', dict(hoody_=OUT, robot=('stand', A_X, MID, dict(eye='happy', look=(0, 18))), slippers='robot')),
]
SEATK = [
 ('6 it walks back; the cat makes room', dict(hoody_=DOUBT, robot=('stand', 500, FRONT, dict(eye='happy', look=(-16, -4), walk=2.0)), slippers='robot', cat_='left')),
 ('7 it sits: pelvis on the cushion, legs hang', dict(hoody_=DOUBT, robot=SEAT, slippers='robot', cat_='left')),
 ('8 it pulls the plaid over its knees', dict(hoody_=DOUBT, robot=SEAT, slippers='robot', cat_='left', plaid='lap')),
 ('9 the cat curls up under its hand', dict(hoody_=DOUBT, eva_=('charmed', 'him'), **COMFY)),
]
TIP = 14
ST.CV.FREE[-1] = ((B_X - 150, MID - 505 - TIP), -1, 'palm', -1)          # his near arm up and out towards the medal, clear of his head, the palm open
REACH = dict(x=B_X, feet='socks', expr='hopeful', arms=('free', 'rest'), gaze=-10, tiptoe=TIP)   # (G3 audit) on tiptoe
SHOCK = dict(x=B_X, feet='socks', expr='shock', arms=('rest', 'ease'), gaze=-20)
fl = FRONT + 4 - MD                                                     # the disc's centre when it stands on the FRONT lane
LAND_X, STOP_X = 590, 470                                               # it lands inside the zone, rolls on, stops against the sofa under the slippers
FALL = [
 ('10 rain; on tiptoe he reaches, a palm short', dict(hoody_=REACH, weather=1, **COMFY)),
 ('11 lightning hits the sign: the hook flings it', dict(hoody_=dict(REACH, expr='shock'), weather=1, fx=dict(bolt=1, jerk=.11, spark=1), medal=('free', HOOKC[0] - 44, HOOKC[1] - 6, -.5, -.5, .2, 'front'), **COMFY)),
 ('12 it flies over the line, into the zone', dict(hoody_=SHOCK, weather=1, medal=('free', 612, 1170, -1.6, -.9, .4, 'front'), **COMFY)),
 ('13 it lands on its edge', dict(hoody_=SHOCK, weather=1, fx=dict(hit=(LAND_X, FRONT + 6)), medal=('free', LAND_X, fl, -2.4, -1.1, .8, 'front'), **COMFY)),
 ('14 it rolls on, the ribbon dragging', dict(hoody_=dict(SHOCK, expr='realise'), weather=1, medal=('free', 520, fl, -4.0, .12, 1.0, 'front'), **COMFY)),
 ('15 it stops at the sofa, under the slippers', dict(hoody_=dict(SHOCK, expr='realise'), weather=1, medal=('free', STOP_X, fl, -5.5, .2, 1.0, 'front'), robot=('seat', dict(look=(10, 20), eye='wide')), cat_='lap', plaid='lap', slippers='robot')),
]
PX = STOP_X + MD - 4 + 139                                              # where it lands: bent, its left hand (pose 30/10, lean .22) closes on the disc's near edge, the disc showing whole beside it
DOWN = dict(slippers='robot', plaid='seat', cat_='left', weather=1)   # the cat jumps back to the left cushion when it hops down
PICK = [
 ('16 the robot hops down beside it', dict(hoody_=dict(SHOCK, expr='disbelief'), medal=('free', STOP_X, fl, -5.5, .2, 1.0), robot=('stand', 540, FRONT - 56, dict(eye='wide', look=(-10, 18), arms=('wave', 'wave'), air=56)), **DOWN)),
 ('17 it bends: its hand on the medal', dict(hoody_=dict(SHOCK, expr='disbelief'), medal=('free', STOP_X, fl, -5.5, .2, 1.0), robot=('stand', PX, FRONT, dict(eye='wide', look=(-20, 18), arms=((30, 10), 'down'), rot=-.22)), **DOWN)),
 ('18 it lifts it: a shiny thing!', dict(hoody_=dict(SHOCK, expr='resent'), eva_=('charmed', 'him', 10), medal=None, robot=('stand', PX, FRONT, dict(eye='wide', look=(-22, 8), arms=((95, 30), 'down'), held='L', tilt=-8)), **DOWN)),
 ('19 ITS MEDAL: a selfie with the robot', dict(hoody_=dict(SHOCK, expr='deadpan', wet=True), weather=1, eva_=EVA_BOT, medal='chest', **dict(COMFY, robot=('seat', dict(look=(-10, -16), wave=True))))),
 ('20 phone back on him: he poses', dict(hoody_=dict(OUT, wet=True, expr='forced'), weather=1, eva_=EVA_HIM, medal='chest', **COMFY)),
]

def sheet(keys, path, tw=432):
    th = int(tw * H / W); font = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 20)
    out = Image.new('RGB', (len(keys) * tw, th + 34 + 250), (22, 22, 22)); d = ImageDraw.Draw(out)
    for i, (t, st) in enumerate(keys):
        bar = 'ITS MEDAL' if st.get('medal') == 'chest' else 'HIS MEDAL'
        S = ST.shot(st, bar); im = Image.frombuffer('RGBA', (W, H), bytes(S.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB')
        out.paste(im.resize((tw, th)), (i * tw, 34)); d.text((i * tw + 6, 8), t, fill=(255, 255, 0), font=font)
        out.paste(im.resize((135, 240)), (i * tw + 6, th + 40))
    out.save(path)

if __name__ == '__main__':
    which = sys.argv[1:] or ['slippers', 'seat', 'fall', 'pick']
    for nm, keys in (('slippers', SLIPPERS), ('seat', SEATK), ('fall', FALL), ('pick', PICK)):
        if nm in which: sheet(keys, os.path.join(HERE, 'cz9_g3_%s.png' % dict(fall='medal_fall', pick='medal_pickup').get(nm, nm)))
    print('ok')
