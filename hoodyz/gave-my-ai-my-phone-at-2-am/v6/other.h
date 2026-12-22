#include "v7hands.h"
// The last stroke is always linked to the pencil tip.
void writeNote(int f){
 grad(258,813,0x985456,0xe3a069);
 for(int j:{0,1,2}){stripe(0,218+j*275,540,218+j*275,4,0x884a47);stripe(0,222+j*275,540,222+j*275,3,0xf4af7c);}
 save();T(260,524); R(-.075);
 oval(9,136,224,77,0x793f3d,0,ink,.5);pad(0,-173,437,336);
 // faint writing guides
 for(int i:{-66,31,128})stripe(-197,i,197,i,2,0xf0c86c);
 label("u up",-43,10,224,117,ink,"Caveat",1.3);
 double w=e(f,94,110);
 vector<V> pt;
 auto curve=[&](V a,V b,V c,V d,int n){
   for(int i=0;i<n;++i){
    double t=double(i)/n,u=1-t;
    pt.push_back(a*(u*u*u)+b*(3*u*u*t)+c*(3*u*t*t)+d*(t*t*t));
   }
 };
 curve({86,-42},{88,-74},{142,-70},{138,-40},42);
 curve({138,-40},{137,-11},{102,-21},{104,10},30);
 pt.push_back({104,10});
 V tip=pt[0];
 M(tip.x,tip.y);
 for(int i=1;i<(int)pt.size();i++){
   double u=sat(w*(pt.size()-1)-(i-1));
   tip=move(pt[i-1],pt[i],u);L(tip.x,tip.y);if(u<1)break;
 }
 line(13.5);
 double ease=e(f,110,114);tip=move(tip,{102,40},ease);
 if(f>=114)oval(102,40,9,10,ink,0);
 tip=tip+V{-42*e(f,V7?117:115,122),-40*e(f,V7?117:115,122)};
 double a=2.24+.07*cos(f*.52);
 if(V7){
   // v7: his writing hand is the library's H11 (bold): the PNG's pencil tip sits on the ink, its pencil along
   // the v6 pencil's angle and length (368); the sleeve runs to the PNG's cuff. The cut-off second hand at the
   // pad's right edge is gone (it was a skin blob at the frame edge).
   const V pngTip{6,262}; const double s=.93*368/558.8;   // hand 7 % smaller (outside audit)
   const bool flip=true;   // mirrored: the hand rises from below with the thumb up on the pencil (anatomy rule)
   const double rot=flip?a+2.704:a+.438;
   // After the "?" the hand drops away so the whole "u up?" shows.
   // "?" dot (outside audit): the hand lifts clearly on its way to the dot (110-114), presses at 114,
   // holds two frames (115-116), then drops away relaxing the wrist (117-121).
   const double lift=arc(f,109,114), press=arc(f,113.5,115.5), drop=e(f,117,121);
   V t2=tip+V{0,-14*lift}+V{38,150}*drop;
   const double rot2=rot+.06*arc(f,100,108)+.10*drop, s2=s*(1+.05*lift-.02*press);
   // The sleeve continues the PNG cuff's own axis in the cuff's colour: no glued-on wrist, no seam.
   V c0=handMap({494,203},pngTip,t2,rot2,s2,flip), c1=handMap({270,190},pngTip,t2,rot2,s2,flip);
   tubeArm(c0,unit(c0-c1),128*s2,0x1c2c49,8);
   drawHand("hoody_H11_bold.png",pngTip,t2,rot2,s2,flip);
   rest();return;
 }
 V grip=tip+polar(a,148),wrist=grip+V{-25,38};
 armIK({-265,457},wrist,180,165,62,blue,8);
 palmHand(wrist,71,peach,7,a);
 pencil(tip,a,368,4.6);
 pinchHand(grip+V{-10,-6},42,peach,6,a);
 palmHand({233,79},60,peach,6,-.2);
 rest();
}
void roomLamp(double x,double y){
 save();T(x,y);
 rr(-14,28,28,168,12,0xd97544,4);
 oval(0,169,66,14,0xb45642,4.5);
 stripe(41,32,41,95,3.8,0x844343);oval(41,97,5,7,0xf79c38,2.7);
 polygon({-45,-48,45,-48,84,38,-84,38},0xfff1a0,4.5,0x82333e);
 stripe(-79,29,79,29,4,0xffcb71);rest();
}
void girlhead(int f,double x,double y,double size){
 save();T(x,y);S(size,size);R(-.12+.09*e(f,165,190)+.052*e(f,193,201)+.085*e(f,208,215)-.16*e(f,222,230));
 color hair=0x5c2c2d;
 // bob, head band and face
 M(-107,-52);C(-108,-133,-44,-164,-4,-153);C(88,-156,112,-100,109,-50);
 C(112,62,162,100,182,117);C(157,157,122,158,66,138);L(24,93);L(-56,100);
 C(-101,142,-162,124,-172,94);C(-120,74,-109,6,-107,-52);Z();paint(hair,6);
 for(int i:{-1,1})oval(99*i,7,18,22,skin2,5);
 rr(-97,-143,194,238,85,skin2,6);
 M(-105,10);C(-183,-71,-89,-186,-13,-164);C(67,-192,145,-93,116,2);
 C(100,-12,75,-12,59,-91);C(33,-41,-68,-59,-105,10);Z();paint(hair,6.1);
 // sleeping mask pulled up
 save();T(-1,-130);R(.03);
 M(-96,5);C(-105,-36,-78,-45,-52,-42);L(52,-42);C(79,-45,104,-32,96,7);C(88,52,29,41,17,28);C(7,18,-6,16,-14,27);C(-27,43,-88,54,-96,5);Z();paint(0x60cbc9,5.5);
 for(int i:{-1,1}){M(i*49-21,-4);C(i*49-14,13,i*49+12,13,i*49+21,-4);line(5);stripe(i*59,6,i*63,14,3);stripe(i*47,8,i*47,17,3);}
 rest();
 // Her eyes find the second robot before she gives up the pencil.
 double t=f-204;
 double hello=e(f,180,193), surprise=e(t,4,8), tired=e(t,15,20);
 double blink=1-arc(f,181,185)-arc(t,15,19);
 double read=e(f,165,179)-e(f,189,200);
 double gaze=-7+8*read+11*e(f,187,201)+8*surprise-19*e(t,19,25);
 double v=8-5*surprise+3*tired;
 double smile=hello*(1-e(t,4,9));
 Em feeling=f<184||t>=17?FLAT:t>=7?OH:WAIT;
 if(feeling==OH){gaze=13; v=10;}
 if(t>=17){T(7*gaze/12,0);}
 eyePair(gaze,v,blink,feeling,true);
 if(smile>.03)for(int j:{-1,1})oval(j*60,36,14*smile,7*smile,0xef976e,0);
 if(feeling==OH)oval(6,57,9.5,8,0x6a2b3a,4.6);
 else{
   double mouth=smile*9-5*(1-hello);
   M(-14,57);C(-5,57+mouth,10,57+mouth,18,57-smile*4);line(6);
 }
 rest();
}
void reaction(int f,int heartF=-1){
 int hf=heartF<0?f:heartF;
 // tight camera on Hoody at his desk
 study(f,true);
 
 double confidence=e(f,285,294);
 double dn=e(f,294,306);
 double snap=e(f,383,387);
 double turn=e(f,383,389);
 double exhale=e(f,396,406);
 V h={261+5*dn+7*turn,436+13*dn-19*snap+3*exhale};
 double hs=1.09;
 drawHood(h.x-7*turn,h.y+6*exhale,hs);
 double tilt=.045-.079*confidence+.086*dn-.07*snap;
 Em em=f>=396?FLAT:f>=384?OH:f>=286?GLEE:WAIT;
 // Clean expression swap after twelve frames. No one-frame squint.
 double blink=1-arc(f,291,295);
 double eyeX=f>=396?3:f>=384?14:9-8*dn, eyeY=f>=396?-3:f>=384?-5:-5+15*dn;
 if(V7){
   // micro-acting (outside audit): eyes follow the pencil tip, two extra blinks, a glance at MY AI's open
   // palm when it slides in, then back to the heart before the 384 reaction.
   double look=e(f,366,369)*(1-e(f,377,381));
   // outside audit: eyes on the pencil tip while he draws, a glance at the window (the birds), then MY AI's palm
   double draw2=e(hf,349,361)*(1-e(hf,361,363));
   double win=arc(f,361.5,366.5);
   eyeX=mix(eyeX+3*sin(f*.21)*(f<384?1:0),-6+12*e(hf,349,361),draw2); eyeY=mix(eyeY,9,draw2);
   eyeX=mix(eyeX,17,win); eyeY=mix(eyeY,-7,win);
   eyeX=mix(eyeX,-13,look); eyeY=mix(eyeY,7,look);
   blink*=(1-arc(f,303,306))*(1-arc(f,372,375));
 }
 boy(h.x,h.y,hs,tilt,em,eyeX,eyeY,blink,f>=384&&f<396?.65:0,turn);
 desktop();
 pad(293,664,252,131);
 double first=e(hf,297,321); double second=e(hf,349,376);
 double perc=.5*first+.5*second;
 V tip;
 flatHeart(295,721,1.32,perc,&tip);
 if(hf<297){tip.x-=63*(1-e(hf,283,297));tip.y-=35*(1-e(hf,283,297));}
 if(hf>376) {
  tip.x-=94*e(hf,376,392);
  tip.y-=51*e(hf,376,395);
 }
 double angle=-2.19+.13*sin(perc*pi*2)-.59*arc(perc,.09,.75);
 V grip=tip+polar(angle,80);
 V leftJ=move({97,651},{144,702},e(hf,298,358));
 leftJ=move(leftJ,{94,680},e(hf,377,392));
 if(V7){
   // v7 (pose to pose, outside audit): his torso, arms, hands and the pad are one Gemini drawing per key
   // (v7layers/make_plate.py). Nothing tracks the pencil: K2 he starts the heart (first close-up), K1 he is at
   // its bottom with the left half drawn, K3 the heart is done and the pencil lifts (from 380, before the OH).
   // The film's line is drawn on the plate's pad; the writing hand is laid again on top of the line.
   V off{0,0};   // pinned to the desk and pad like the film's own pad; his head still bobs above the collar
   auto layer=[&](const std::string& n){ save();T(off.x,280+off.y);S(.5,.5);
     cairo_set_source_surface(g,v7layer(n),0,0);cairo_pattern_set_filter(cairo_get_source(g),2);cairo_paint(g);rest(); };
   const char* k=f<330?"k2":f<380?"k1":"k3";
   layer(std::string("plate_")+k+".png");
   if(k[1]=='2'){
     // K2: he starts at his pencil tip: a short stroke of the heart's left lobe ending exactly at the tip
     double l=.06*e(f,283,306);
     double a0=.205*2*pi; V e0={295-1.32*2.85*16*pow(sin(a0),3),721-1.32*.78*2.85*(13*cos(a0)-5*cos(2*a0)-2*cos(3*a0)-cos(4*a0))};
     V tipG=V{244,700}+off;   // K2's pencil tip
     if(l>.002){ save();T(295+off.x+tipG.x-e0.x-off.x,721+off.y+tipG.y-e0.y-off.y);S(1.32,1.32*.78);
       for(int i=0;i<=40;i++){ double a=(.205-l+l*i/40.)*2*pi;
         V p={-2.85*16*pow(sin(a),3),-2.85*(13*cos(a)-5*cos(2*a)-2*cos(3*a)-cos(4*a))};
         if(i)L(p.x,p.y);else M(p.x,p.y);}
       line(5.5,0xbe2c46);rest(); }
   }
   else { V t2; flatHeart(295+off.x,721+off.y,1.32,k[1]=='1'?.5:1.,&t2); }
   { save();T(h.x-7*turn,h.y+6*exhale);S(hs,hs);   // the film's own collar and drawstrings, as in the wide shots
     rr(-76,88,152,71,33,0x090f21,6);{double sl=k[1]=='3'?178:208;stripe(-19,145,-21,sl,8.5,0xf6f6ff);stripe(17,145,19,sl,8.5,0xf6f6ff);}rest(); }   // K3: his hand is up at the strings
   layer(std::string("hand_")+k+".png");
   // his head again on top: the plate now carries his whole shoulders and collar, no flat cut under the chin
   boy(h.x,h.y,hs,tilt,em,eyeX,eyeY,blink,f>=384&&f<396?.65:0,turn);
 }else{
 arm({164,611},leftJ,grip,43,blue,5.8);
 armIK({369,611},{421,725},72,64,44,blue,5.8);
 palmHand({421,725},25,peach,5.3);
 pencil(tip,angle,164,5.1);pinchHand(grip,25,peach,5.3,angle);
 }
 // MY AI already knows the outcome. Settle before Hoody's eyes lift at 384.
 if(f>=361){
  double reach=e(f,361,379);
  V a={-47+113*reach+4*arc(f,375,381),758-14*reach-8*arc(f,361,379)};
  if(V7)a.x-=22;   // a little air between MY AI's palm and his sleeve
  arm({-94,712},{-31,774},a+V{-18,4},29,light,5.1);
  if(V7){   // v7: library R3, MY AI's open palm up, forearm on the film arm's last segment
    V w=a+V{-18,4}; V d=V{-31,774}-w; double phi=atan2(d.y,d.x);
    drawHand("myai_R3_bold.png",{150,150},w,phi-2.69-(.26*(1-reach)-.05),.3);
  }
  else waitingHand(a,1.58,0,.26*(1-reach)-.05);
 }
}
