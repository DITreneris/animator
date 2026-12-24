#include "art.h"
#include "v7hands.h"
#include <functional>
void desktop(){
 box(0,685,540,121,0xd78c5d);stripe(0,685,540,685,5);
 box(0,690,540,10,0xbf7056);box(0,796,540,8,0xf4b564);rr(-10,804,560,35,3,0x9b5145,5);
 box(0,842,540,118,0x573247);box(0,848,540,18,0x352640);
 rr(55,871,431,114,10,0x8c4a49,4);rr(224,898,92,16,8,0xcb8560,3.8);
}
void study(int f,bool close=false){
 grad(86,760,0x573c68,0xe39777);
 // small shelf
 double a=close? -74:0;
 save();T(a,0);
 rr(-35,328,179,15,2,0xa65f52,4);
 for(int j:{0,1,2}){color c[]={0x9278a5,0xa6a7c7,0xf5bd69};double y=257+9*j;
 rr(j*22+3,y,21,326-y,3,c[j],2.7);box(j*22+6,y+9,15,5,0x693b5a);}
 save();T(99,320);R(-.36);rr(-12,-54,23,58,2,0x7abab9,2.9);box(-9,-47,17,5,0x326582);rest();
 rest();
 // open window at the right
 double x=close?433:377;
 save();T(x,0);
 rr(-11,46,242,592,5,0x9e5d55,5);
 save();clipbox(0,60,220,560);grad(189,614,0x212256,0x8d99ce);
 for(auto &k:vector<vector<double>>{{44,251,2},{88,385,2.8},{67,214,3.3},{108,281,2},{54,419,3},{17,296,2},{92,430,2}})oval(k[0],k[1],k[2],k[2],0xffedce,0);
 star(66,316,5);star(126,256,7);star(44,380,4);
 for(int j: {0,1,2}){
 double p=435+34*j;box(58*j,p,60,226,0x464575);box(58*j+4,p-10,23,18,0x464575);
 for(int k:{0,1,2,3})for(int l:{0,1})box(58*j+8+l*21,p+13+33*k,12,17,l*k==3?0xffba70:0x66649a);
 }
 rest();
 rr(-25,603,255,28,5,0xe8a16c,4);
 M(-29,-4);L(60,-4);C(56,141,54,232,3,378);L(28,608);L(-35,618);Z();paint(0x743c62,4);
 M(37,36);C(34,148,19,237,-7,341);line(9,0x9f4b69);
 M(-11,415);L(-3,582);line(7,0x582e55);rr(-35,374,47,19,5,0xe3984f,3.4);rest();
}
void phoneShot(int f){
 grad(300,820,0x3f3765,0x8f5270);
 // the near silhouette of his sleeve
 double t=e(f,34,48);save();T(278-50*t,534+12*t+1.5*sin(f*.19));R(-.018-.085*t);
 stroke2({-222,451},{-154,220},129,blue,7);
 if(!V7){   // v7: the A1/A2 keys draw his hand and thumb
 M(-153,295);C(-228,255,-236,118,-211,32);L(-96,38);L(-30,236);Z();paint(peach,6);
 for(int i:{0,1,2})rr(-215-i*2,-26+66*i,92,60,27,peach,5.5);
 }
 rr(-176,-223,356,508,41,0x394467,8);
 rr(-160,-209,324,475,29,0xf8f8ff,5.5);
 box(-154,-118,312,252,0xe6eafa);
 stripe(-154,-118,154,-118,2.5,0xc0c7de);
 rr(-42,-205,84,12,6,deep,0);
 M(-127,-171);L(-142,-156);L(-127,-141);line(6,0x336ec8);
 oval(-47,-157,25,25,0xffd0d5,0);
 miniHeart(-47,-155,.77,0xea4556,0);
 M(-46,-173);L(-53,-158);L(-43,-158);L(-49,-145);line(3.2,0xffd0d5);
 label("EX",16,-155,53,29);
 label("Yesterday",0,-83,111,22,0x586386,"Open Sans");
 rr(-9,-54,143,69,32,0x2776db,0);
 label("u up?",63,-17,93,35,light,"Open Sans");
 label("Seen",91,45,84,25,0x3f506e,"Open Sans");
 rr(-141,87,282,81,39,light,3,0xaebad6);
 label("u up?",-52,129,114,42,ink,"Open Sans");
 if((f%26)<19)stripe(13,106,13,148,3.5,0x1d7aed);
 oval(99,127,33,33,0x217ae6,0);
 stripe(99,142,99,111,6.1,light);M(86,124);L(99,110);L(112,124);line(6.1,light);
 rr(-58,245,114,6,3,deep,0);
 // Two aborted taps. Keep daylight between the thumb silhouette and the arrow.
 double touch=e(f,0,8)-e(f,29,39);
 double jitter=arc(f,6,31);
 double distance=94+10*arc(f,9,18)-4*arc(f,20,28)+jitter*(5.2*sin(1.35*f)+1.1*sin(1.84*f));
 double angle=.70+.046*jitter*sin(1.07*f);
 V thumb=move({252,262},V{99,127}+polar(angle,max(88.5,distance)),touch);
 stroke2({318,420},{261+76*(1-touch),286+103*(1-touch)},133,blue,7);
 if(!V7)stroke2({273+110*(1-touch),306+102*(1-touch)},thumb,100,peach,7);
 rest();
 if(V7){
   // v7 (D1): his head peeks in at the right edge (hood, eye, cheek), the tail ends on his cheek inside x 480
   const double hx=530, hs=.45;
   save();clipbox(462,250,78,330);drawHood(hx,430,hs);boy(hx,430,hs,-.12,ANX,-9,2);rest();
   bubble(88,202,362,105,max(470.,hx-70*hs),400,.90);
 }else{
 save();clipbox(500,300,60,190);drawHood(558,421,.28);oval(507,392,6,8,peach,2.4);rest();
 bubble(88,202,362,105,500,392,.90);
 }
 label("DON’T LET ME",269,235,268,26,ink,heavy,1);
 label("TEXT HER AGAIN.",269,272,310,27,ink,heavy,1);
}
void courier(double x,double y,double sc,double tilt,double air,double ph,bool sleeping,int orient=1,int wink=0,double dip=0){
 // beak is the anchor of this local drawing
 save();T(x,y);R(tilt);S(orient*sc,sc);T(0,174);
 Pose bird={0,-dip,dip,air,0,1,0,0,0,0,ph,0};
 render_bird(bird,wink?-wink:(sleeping?64:90));
 M(-15,-175);C(-14,-190,13,-190,15,-175);L(1,-162);Z();paint(0xffa52a,3.6);stripe(-13,-175,13,-175,2.4);
 rest();
}
inline bool v7herRoom=false;
void casePadlock(){   // v7: the same yellow padlock as the safe close-up, small, over the front plate
 rr(60,716,45,40,8,0x485680,0);
   save();T(82,733);S(.17,.17);
   M(-47,4);L(-47,-38);C(-47,-103,47,-103,47,-38);L(47,4);line(33,ink);
   M(-47,4);L(-47,-38);C(-47,-103,47,-103,47,-38);L(47,4);line(22,0xe3ebfb);
   rr(-79,-35,158,115,15,0xffca31,5.6*1.6);oval(0,13,17,17,ink,0);polygon({-7,18,7,18,13,51,-13,51},ink,0);rest();
}
void casebox(double lid){
 // desktop safe, sliding lid
 rr(5,688,153,79,9,0x485680,4);rr(14,707,135,51,5,0x6074a4,2.7);
 if(V7&&!v7herRoom)casePadlock();else{
 rr(62,722,41,23,7,0xd2dcf1,2);
 oval(82,731,4,4,ink,0);stripe(82,733,82,737,2);
 }
 rr(5,681,154,17,5,0x20243f,4);
 rr(2-145*lid,682,159,18,4,0x97aada,4);
}
void profileNote(V b,double angle,double w,bool drawText){
 save();T(b.x,b.y);R(angle);memo(0,w*.32,w,0,drawText);rest();
}
void flatHeart(double x,double y,double sc,double perc,V* end=nullptr){
 save();T(x,y);S(sc,sc*.78);
 V prev={0,-15};M(0,-15);
 for(int i=1;i<=200*perc;i++){
  double a=i*.01*pi;
  V p={-2.85*16*pow(sin(a),3),-2.85*(13*cos(a)-5*cos(2*a)-2*cos(3*a)-cos(4*a))};
  L(p.x,p.y);prev=p;
 }
 if(perc>.002)line(5.5,0xbe2c46);else cairo_new_path(g);
 rest();
 if(end)*end={x+prev.x*sc,y+prev.y*sc*.78};
}
void sceneDesk(int f){
 bool receive=f<94, final=f>=411;
 study(f);
 double g0=e(f,130,135), check=e(f,121,124)*(1-g0);
 double eyedir=receive?(-5-4*e(f,56,70)+e(f,73,86)*7):final?3:8*g0-9*check;
 double closed=1-arc(f,130,134)-arc(f,57,62)-arc(f,76,80);
 V h={final?290.:285.,final?487.:486+3*cos(.14*f)+2*arc(f,67,86)};double hs=.67;
 drawHood(h.x,h.y,hs);
 Em feel=receive?ANX:final?FLAT:(f>=132?SHY:f>=123?FLAT:WAIT);
 std::function<void()> drawBirdFn, noteFn;
 auto drawBoy=[&]{boy(h.x,h.y,hs,receive?-.045:final?-.018:.071*g0-.098*check,feel,eyedir,receive?6-9*arc(f,62,81):final?-3:8-8*g0,closed,(f>=46 && f<=51)?.83*arc(f,45,52):0,final?1.:receive?0.:-.94*check+.84*g0);};
 drawBoy();
 desktop();
 // sleeping pigeon at ledge, delivery pose and departure
 double fly=e(f,156,178);
 double dip=4.5*arc(f,134,141)+6*arc(f,151,157);
 if(receive||f<134)dip+=1.4*sin(f*.09);
 double bx=451+213*fly,by=505-147*fly+dip;
 if(!final){
  oval(451,608,39*(1-fly)+.03,6,0x975351,0,ink,.45*(1-fly));
  drawBirdFn=[&]{
    // v7 (outside audit): the courier looks at the note, winks at him, looks at the note again, then takes it
    if(V7&&!receive&&((f>=134&&f<138)||(f>=148&&f<153))){v7gx=-3.5;v7gy=5.5;}
    courier(bx,by,.577,.01*sin(.2*f)-.17*fly,e(f,153,159),(f-154)*.69,receive||f<134,1,f>=134&&f<148?f-133:0,dip/.577);
    v7gx=1e9;v7gy=0;};
  drawBirdFn();
 }
 V a={87,548};
 double inspect=(!receive&&!final)?1.-.25*e(f,149,164):0;
 oval(83,711,60,10,0x834340,0,ink,.4);if(V7&&receive){a.y+=4*arc(f,74,80);}   // v7: a small proud nod as it hands the pencil over
 robot(a,-.08+.19*e(f,51,60)-.18*e(f,74,84)+.29*inspect-(V7&&receive?.07*arc(f,74,80):0),final?0:receive?(f>64&&f<91?1:0):2,inspect,receive&&f>=AI_LINE&&f<91,.9*sin(f*.11));
 V railPalm={32,679};
 if(final){
  double reach=e(f,422,434),open=e(f,435,441);
  railPalm=move(railPalm,{141,677},reach);
  railPalm.x-=131*open;
  railPalm.y-=9*arc(f,422,434);
  railPalm=armIK({56,613},railPalm,34,30,18,light,3.8);
 }else{
  railPalm=armIK({56,613},railPalm,34,30,18,light,3.8);palmHand(railPalm,12,light);
 }
 V armR={h.x+57,h.y+106},armL={h.x-57,h.y+106};
 // pad and his free hand
 pad(307,690,145,74);
 if(final)flatHeart(311,726,.61,1);
 if(receive||final){
  V freeHand=armIK(armR,{374,704},46,40,28);palmHand(freeHand,14);
 }else{
  // grasping the left corner of the note
  double give=e(f,135,153);
  double release=e(f,156,170);
  double w=116;
  double mx=mix(303,bx,give);
  double my=mix(690,by,give)-13*e(f,122,128)*(1-give);
  double ang=-.05-.13*arc(f,135,153)-.17*fly;
  V grip=V{mx,my}+polar(ang,-w*.538)+polar(ang+pi/2,w*.29);
  V hp=move(grip,{370,677},release);
  if(f>156)hp=move({390.5,542.5},{371,676},release);
  if(!(V7&&f>=153))hp=armIK(armR,hp,46,40,28);
  auto noteInBeak=[=]{
   profileNote({mx,my},ang,w,true);
   if(f>=153){
    save();T(mx,my);R(-.17*fly);S(.577,.577);
    M(-15,-2);C(-14,-17,13,-17,15,-2);L(1,11);Z();paint(0xf9a52d,3.8);
    rest();
   }
  };
  noteInBeak();
  if(!(V7&&f>=153))pinchHand(hp,14.4,peach,3.5,ang);
  if(V7&&f>=153)noteFn=noteInBeak;   // v7: the note goes back on top of the redrawn pigeon, in its beak
 }
 // phone surrender, pencil handover, last surrender
 V pa,ha,j,ja={142,651};
 if(receive){
  double offer=e(f,44,55),sink=e(f,56,70),take=e(f,70,83),he=e(f,73,91);
  V phone={210-35*offer-81*e(f,56,65),594+12*offer+140*sink};
  double slope=-.25+.25*offer-.05*sink;
  ha=move(phone+V{18,13},{251,677},e(f,55,66));
  pa=move({143,660},phone+V{-18,14},offer);
  pa=move(pa,{103,678},e(f,64,68));
  pa=move(pa,{169,641},take);
  pa=move(pa,{146,672},e(f,88,96));
  ha=move(ha,{219,628},he);
  ja=move({145,646},{151,664},take);
  j={236+10*sink,661+22*sink-17*he};
  pa=armIK({118,613},pa,34,30,18,light,3.5);
  ha=armIK(armL,ha,46,40,28);
  if(f<=69){save();clipbox(0,0,540,705);phoneSmall(phone,slope);phoneGrip(phone,slope,1,peach);rest();}
  // pencil slides into the offer
  if(f>=69){
    double t=e(f,69,82);
    V tip=move({64,687},{138,649},t);
    pencil(tip,-.25,102,5.6);
  }
  if(f>=69)palmHand(pa,13,light);
  if(f>69)palmHand(ha,14.6);
  casebox(1-e(f,66,70));
  if(f>=63){
   bubble(45,225,314,91,132,548,.22);
   label("TRY JOURNALING.",201,270,280,26,ink,heavy,1.2);
  }
 }else if(!final){
  V hold=move({179,670},{187,687},e(f,122,138));
  double slope=-1.98-.14*e(f,145,164);
  hold=armIK(armL,hold,46,40,29);pencil(hold-polar(slope,54),slope,107,5.1);pinchHand(hold,14.8,peach,3.5,slope);
  // The robot checks the latch with both eyes down. The note passes behind him.
  casebox(0);
  double test=e(f,121,127)-e(f,133,141);
  V knuckle=move({124,690},{82,731},test);
  knuckle.y-=4*arc(f,127,131);
  knuckle=armIK({118,613},knuckle,34,30,18,light,3.8);palmHand(knuckle,13,light);
 }else{
  // He stares out the window. He steers the tip ABOVE the open palm,
  // sets the pencil down, then lets go after the robot closes its grip.
  double give=e(f,416,431), take=e(f,436,449);
  V tip=move({255,685},{134,643},give);
  tip.y-=31*arc(f,416,431)+4*arc(f,426,432);
  tip=move(tip,{24,674},take);
  double ang=mix(-2.19,-.21,e(f,416,429))+.15*take;
  double pinch=e(f,431,435);
  V anchor=tip+polar(ang,31);
  pa=move({164.3,647},anchor+V{0,7},pinch);
  V owner=tip+polar(ang,56+20*give);
  ha=move(owner,{250,692},e(f,435,445));
  ha.y-=5*arc(f,435,445);
  V aiReach=armIK({118,613},pa+V{-10,2},34,30,18,light,3.8);
  pa=aiReach-V{-10,2};
  ha=armIK(armL,ha,46,40,28);
  save();clipbox(0,0,540,704);
  if(V7)cairo_rectangle(g,0,0,0,0),cairo_clip(g);   // v7: the B5 key draws these hands and the pencil
  waitingHand(pa,1-.19*pinch,pinch,-.05-.04*pinch);
  pencil(tip,ang,104,5.1);
  if(pinch>0){
    // The thumb rolls over the shaft from the base of the palm.
    save();T(pa.x-4,pa.y);R(ang);double top=2-18*pinch;
    M(-9,6);C(-10,top-5,-2,top-5,1,top-5);
    C(8,top-5,12,top+3,8,top+9);C(7,top+12,4,6,1,6);
    Z();paint(light,0);
    M(-9,6);C(-10,top-5,-2,top-5,1,top-5);
    C(8,top-5,12,top+3,8,top+9);line(2.9);
    rest();
  }
  rest();if(!V7)palmHand(ha,14.6);
  casebox(e(f,435,441));palmHand(railPalm,12,light);
 }
 // v7: the Gemini key of this pose over the hands, then his head and the pigeon again on top (they animate)
 const char* k=!V7?nullptr:receive?(f<56?"B1":f<70?"B2":"B3"):final?"B5":(f>=122&&f<153)?"B4":(f>=153)?"B4n":nullptr;
 if(V7&&final){   // outside audit: he doesn't give the pencil up: tug of war (Gemini), then it's gone, fingers still pinched
   int t=(int)f-411; int i=t<3?1:t<19?t:0;
   char nm[32]; snprintf(nm,32,"tugplate_%02d.png",i);
   save();T(0,280);S(.5,.5);cairo_set_source_surface(g,v7layer(nm),0,0);cairo_pattern_set_filter(cairo_get_source(g),2);cairo_paint(g);rest();   // the padlock is in the plates (the box moves)
   k=nullptr;
 }
 if(k){
   save();T(0,280);S(.5,.5);
   // pose to pose, but each change dissolves over 3 frames so the robot doesn't jump (people jump less)
   const char* kp=nullptr; double ka=1;
   if(receive&&f>=56&&f<59){kp="B1";ka=(f-55)/4.;} else if(receive&&f>=70&&f<73){kp="B2";ka=(f-69)/4.;}
   if(kp){cairo_set_source_surface(g,v7layer(std::string("key_")+kp+".png"),0,0);cairo_pattern_set_filter(cairo_get_source(g),2);cairo_paint(g);}
   cairo_set_source_surface(g,v7layer(std::string("key_")+k+".png"),0,0);cairo_pattern_set_filter(cairo_get_source(g),2);cairo_paint_with_alpha(g,ka);rest();
   casePadlock();
   drawBoy();
   if(drawBirdFn&&(k[1]!='4'||k[2]=='n'))drawBirdFn();
   if(noteFn)noteFn();
 }
}
