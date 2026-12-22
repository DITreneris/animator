// Two complementary cameras in her room. The wide is a pull back on the same set.
// All points in this handwriting path are in the close-up pad's local coordinates.
struct Stroke {
 V a,b,c,d;
 double start,stop;
 V sample(double t) const {
   double u=1-t;
   return a*(u*u*u)+b*(3*u*u*t)+c*(3*u*t*t)+d*(t*t*t);
 }
};
// The line grows under the pencil, including the loop of the y and the start of the s.
double writeWidth=14.5;
V writeBack(double f){
 const Stroke script[]={
   {{-99,101},{-130,187},{-85,174},{-47,99}, 0,4.7},
   {{-47,99},{-60,144},{-73,245},{-118,239},4.7,9.0},
   {{-118,239},{-156,229},{-61,171},{-11,149},9,12.4},
   {{-11,149},{52,124},{18,81},{-8,108},12.4,15.2},
   {{-8,108},{-48,155},{-4,192},{58,134},15.2,19.5},
   {{58,134},{67,124},{74,110},{83,104},19.5,24}
 };
 V tip=script[0].a; M(tip.x,tip.y);
 for(auto &seg:script){
   if(f<seg.start)break;
   double u=sat((f-seg.start)/(seg.stop-seg.start));
   for(int k=1;k<=32;k++){
      tip=seg.sample(u*k/32.);L(tip.x,tip.y);
   }
 }
 line(writeWidth,0x151932);return tip;
}
void answer(int t){
 grad(190,790,0xab5545,0xe0995d);
 for(int j:{0,1,2}){stripe(0,218+j*299,540,218+j*299,3.8,0x864446);stripe(0,222+j*299,540,222+j*299,3,0xf4af7c);}
 // The received note stays in her right hand. She writes with her left.
 double drift=2.6*e(t,0,14);
 V hold={438,338+drift};
 if(!V7)stroke2({593,579},hold,81,0x986ca7,7);
 const double noteY=V7?-8:0;   // v7: note raised so its folded corner clears the pad (outside audit)
 save();T(306,338+drift+noteY);R(.075);
 oval(2,82,167,43,0x8c423e,0,ink,.5);
 memo(0,0,316,0,true);rest();
 if(V7&&getenv("V7G3")){   // earlier pick: library hand her_G3 (note cut away), thumb pinches the note's right edge
   const V pinch{30,104}; const double s=.62, rot=.36;
   V at=hold+V{12,0};
   V c0=handMap({205,232},pinch,at,rot,s), c1=handMap({150,175},pinch,at,rot,s);
   tubeArm(c0,unit(c0-c1),150*s,0x986ca7,7);
   drawHand("her_G3_bold_a_nonote.png",pinch,at,rot,s);
 }
 else if(V7){   // library hand her_G4 mirrored, note cut away: only her thumb is in front of the note, fingers behind it
   const double HOLDY=getenv("V7HY")?atof(getenv("V7HY")):10; const double s=.8, rot=.075;
   V at=V{306,338+drift+noteY}+V{158*cos(rot)-HOLDY*sin(rot),158*sin(rot)+HOLDY*cos(rot)};
   const V edge{241-55.,72}; V c0=handMap({241-228.,222},edge,at,rot,s,true), c1=handMap({241-172.,150},edge,at,rot,s,true);
   tubeArm(c0,unit(c0-c1),105*s,0x9569a7,7);
   drawHand("her_G4_bold_a_nonote.png",{241-55.,72},at,rot,s,true);
 }
 else palmHand(hold+V{18,3},39,skin2,6,.18);
 save();T(259,451);R(-.035);
 oval(1,285,219,57,0x803e38,0,ink,.52);
 pad(0,0,430,310);
 for(int j:{74,173,269})stripe(-192,j,192,j,2,0xf3cb67);
 double progress=min(22.,t*1.16);
 V tip=writeBack(progress);
 double angle=2.25+.06*sin(t*.4)-.10*e(t,10,20);
 // She moves her hand below the baseline to reveal both letters.
 V grip=tip+polar(angle,149),wrist=grip+V{-20,58};
 if(V7){   // library hand her_G1: pencil and fist in one PNG; its tip rides the stroke
   const V pTip{332,10}; const double s=.85, rot=angle-2.324+.07*sin(t*.8);   // ~4 deg wrist roll while writing
   V c0=handMap({75,312},pTip,tip,rot,s), c1=handMap({140,225},pTip,tip,rot,s);
   tubeArm(c0,unit(c0-c1),150*s,0x9569a7,7);
   drawHand("her_G1_bold_a.png",pTip,tip,rot,s);
   // graphite point in pencil grey, so the tip stays readable against the dark handwriting
   V d=polar(rot+2.324,1.); V q=tip+d*18, w=tip+d*9;
   M(tip.x,tip.y);L(q.x-d.y*7,q.y+d.x*7);L(q.x+d.y*7,q.y-d.x*7);Z();col(0xfbe6cf);cairo_fill_preserve(g);line(2.4,ink);
   M(tip.x,tip.y);L(w.x-d.y*3.6,w.y+d.x*3.6);L(w.x+d.y*3.6,w.y-d.x*3.6);Z();col(0xfff3c4);cairo_fill_preserve(g);line(1.6,0xfff3c4);
   M(tip.x,tip.y);L(w.x-d.y*3.6,w.y+d.x*3.6);L(w.x+d.y*3.6,w.y-d.x*3.6);Z();col(0x4a4f5c);cairo_fill(g);
   rest();return;
 }
 armIK({-297,481},wrist,180,165,62,0x986ca7,7);
 palmHand(wrist,67,skin2,7,angle);
 pencil(tip,angle,360,4.6);
 pinchHand(grip+V{-7,-2},43,skin2,6,angle);
 rest();
}
void roomBackground(){
 grad(180,701,0xffb772,0xffe6a2);
 for(int side:{0,1}){
  save();if(side){T(540,0);S(-1,1);}
  M(-4,-360);L(114,-360);L(114,0);C(115,189,104,338,22,507);L(60,762);L(-10,767);Z();paint(0xe8735b,4,0x703442);
  M(66,-360);L(66,0);C(65,181,54,352,8,426);line(9,0xc35750);
  rr(-20,480,63,29,12,0xfabe6b,4,0x6a3645);rest();
 }
 box(540,-420,340,1250,0xdd735f);
 stripe(540,-420,540,760,4,0x703442);
 stripe(560,-420,560,760,12,0xf8976b);
 // The background beyond the previous shot is only visible after the pullback.
 box(-90,621,1010,455,0xa34b41,5,0x7d3439);roomLamp(112,444);
}
void herSill(){
 box(-160,698,1080,505,0x7e4140,6);box(-160,702,1080,80,0xe59a60,5);box(-160,778,1080,19,0xffbf76,4);
 rr(38,840,710,216,15,0x924746,6,0x5b3040);rr(265,878,235,27,12,0xd58455,5,0x5b3040);
}
std::function<void()> herBirdFn;
void herRoom(int f){
 // 162..203 receiving. 204..245 the interruption.
 const double t=f-204;
 bool reveal=t>=0;
 double wide=V7?1.:e(t,7,18)+.017*arc(t,18,22);
 double z=1-.286*wide;
 // v7: one medium framing for the whole shot, both of them and the robot whole.
 double camZ=getenv("V7Z")?atof(getenv("V7Z")):.735, camX=getenv("V7X")?atof(getenv("V7X")):219, camY=getenv("V7Y")?atof(getenv("V7Y")):462;
 if(V7)z=camZ;

 save();if(V7)T(camX,camY);else T(320-129*wide,440+55*wide);S(z,z);T(-320,-440);
 roomBackground();
 double arrived=e(f,161,169),take=e(f,168,179),fly=e(f,177,197);
 double surprise=e(t,4,8), resign=e(t,16,24);
 double gx=320+4*surprise-8*resign;
 double gy=440+1.6*cos(f*.19)-8*surprise+14*resign;
 // robe, rim and lowered collar
 rr(gx-102,gy+62,210,270,82,0x986ca7,5);
 polygon({gx-51,gy+84,gx+48,gy+84,gx,gy+178},0xffd489,4);
 M(gx-48,gy+68);L(gx+33,gy+212);line(30,0x291e34);M(gx-48,gy+68);L(gx+33,gy+212);line(21,0xc792bc);
 M(gx+46,gy+68);L(gx-42,gy+209);line(30,0x291e34);M(gx+46,gy+68);L(gx-42,gy+209);line(21,0xc792bc);
 girlhead(f,gx,gy,.99);
 herSill();
 pad(367,698,177,63);
 // The letter is held by the corner opposite the courier. He waits for her grip.
 double bx=135-190*(1-arrived)-258*fly-48*e(f,171,180);
 double by=563-51*(1-arrived)-176*fly-19*arc(f,171,180);
 double ax=1-arrived+fly+.07*arc(f,171,180);
 double w=177;
 double mx=mix(135-190*(1-arrived),232,take)-23*resign;
 double my=mix(563-51*(1-arrived),534,take)+36*e(f,187,202)+21*resign;
 double ta=-.065-.1*(1-arrived)+.14*arc(f,168,179)-.086*resign;
 if(!reveal){
   oval(137-48*e(f,171,180),700,48*arrived*(1-fly)+.03,7,0xb46052,0,ink,.5*arrived*(1-fly));
   courier(bx,by,.775,-.06-.18*fly,ax>0?min(1.0,ax*5):0,(f-164)*.78,false,-1);
   if(V7&&fly<1)herBirdFn=[=]{save();T(camX,camY);S(z,z);T(-320,-440);   // same camera as the shot (the pigeon jumped in size)
     courier(bx,by,.775,-.06-.18*fly,ax>0?min(1.0,ax*5):0,(f-164)*.78,false,-1);rest();};
 }
 V corner=V{mx,my}+polar(ta,w*.47)+polar(ta+pi/2,w*.37);
 V grip=move({227,684},corner,e(f,162,169));
 const bool keyOn=V7&&f>=185;   // the C1 key has fully dissolved in by then   // v7: from here the C keys draw her arms, hands and the note
 if(!keyOn){
 arm({249,573},{220,662},grip,35,0x986ca7,4.2);
 profileNote({mx,my},ta,w,true);
 if(f<170){
  save();T(bx,by);S(.76,.76);
  M(-15,-2);C(-14,-17,13,-17,15,-2);L(1,11);Z();paint(0xffa52a,3.6);rest();
 }
 pinchHand(grip,19,skin2,4.3,ta);
 }
 // Her reply is upside-down from the window. Keep the point in contact with the ink.
 // v7: her reply faces the camera and fills the pad, so "ye" reads at phone size.
 const double wx=V7?397:367, wy=V7?677:761, sx=V7?.56:-.41, sy=V7?.33:-.196;
 if(V7)writeWidth=19;
 save();T(wx,wy);S(sx,sy);V projected=writeBack(reveal?(22+2*e(t,0,5)):-1);rest();
 writeWidth=14.5;
 V nib={wx+sx*projected.x,wy+sy*projected.y};
 double lift=e(f,184,201);
 V tip=move({378,746},nib,lift);
 tip.y-=43*arc(f,184,201);
 double a=-.085-1.10*lift;
 double len=146;
 V contact=tip+polar(a,69);
 V palm=move({441,662},contact,e(f,178,184));
 const V V7HANG={598+V7RX,676};
 if(V7 && !reveal){
   // v7: her AI is on the table from her first wide, asleep on its safe:
   // head down, both arms hanging, antenna dim, a slow breath.
   save();T(663+V7RX,500);S(-1.39,1.39);
   oval(0,163,60,10,0x8f4d45,0,ink,.4);
   robot({0,0},.17,3,.6,false,1.6*sin(f*.08));
   armIK({-30,65},{-40,140},34,30,18,light,3.6);palmHand({-40,140},12.5,light);
   T(-87,-548);casebox(0);rest();
   // The front hand hangs limp just outside the body line, so the wake's reach never folds.
   armIK({620+V7RX,590},V7HANG+V{6,-6},46,40,25,light,4.9);
   palmHand(V7HANG,12.5,light,3.5,1.35);
 }
 if(!reveal){
   armIK({398,571},palm,40,36,35,0x986ca7,4);
   pencil(tip,a,len,5.1);pinchHand(palm,18,skin2,4,a);
   rest();return;
 }
 // Only the palm enters initially. The camera reveals an identical AI facing left.

 // v7: the wake snaps in 4 frames, then the v6 reach starts from the hanging hand.
 double wake=V7?e(t,0,4):1;
 double reach=V7?e(t,3,9):e(t,0,6), give=e(t,20,32), close=e(t,32,35), pull=e(t,35,42);
 double angle=mix(a,-pi+.21,e(t,19.8,29.3))-.16*pull;
 // Roll the pencil clear of her chin. Lead the tip over the lip of the cupped hand.
 tip.x=mix(tip.x,447.,e(t,20,27))+113*e(t,26,32);
 tip.y=mix(tip.y-16*surprise-10*e(t,20,23),603.,e(t,23,28.5))+27*e(t,29,32);
 tip=move(tip,{694.+V7RX,644},pull);
 V shaft=tip+polar(angle,43);
 V paw=move(V7?V7HANG+V{-14,-4}:V{574,661},{474,632},reach);
 paw.x+=44*e(t,10,19);
 paw.y-=11*arc(V7?t-3:t,0,7);
 paw=move(paw,shaft+V{0,10},close);
 V herGrip=tip+polar(angle,69+37*give);
 palm=move(herGrip,{419,704},e(t,35,41));palm.y-=9*arc(t,35,41);
 // Back arm, white body and the safe are fixed on the table.
 save();T(663+V7RX,500);S(-1.39,1.39);
 oval(0,163,60,10,0x8f4d45,0,ink,.4);
 robot({0,V7?-2.5*arc(t,2.5,5.5):0.},mix(.17,-.06,wake)+.093*e(t,15,21)-.09*e(t,27,33),V7&&t<3?3:0,.6*(1-wake));
 V backHand=V7?move(V{-40,140},V{-53,134},wake):V{-53,134};
 armIK({-30,65},backHand,34,30,18,light,3.6);palmHand(backHand,12.5,light);
 T(-87,-548);casebox(0);rest();
 armIK({620.+V7RX,590},paw+V{14,4},46,40,25,light,4.9);
 armIK({gx+78,gy+131},palm,40,36,35,0x986ca7,4);
 // v7: the limp sleeping hand holds its shape until the reach starts.
 if(V7&&t<3)palmHand(V7HANG,12.5,light,3.5,1.35);
 else{save();T(paw.x,paw.y);S(-1,1);
 waitingHand({0,0},1.40-.26*close,close,-.05-.04*close);rest();}
 pencil(tip,angle,len,5.1);
 if(close>0){
    save();T(paw.x+5,paw.y);R(angle+pi);S(-1.4,1.4);
    double top=2-18*close;
    M(-9,6);C(-10,top-5,-2,top-5,1,top-5);
    C(8,top-5,12,top+3,8,top+9);C(7,top+12,4,6,1,6);
    Z();paint(light,0);
    M(-9,6);C(-10,top-5,-2,top-5,1,top-5);
    C(8,top-5,12,top+3,8,top+9);line(2.9);rest();
 }
 pinchHand(palm,19,skin2,4.3,angle);
 rest();
}
