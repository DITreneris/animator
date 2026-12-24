#include "sill.h"
#include <string>
extern "C" {
struct TE{double xb,yb,w,h,xa,ya;};
void cairo_select_font_face(CA*, const char*,int,int);
void cairo_set_font_size(CA*,double);
void cairo_text_path(CA*, const char*);
void cairo_text_extents(CA*,const char*,TE*);
void cairo_set_antialias(CA*,int);
void cairo_show_text(CA*,const char*);
}
const color blue=0x182544,deep=0x0a1022,brown=0x402216,peach=0xffdfc1,light=0xfffffd,cy=0x44caff, yellow=0xffcf1b, paper=0xffe583, rubber=0xe6585b,skin2=0xd38c62;
const char* heavy="Open Sans Extrabold";
double e(double t,double a,double b){return smooth((t-a)/(b-a));}
double mv(double f,double a,double b,double x,double y){return mix(x,y,e(f,a,b));}
double arc(double f,double a,double b){return sin(pi*sat((f-a)/(b-a)));}
// v7: her AI and its safe sit 6 % of the frame further left on her table.
static const double V7RX=V7?-32.:0.;
struct V{
 double x,y;
 V operator+(V b) const {return {x+b.x,y+b.y};}
 V operator-(V b) const {return {x-b.x,y-b.y};}
 V operator*(double r) const {return {x*r,y*r};}
};
V polar(double a,double r){return {r*cos(a),r*sin(a)};}
V move(V p,V q,double d){return p+(q-p)*d;}
double vlen(V a){return sqrt(a.x*a.x+a.y*a.y);}
V unit(V a){double n=vlen(a);return n<1e-6?V{1,0}:V{a.x/n,a.y/n};}
V perp(V a){return {-a.y,a.x};}
void clipbox(double x,double y,double w,double h){cairo_rectangle(g,x,y,w,h);cairo_clip(g);}
void label(const char* txt,double x,double y,double w,double h,color c=ink,const char* family=heavy,double edge=0){
 save();T(x,y);cairo_select_font_face(g,family,0,1);cairo_set_font_size(g,70);
 TE a;cairo_text_extents(g,txt,&a);S(w/a.w,h/a.h);M(-a.xb-a.w/2,-a.yb-a.h/2);cairo_text_path(g,txt);paint(c,edge,c);rest();
}
void stripe(double x,double y,double X,double Y,double w,color c=ink){M(x,y);L(X,Y);line(w,c);}
void stroke2(V a,V b,double w,color c,double o){
 stripe(a.x,a.y,b.x,b.y,w+o*2,ink);stripe(a.x,a.y,b.x,b.y,w,c);
}
void capsule(V a,V b,double wa,double wb,color c,double edge=ink,double out=0){
 V d=unit(b-a),n=perp(d);
 double A=wa*.5+out,B=wb*.5+out;
 polygon({a.x+n.x*A,a.y+n.y*A,b.x+n.x*B,b.y+n.y*B,
          b.x-n.x*B,b.y-n.y*B,a.x-n.x*A,a.y-n.y*A},c,0);
 M(a.x+n.x*A,a.y+n.y*A);L(b.x+n.x*B,b.y+n.y*B);L(b.x-n.x*B,b.y-n.y*B);L(a.x-n.x*A,a.y-n.y*A);Z();line(max(1.2,out*.72),edge,out>0?1:0);
}
void palmHand(V p,double r,color c=peach,double b=3.5,double slope=0,bool mirror=false){
 save();T(p.x,p.y);R(slope);S(mirror?-1:1,1);S(r/14.,r/14.);
 M(-15,-4);C(-15,-12,-9,-17,-4,-14);
 C(0,-11,5,-12,10,-14);C(18,-16,21,-9,18,-2);
 C(16,7,8,13,-2,13);C(-11,13,-17,5,-15,-4);Z();paint(c,b);
 rest();
}
void pinchHand(V p,double r,color c=peach,double b=3.5,double slope=0,bool mirror=false){
 save();T(p.x,p.y);R(slope);S(mirror?-1:1,1);S(r/18.,r/18.);
 M(-18,5);C(-18,-9,-8,-16,0,-12);C(7,-9,5,-2,0,1);
 C(8,-7,20,-8,24,-2);C(17,0,10,3,4,7);
 C(1,14,-10,15,-16,10);C(-18,9,-18,7,-18,5);Z();paint(c,b);
 rest();
}
// A cupped mitten. The palm is attached to the forearm at the heel.
// In the close-up the same drawing is scaled about the contact point.
void waitingHand(V p,double size,double close=0,double slope=0) {
 save();T(p.x,p.y);S(size,size);R(slope);
 double curl=close;
 M(-18,-1);
 C(-20,-8,-16,-15,-11,-13);
 C(-7,-12,-8,-5,-3,-5);
 C(5,-5,9,-7-8*curl,14-6*curl,-10-5*curl);
 C(22-5*curl,-14-3*curl,25-4*curl,-6-4*curl,20-3*curl,1);
 C(16,10,9,13,0,13);C(-10,13,-17,9,-18,-1);Z();
 paint(light,3.8);
 rest();
}
void arm(V a,V j,V p,double w,color c=blue,double o=3.6){
 capsule(a,j,w+3,w,c,ink,o);
 capsule(j,p,w,max(w*.68,w-7),c,ink,o);
 if(vlen(a-j)>2 && vlen(p-j)>2){
  V d1=unit(a-j),d2=unit(p-j);
  double bend=acos(sat((d1.x*d2.x+d1.y*d2.y+1)/2)*2-1);
  if(bend>.26){
   V n=unit(perp(unit(p-a)));
   stripe(j.x-n.x*w*.18,j.y-n.y*w*.18,j.x+n.x*w*.18,j.y+n.y*w*.18,max(1.5,w*.08),ink);
  }
 }
}
V ik2(V a,V p,double upper,double lower){
 V d=p-a;double dist=vlen(d);
 if(dist>upper+lower-.1){p=a+unit(d)*(upper+lower-.1);d=p-a;dist=vlen(d);}
 dist=max(.1,dist);
 double along=(upper*upper-lower*lower+dist*dist)/(2*dist);
 double h=sqrt(max(0.,upper*upper-along*along));
 V u=unit(d),n=perp(u);
 V j1=a+u*along+n*h,j2=a+u*along-n*h;
 return j1.y>j2.y?j1:j2;
}
V reachPoint(V shoulder,V palm,double upper,double lower){
 V d=palm-shoulder;double dist=vlen(d),limit=upper+lower-.1;
 return dist>limit?shoulder+unit(d)*limit:palm;
}
// v7: a sleeve as one soft tube: round shoulder, round elbow, narrower toward the wrist, one outline.
void armSoft(V a,V j,V p,double w0,double w1,color c,double o){
 M(a.x,a.y);L(j.x,j.y);line(w0+2*o,ink);
 M(j.x,j.y);L(p.x,p.y);line(w1+2*o,ink);
 M(a.x,a.y);L(j.x,j.y);line(w0,c);
 M(j.x,j.y);L(p.x,p.y);line(w1,c);
}
V armIK(V shoulder,V palm,double upper,double lower,double w,color c=blue,double o=3.6){
 V target=reachPoint(shoulder,palm,upper,lower);
 arm(shoulder,ik2(shoulder,target,upper,lower),target,w,c,o);
 return target;
}
inline bool coverNoTitle=false;   // the cover draws its own bar once, unzoomed
void titlebar(){
 if(coverNoTitle)return;
 rr(20,110,500,71,20,light,4);rr(30,127,99,37,18,0x1c2442,1.5);
 M(36,156);L(36,144);C(36,128,56,128,56,144);L(56,156);Z();paint(light,0);oval(47,144,6.2,6.2,peach,0);
 label("HOODYZ",91,146,59,12,light,heavy,1);
 label("ME + MY AI",230,146,178,24,blue,heavy,1.6);
 rr(344,122,165,47,23,yellow,3.8);label("2 AM",426,146,87,21,ink,heavy,1.8);
}
void bubble(double x,double y,double w,double h,double px,double py,double sp){
 rr(x,y,w,h,20,light,4);
 double p=x+sp*w;
 M(p-10,y+h-1);L(px,py);L(p+11,y+h-1);paint(light,3.7);
 box(p-9,y+h-5,18,8,light);
}
void miniHeart(double x,double y,double scale,color c,double border=1){
 save();T(x,y);S(scale,scale);M(0,20);C(-6,13,-24,3,-22,-9);C(-20,-23,-5,-21,0,-12);
 C(8,-23,23,-22,23,-8);C(23,3,7,13,0,20);Z();paint(c,border);rest();
}
void pencil(V tip,double angle,double len,double w=4.8,double wear=0,bool fixedWidth=false){
 save();T(tip.x,tip.y);R(angle);S(len/100,len/100);
 double ww=fixedWidth?w*100/max(1.,len):w;
 color barrel=wear>.86?0xe69331:wear>.49?0xf7a833:0xffbd37;
 polygon({0,0,16,-ww,91,-ww,91,ww,16,ww},barrel,2.1);
 polygon({0,0,16,-ww,16,ww},0xffe6be,1.7);
 polygon({0,0,6,-ww*.45,6,ww*.45},0xb62b3e,1);
 box(18,-ww*.64,66,ww*.43,0xffed85);
 if(wear>.02){
  double chip=70+12*(1-wear);
  M(chip,-ww);L(chip+4,-ww*.25);L(chip-1,ww*.2);L(chip+5,ww);L(91,ww);L(91,-ww);Z();paint(barrel,0);
  stripe(26,ww*.58,38,ww*.2,1.7,0xc96a2c);
 }
 rr(87,-ww,13,2*ww,1.8,wear>.82?0xe98580:0xff6d73,1.9);box(83,-ww-0.1,7,2*ww+.2,0xd3e0ee,1.6);
 rest();
}
void pad(double x,double y,double w,double h){
 save();T(x,y);rr(-w*.5,y*0+10,w,h,4,0xbd6548,3);
 rr(-w*.5,5,w,h,4,0xf5bd4a,3.3);rr(-w*.5,0,w,h,4,paper,3.4);
 box(-w*.5+2,2,w-4,h*.12,0xffd25c);
 stripe(-w*.4,h*.14,w*.4,h*.14,max(1.3,w*.008),0xe2a648);
 rest();
}
void memo(double x,double y,double w,double r,bool words){
 save();T(x,y);R(r);S(w/100.,w/100.);
 M(-50,-32);L(50,-32);L(50,17);L(36,32);L(-50,32);Z();paint(paper,2.7);
 polygon({36,32,36,17,50,17},0xf6b844,2.1);
 if(words)label("u up?",-2,-1,76,33,ink,"Caveat",1.3);
 rest();
}
void drawHood(double x,double y,double scale,double longer=0){
 save();T(x,y);S(scale,scale);
 M(-96,148);C(-96,104,-55,94,0,94);C(56,94,100,111,100,148);L(108,271+longer);
 C(104,335+longer,-102,335+longer,-108,271+longer);Z();paint(blue,6.6);
 rr(-76,88,152,71,33,0x090f21,6);
 stripe(-19,145,-22,208,8.5,0xf6f6ff);stripe(17,145,20,208,8.5,0xf6f6ff);
 rest();
}
enum Em { ANX, WAIT, GLEE, OH, FLAT, INTENT, SHY };
void eyePair(double dx,double dy,double open,Em em,bool girl=false,double yaw=0){
 for(int s:{-1,1}){
  save();T(s*42,0);
  if(em==OH){
   oval(0,0,30,34,light,5.6);oval(dx,dy,10,12,ink,0);
  }else if(open<.15){
   M(-19,0);C(-13,10,12,10,18,0);line(7.5);
  }else{
   save(); T(dx,dy);S(1,open);
   if(em==FLAT){
    save();clipbox(-27-5*yaw,-13,54+5*yaw,45);
    if(yaw>.1)oval(-5.4*yaw,0,23,25.3,light,3.4);
   }
   oval(0,0,22.5,26,deep,0);
   oval(6+3*yaw, -9,7,7,light,0);
   if(em==FLAT){rest(); stripe(-25-5*yaw,-14,25,-14,6.6);}
   if(girl){M(s*16,-12);L(s*29,-20);line(5);M(s*16,-6);L(s*30,-10);line(4);}
   rest();
  }
  save();S(s,1);
  if(em==ANX){M(-22,-50);C(-10,-49,7,-46,20,-36);line(7);}
  else if(em==OH){M(-23,-49);C(-8,-67,12,-61,30,-46);line(7.5);}
  else if(em==FLAT){stripe(-21,-37,25,-37,6.5);}
  else if(em==GLEE && s==1){M(-23,-53);C(-10,-72,13,-65,22,-54);line(7);}
  else if(em==INTENT){M(-24,-34);L(20,-47);line(6.6);}
  else {M(-20,-39);C(-11,-54,9,-54,21,-40);line(7);}
  rest();rest();
 }
}
void boy(double x,double y,double sc,double tilt,Em em,double dx=0,double dy=0,double blink=1,double lip=0,double yaw=0){
 save();T(x,y);S(sc,sc);R(tilt);
 for(int i:{-1,1})oval(i*106,9,18,24,peach,6);
 rr(-101,-142,202,238,79,peach,7.3);
 // round brown hair with an open, scalloped fringe
 save();T(5*yaw,0);
 M(-139,-35); C(-156,-60,-140,-102,-113,-112);C(-110,-147,-91,-167,-54,-170);
 C(-32,-193,2,-204,40,-184);C(57,-185,64,-176,71,-169);
 C(100,-163,119,-141,117,-107);C(148,-92,153,-63,140,-37);
 C(162,14,92,37,86,-7); C(85,-23,70,-29,66,-42);
 C(49,-43,43,-55,36,-63);C(22,-60,7,-61,-5,-73);
 C(-18,-54,-32,-53,-44,-57);C(-46,-38,-59,-31,-76,-24);
 C(-78,6,-96,19,-115,16);C(-144,14,-154,-10,-139,-35);Z();paint(brown,7.3);
 rest();
 T(13*yaw,-1.5*yaw);S(1-.055*yaw,1);
 eyePair(dx,dy,blink,em,false,yaw);
 if(em==OH || lip>.1)oval(0,61,17,8+lip*6,0x802337,5);
 else if(em==ANX){M(-18,64);C(-12,55,12,55,18,64);line(6.5);}
 else if(em==FLAT)stripe(-16,59,16,59,6.6);
 else if(em==GLEE || em==SHY){
   if(em==GLEE){for(int s:{-1,1})oval(s*61,36,16,8,0xf69f90,0);}
   M(-19,54);C(-6,63,14,63,25,48);line(6.3);
 }else oval(0,59,8,5.2,deep,0);
 rest();
}
void robot(V p,double tilt,int eyes,double lookDown=0,bool talk=false,double breathe=0){
 save();T(p.x,p.y);
 // base
 for(int s:{-1,1})rr(19*s-10,105,20,55,9,light,4.4);
 rr(-36,46,72,76,22,light,4.5);oval(3,83,15.8,16,0xd4e1f4,3);
 // head
 R(tilt);T(0,breathe);
 stripe(-9,-47,-9,-78,5,ink);oval(-9,-79,talk?12:9,talk?12:9,talk?yellow:eyes==3?0x7d8aa0:cy,4.5);
 oval(-56,0,13,20,0xaabdd0,4);oval(56,0,12,20,0xb6c5dc,4);
 rr(-59,-51,118,101,40,light,4.5);
 T(-4*lookDown,11*lookDown);
 rr(-36,-30,99,56,27,deep,3.5);
 T(-6*lookDown,9*lookDown);
 for(double h:{-7.,33.}){
  if(eyes==0)oval(h,0,6.2,11.3,cy,0);
  if(eyes==1){M(h-10,2);C(h-8,-10,h+7,-10,h+10,2);line(5.5,cy);}
  if(eyes==2)stripe(h-7,1,h+7,1,5,cy);
  // v7: asleep, closed lids curving down, screen dimmed
  if(eyes==3){M(h-9,-1);C(h-6,7,h+6,7,h+9,-1);line(4.5,0x3f7fa8);}
 }
 rest();
}
void phoneSmall(V p,double a,double scale=1){
 save();T(p.x,p.y);R(a);S(scale,scale);rr(-22,-42,44,84,8,0x7584b8,3.6);rr(-19,-39,38,78,6,0x324279,2.2);oval(-10,-29,4,4,deep,1.3);miniHeart(0,3,.44,0xea4556,1.4);rest();
}
void phoneGrip(V p,double a,double scale,color skin=peach,bool mirror=false){
 save();T(p.x,p.y);R(a);S(mirror?-scale:scale,scale);
 M(-28,27);C(-34,11,-29,-18,-18,-33);C(-8,-43,10,-44,20,-34);
 C(27,-24,26,6,18,29);C(8,39,-18,40,-28,27);Z();paint(skin,3.4);
 for(double y:{-23.,-5.,13.})rr(14,y,17,10,5,skin,2.1);
 M(-25,-5);C(-15,-2,-8,7,-4,18);line(6,skin);
 rest();
}
