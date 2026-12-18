#include "courier.h"
// Both versions start with a quiet return to the same desk. The AI stays small.
void palmForBird(V p,double size,color colorOfHand,bool mirror){
 save();T(p.x,p.y);S((mirror?-1.:1.)*size,size);
 M(-29,-3);C(-30,-12,-22,-17,-17,-12);
 C(-12,-8,13,-8,23,-12);C(35,-15,37,-4,30,3);
 C(26,9,16,15,-3,15);C(-19,15,-27,10,-29,-3);
 Z();paint(colorOfHand,3.8);rest();
}
void deskReturn(int t,bool second){
 const V ledge={451,606};
 const double returning=1-e(t,-2,9);
 double listen=e(t,6,12),ask=e(t,14,22),understand=e(t,19,25);
 double reach=e(t,24,34), pass=e(t,37,52),release=e(t,57,65);
 auto hop=[&](double a,double b,double h){
  double u=sat((t-a)/(b-a));
  return (t<a||t>b)?0:4*h*u*(1-u);
 };
 double push=e(t,38,64);
 double agree=e(t,60,67);
 double weight=6*arc(t,58,63);
 // A small push in follows the bird, then stops for his reaction.
 save();T(270,700-52*push);S(1+.30*push,1+.30*push);T(-270+56*push,-700+4*push);
 study(564+t);
 double getup=5*listen-6*understand;
 double shrug=4*arc(t,21,30)+3*e(t,55,61);
 double rise=e(t,34,43)-e(t,57,65);
 V h={290+11*reach+11*pass+2*release,487-getup+shrug-36*rise};
 drawHood(h.x,h.y,.67,76*rise);
 double yaw=1.-1.74*understand+1.6*e(t,25,30)-1.75*e(t,40,52);
 double blink=1-arc(t,7,11)-arc(t,22,26)-arc(t,53,57);
 double turn=-.02+.053*listen-.11*understand+.12*reach-.113*pass;
 Em expression=(t>=10&&t<24)?WAIT:FLAT;
 boy(h.x,h.y,.67,turn,expression,5*yaw,-2+6*listen+5*understand-3*pass,blink,0,yaw);
 desktop();
 V a={87,548};
 double lower=1.-ask;
 oval(83,711,60,10,0x834340,0,ink,.40);
 robot(a,.18*lower-.06*ask-.055*arc(t,57,65),t<15?2:t<63?0:1,lower);
 // The safe remains locked throughout.
 V rail=armIK({56,613},{36,676},34,30,18,light,3.8);palmHand(rail,12,light);
 casebox(0);
 pad(307,690,145,74);
 flatHeart(311,726,.61,1);
 V farArm={h.x-57,h.y+106},nearArm={h.x+57,h.y+106};
 V farHand={245-8*reach-15*pass,688+5*pass};
 farHand=armIK(farArm,farHand,46,40,28);palmHand(farHand,14.4);
 // The AI offers one empty hand again. The impact displaces the palm and its elbow.
 V aiHand=move({128,677},{187,650},ask);
 aiHand.y-=17*arc(t,14,22);aiHand.y+=weight;
 V aiWrist=armIK({118,613},aiHand+V{-20*ask,1},34,30,18,light,3.8);
 aiHand=aiWrist-V{-20*ask,1};
 if(t<15)palmHand(aiHand,13,light);
 else palmForBird(aiHand,.60+.42*ask,light,false);
 // His near hand slides below the sill, palm up. Contact changes only during hops.
 V carrier=move({374,704},{410,650},reach);
 carrier=move(carrier,{264,678},pass);
 carrier.y+=4*arc(t,35,39)+24*arc(t,37,52);
 carrier=move(carrier,{376,703},release);
 V elbow={378+39*reach-50*pass+16*release,650+13*reach+5*pass-15*release};
 V carrierWrist=armIK(nearArm,carrier+V{reach*(1-release)*15,0},46,40,28);
 carrier=carrierWrist-V{reach*(1-release)*15,0};
 double rotateHand=reach*(1-release);
 if(rotateHand<.12)palmHand(carrier,14.4);
 else palmForBird(carrier,.6+.49*rotateHand,peach,true);
 // Two feet stay on the sill, his palm, or the AI's palm. Neither bird nor hands slide.
 V bird={ledge.x+161*returning,ledge.y-90*returning-39*arc(t,-3,9)};
 V lift=carrier+V{0,-12}, set=aiHand+V{1,-12};
 double firstHop=e(t,29,35),secondHop=e(t,51,58);
 bird=move(bird,lift,firstHop);bird=move(bird,set,secondHop);
 bird.y-=hop(29,35,29)+hop(51,58,20);
 double flight=1-e(t,6,11)+.54*arc(t,29,35)+.55*arc(t,51,58);
 double landSquash=.32*e(t,35,37)*(1-e(t,39,41))+.28*e(t,58,60)*(1-e(t,62,64));
 double bounce=arc(t,9,14)+.46*arc(t,26,29)+.85*arc(t,35,40)+.5*arc(t,48,51)+.95*arc(t,58,63)+landSquash;
 double shade=sat(1-returning*1.6)*(1-firstHop);
 if(shade>.005)oval(451,608,39*shade,6,0x975351,0,ink,.45*shade);
 Look q{};
 q.dx=-4.5-1.6*e(t,17,20)+9.5*e(t,59,64)-3.4*e(t,64,69);
 q.dy=-1.9+6*e(t,17,20)-2.4*e(t,57,61);
 q.tilt=-.10+.17*arc(t,19,27)-.05*pass+.14*agree;
 q.open=.79*arc(t,10,17)+.36*arc(t,58,63);
 q.shut=max(arc(t,12,16),arc(t,61,65));
 q.low=.96*e(t,63,66);
 q.bob=3.2*arc(t,8,15)+6.8*agree;
 double bank=-.11*returning-.11*arc(t,29,35)-.09*arc(t,51,58);
 double phase=(t-10)*.82;
 if(t>=25)phase=(t-29)*1.03;
 if(t>=48)phase=(t-51)*.88;
 perch(.577,bird,q,bounce,flight,phase,bank);
 rest();
}
void endingPose(int t,bool second){
 if(t<15 || second)deskReturn(t,second);
 else supplier(t);
}
