from math import hypot
"""Film timing, the loaded drive, inventory and the visible contacts."""
from math import degrees
import unittest
from motion import *

# r2: cues past 606 are the warped loop clock (loopback.py); the motion functions
# are only ever called with the original cues, so test those.
TIMES = sorted(set(range(630)).union(c for c in (cue(n) for n in range(COUNT)) if c<630))


class Mint(unittest.TestCase):
    def test_edit(self):
        self.assertEqual(COUNT,480+108)
        self.assertEqual(cue(COUNT),630+108)
        for n in range(COUNT):
            self.assertLess(cue(n),cue(n+1))
            self.assertEqual(frame(cue(n)),n)
        for m in range(520,559):self.assertEqual(cue(m-158),m)
        for m in range(561,631+108):self.assertEqual(cue(m-150),m)
        self.assertEqual(frame(561)-frame(558),11)
        for k in list(STRIKES[1:])+[j for l in LOADS for j in (*l.small,*l.big,l.mid,l.top,l.up)]:
            self.assertEqual(cue(frame(k)),k)

    def test_inventory(self):
        self.assertEqual(len(set(STRIKES)),22)
        self.assertEqual([len(l.hits) for l in LOADS],[3,6,12])
        self.assertEqual([sum(l.count(q) for l in LOADS) for q in (-1,1)],[14,7])
        self.assertEqual(sum(l.count(q) for l in LOADS for q in (-1,1))+1,len(STRIKES))
        for l in LOADS:
            self.assertLess(arrival(l.hits[-1]),l.up-7)
            for q in (-1,1):
                self.assertEqual(len(pieces(l,q)),l.count(q))

    def test_drive(self):
        for i,k in enumerate(STRIKES):
            self.assertAlmostEqual(turns(k),i)
            self.assertAlmostEqual(press(k)[2],1364)
        for f in TIMES:
            p,c,y=press(f)
            self.assertAlmostEqual(dist(p,CAM),PIN)
            self.assertAlmostEqual(dist(p,c),ROD)
            self.assertEqual(c[0],CAM[0])
            self.assertAlmostEqual(dist(HUB,handle(f)),CRANK)
            self.assertLessEqual(y,1364.00001)
            if 141<f<205 or 355<f<426:
                lo=7 if f<205 else 20
                self.assertTrue(lo<turns(f)<lo+1)
                self.assertLess(y,1364)

    def test_struggle(self):
        for peak,kickback in ((190,195),(374,381),(393,401),(410,416)):
            self.assertLess(turns(kickback),turns(peak))
        for f in TIMES:
            if 141<=f<=205:self.assertEqual(brace(f)[1],0)
            if 368<=f<=413:
                wrist,k=brace(f)
                self.assertEqual(k,1)
                self.assertAlmostEqual(dist(wrist,HUB),55)
                self.assertGreater(dist(wrist,handle(f)),63)
                sh,el,w=support_arm(f)
                self.assertEqual(wrist,w)
                self.assertAlmostEqual(dist(sh,el),118*HS)
                self.assertAlmostEqual(dist(el,w),112*HS)

    def test_pressure(self):
        for f in TIMES:self.assertTrue(0<=pressure(f)<=1)
        for f in (374,393,410):
            self.assertGreater(pressure(f),.92)
            self.assertTrue(any(abs(n-f)<=4 and k>=.6 for n,k in VENTS))
        self.assertLess(pressure(0),pressure(190))
        self.assertAlmostEqual(pressure(450),.035)
        self.assertLess(fatigue(0),fatigue(147))
        self.assertLess(fatigue(147),fatigue(393))

    def test_recount(self):
        for f in TIMES:
            left,right=inventory(f)
            self.assertGreaterEqual(min(left,right),0)
            total=sum(l.count(1) for l in LOADS if l.small[1]<=f)
            self.assertEqual(left+right+int(counting(f) is not None),total)
            if counting(f):
                self.assertLess(min(dist(counting(f)[0],h) for h in manager_hands(f)),38)
        self.assertEqual([inventory(f) for f in (102,131,181,204,629)],
                         [(1,0),(0,1),(1,0),(0,1),(0,7)])

    def test_guard(self):
        for l in LOADS:
            b=l.small[1]
            self.assertEqual(stash(b,0),745)
            self.assertEqual(stash(b+8,0),806)
        self.assertEqual(guard(357),1)
        self.assertEqual(stash(357,1),937)
        self.assertEqual(look_up(358),1)

    def test_lift_and_handoffs(self):
        for l in LOADS:
            self.assertEqual(elevation(l.dock),BOT)
            self.assertEqual(elevation(l.up),BOT)
            for q in (-1,1):
                y=TOP if q==-1 else MID
                t=l.top if q==-1 else l.mid
                self.assertLess(elevation(t),y)
                self.assertEqual(elevation(t+5),y)
                a,b=l.delivery(q)
                self.assertLess(abs(elevation(a)-y),4)
                self.assertEqual(elevation(b),y)
                self.assertEqual(payload(a,l,q),delivery(a,l,q))
                prior=tower_before(l,q)
                end=(DESK[q][0],DESK[q][1]-EXEC*prior)
                self.assertEqual(delivery(b,l,q),end)
                self.assertLess(delivery((a+b)/2,l,q)[1],(end[1]+payload(a,l,q)[1])/2-13)
                for f in TIMES:
                    if a<=f<=b:
                        centre=delivery(f,l,q)
                        h=robot_arm(f,q)[2]
                        self.assertLess(dist(centre,h),63)
                        self.assertLess(abs(centre[1]-h[1]),28)
                        if prior and centre[0]-56<DESK[-1][0]+56:
                            self.assertLessEqual(centre[1],end[1]+1e-6)
        self.assertLess(elevation(LOADS[-1].mid),elevation(LOADS[0].mid))
        self.assertEqual(elevation(513),BOT)

    def test_hoody(self):
        for f in TIMES:
            a,e,h=hoody_arm(f)
            self.assertAlmostEqual(dist(a,e),118*HS)
            self.assertAlmostEqual(dist(e,h),112*HS)
            if f<=446 or f>=603:self.assertLess(dist(h,handle(f)),.0001)
            u,v,d=dist(a,e),dist(e,h),dist(a,h)
            self.assertGreater(degrees(acos((u*u+v*v-d*d)/(2*u*v))),70)
    def test_courier(self):
        for f in TIMES:
            for q in (-1,1):
                a,e,h=robot_arm(f,q)
                self.assertAlmostEqual(dist(a,e),68*S,places=4)
                self.assertAlmostEqual(dist(e,h),68*S,places=4)
        for l in LOADS:
            for q in (-1,1):
                a,b=l.delivery(q)
                for f in TIMES:
                    if l.up<=f<=a:
                        self.assertLess(dist(robot_arm(f,q)[2],payload(f,l,q)),31)

    def test_last_coin(self):
        # r4: the coin never reaches Hoody. It waits on the tray, MY AI's hand takes it
        # to its own chest, and the coin is in exactly one place on every frame.
        import award as AW
        self.assertEqual(arrival(STRIKES[-1]),440)
        for f in TIMES:
            if 440<=f<=AW.COIN[1]:self.assertEqual(last_coin(f),(497,1489))
            if AW.COIN[1]<=f<=557:self.assertLess(abs(dist(last_coin(f),claw(f,-1))-hypot(40,20)),1e-6)
            if 440<=f<557:self.assertGreater(dist(last_coin(f),working_hand(f)),payday_radius(f)+30)
        self.assertEqual(last_coin(557),chest(557))
    def test_award(self):
        # The frame is always in one place: on its nail, in MY AI's hand or in Hoody's palm,
        # and a hand that holds it is at its grip.
        import award as AW
        for f in TIMES:
            centre,ang,state=AW.where(f)
            if state=='wall':self.assertEqual(centre,AW.HOOK)
            if AW.PICK<=f<AW.GIVE[0] or f>=AW.TAKE[1]:
                g=AW.grip_of(centre);self.assertLess(dist(g,claw(f,-1)),1e-6)
            if state=='palm':
                self.assertLess(dist(centre,AW.palm_centre(min(f,AW.TAKE[1]))),1e-6)
            if f<AW.PICK-6:self.assertEqual(state,'wall')
            if f>=557:self.assertEqual(last_coin(f),chest(f))
        self.assertEqual(frame(557)-frame(543),14)
        self.assertEqual(relief(561),1)
        self.assertEqual(relief(574),0)
        self.assertEqual(working_hand(557),working_hand(579))
        self.assertAlmostEqual(payday_radius(543),1.18*38)

    def test_return_to_work(self):
        self.assertAlmostEqual(turns(442)-turns(446),.017)
        for f in range(446,606):
            self.assertAlmostEqual(turns(f),21.693)
        self.assertGreater(turns(624)-turns(604),.16)
        self.assertAlmostEqual(turns(627),22)
        for f in range(603,630):
            self.assertLess(dist(working_hand(f),handle(f)),1e-6)
            self.assertEqual(last_coin(f),chest(f))

    def test_drive_restart(self):
        for f in range(627,631):
            self.assertAlmostEqual(turns(f)-turns(f-630),22)
            self.assertAlmostEqual(pressure(f),pressure(f-630))
            self.assertAlmostEqual(dist(handle(f),handle(f-630)),0)
            self.assertAlmostEqual(press(f)[2],press(f-630)[2])
        self.assertAlmostEqual(dist(human(630),human(0)),0)

    def test_correction(self):
        self.assertEqual(crooked(328),37)
        for f in range(337,344):
            x,y=command(f)
            self.assertTrue(pointing(f))
            self.assertAlmostEqual(x,392+crooked(f))
            self.assertTrue(556<y+62<578)
            self.assertLessEqual(crooked(f),crooked(f-1))
        self.assertEqual(crooked(343),0)
        self.assertEqual(inventory(cue(COUNT-1)),(0,7))

    def test_coffee(self):
        for f in range(151,168):
            self.assertTrue(pointing(f))
            self.assertEqual(command(f)[0],first_cash(f)+45)
            self.assertEqual(coffee(f),1)
        self.assertEqual(first_cash(167),171)
        self.assertNotEqual(cup(152)[2],cup(161)[2])
        self.assertEqual(coffee(205),1)
        self.assertEqual(cup(0)[:2],(144,604))
        self.assertEqual(cup(223)[0],144)
        self.assertLess(abs(cup(223)[1]-556),1.5)
        self.assertEqual(cup(255)[:2],(50,604))

    def test_belt_travel(self):
        from antique import belt_travel
        for a,b in zip(TIMES,TIMES[1:]):
            d=belt_travel(b,-1)-belt_travel(a,-1)
            self.assertAlmostEqual(d,RADIUS*(phase(b)-phase(a)))
            self.assertAlmostEqual(d,belt_travel(a,1)-belt_travel(b,1))

    def test_load_progression(self):
        light,drag,stuck=(max(pressure(f) for f in TIMES if a<=f<=b)
                          for a,b in [(0,50),(141,205),(355,426)])
        self.assertLess(light,.45)
        self.assertTrue(.63<drag<.70)
        self.assertGreater(stuck,.98)
        self.assertAlmostEqual(body_angle(190),.11)
        self.assertEqual(brace(190)[0],(59,1562))
        self.assertGreater(body_angle(410),.38)
        for f in (393,410):
            self.assertEqual(brace(f)[1],1)
            self.assertEqual(coffee(f),1)

    def test_courier_responds_to_orders(self):
        for t,departure in zip(TAPS, [l.down for l in LOADS]+[477]):
            self.assertTrue(pointing(t))
            self.assertEqual(cue(frame(t)),t)
            self.assertGreater(command(t)[1],command(t-3)[1])
            self.assertEqual(respond(t),0)
            self.assertEqual(respond(t+5),1)
            self.assertGreater(respond(departure),0)
            self.assertLess(t,departure)

    def test_manager_holds_all_seven(self):
        self.assertEqual(stash(504,1),993)
        for f in range(517,630):
            self.assertEqual(inventory(f),(0,7))
            left,right=manager_hands(f)
            self.assertEqual(stash(f,1),906)
            self.assertLess(left[0],stash(f,1))
            self.assertGreater(right[0],stash(f,1))

    def test_stack_balance(self):
        self.assertEqual(tower_lean(451),0)
        self.assertEqual(tower_lean(464),88)
        self.assertEqual(tower_lean(475),83)
        for f in TIMES:
            if f<451: continue
            centres=[-tower_lean(f)*(i/11)**1.16 for i in range(12)]
            for j in range(1,12):
                cm=sum(centres[j:])/(12-j)
                self.assertLess(abs(cm-centres[j-1]),56)

    def test_empty_palm(self):
        self.assertEqual(frame(561)-frame(557),12)
        for n in range(frame(557),frame(561)+1):
            t=cue(n)
            self.assertEqual(last_coin(t),chest(t))
            self.assertEqual(relief(t),1)
            self.assertEqual(working_hand(t),working_hand(557))
        # r3b: the empty palm, the coin going into the slot, MY AI's face, then (reaction beat) us.
        self.assertGreater(last_look(561)[1],0)
        self.assertGreater(last_look(574)[0],last_look(561)[0])
        self.assertLess(last_look(587)[1],0)
        self.assertEqual(last_look(589),(0.,0.))
        self.assertLess(frame(574),frame(589))

    def test_platform_is_in_front_of_belt(self):
        from episode import stage,picture
        from PIL import Image
        bg=stage()
        for n in [28,48,156,254,268,352]:
            t=cue(n)
            sf=picture(t,bg)
            sf.flush()
            im=Image.frombuffer('RGB',(1080,1920),sf.get_data(),'raw','BGRX',sf.get_stride(),1)
            self.assertEqual(im.getpixel((550,round(elevation(t)+18))),(175,207,223))

    def test_exit_and_arrival(self):
        coins=[(h,q,i+1) for load in LOADS for q in (-1,1)
               for i,h in enumerate(pieces(load,q))]
        coins.append((STRIKES[-1],-1,1))
        self.assertCountEqual([c[0] for c in coins],STRIKES)
        for h,q,i in coins:
            self.assertAlmostEqual(press(h)[2],1364)
            self.assertEqual(trajectory(h+1,h,q,i),(808,1368,0))
            path=[trajectory(f,h,q,i) for f in range(h+1,arrival(h)+1)]
            self.assertTrue(all(a[0]>b[0] and a[2]<b[2] for a,b in zip(path,path[1:])))
            x,y,t=path[-1]
            self.assertEqual(t,1)
            self.assertLessEqual(abs(x-X-53*q),18)
            if h==STRIKES[-1]:
                self.assertEqual((x,y),last_coin(arrival(h)))
            else:
                self.assertTrue(MONEY_Y-126<=y<MONEY_Y)
