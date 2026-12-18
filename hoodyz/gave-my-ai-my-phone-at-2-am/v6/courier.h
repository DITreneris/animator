// Final acting poses for the courier. Local (0,0) is the perch.
struct Look {
 double dx=0,dy=0, low=0,shut=0,wink=0,tilt=0, bob=0,open=0, arch=0;
};
void courierHead(Look q){
 save();T(0,-153+q.bob);R(q.tilt);T(0,153);
 // Keep the crest and neck proportions of the three messengers.
 face(0,0,0,.5);
 for(int side:{-1,1}){
  save();T(22*side,-204);
  double blink=max(q.shut,side==1?q.wink:0.);
  if(blink>.86){
    M(-12,1);C(-6,6,5,6,12,1);line(4.5);
    if(q.wink>.86 && side==1){M(-11,2);L(-4,1);L(10,-4);line(3.2);}
  }else{
    save(); S(1,1.-.91*blink);
    double top=-17.5+17*q.low;
    save();clipbox(-18,top,36,39);
    oval(0,0,13.7,15.4,0xfffcf4,3);
    oval(q.dx,q.dy+2*q.low,7.15,9.3,ink,0);
    oval(q.dx-2.2,q.dy+2*q.low-3,2.4,2.45,ivory,0);rest();
    if(q.low>.13){
      double d=14.85*sqrt(max(.02,1.-pow(top/17.5,2)));
      stripe(-d,top,d,top,3.8);
    }
    rest();
  }
  if(q.arch>.04){
   double base=-20.5-3*q.arch*(side<0);
   M(-8,base);C(-3,base-3*q.arch,4,base-3*q.arch,9,base+q.arch*.3);line(3,ink,q.arch);
  }
  rest();
 }
 double jaw=8*q.open;
 double crook=q.arch*3;
 M(-15,-175);C(-14,-190,13,-190,15,-175);C(11,-171,5,-162+jaw,1,-162+jaw);
 C(-3,-162+jaw,-12,-171,-15,-175);Z();paint(0xfaa335,3.5);
 if(jaw>.2){
   M(-13,-175);C(-8,-175+1.6*jaw,9,-175+1.45*jaw,13,-175);Z();paint(0x732f37,1.9);
 }
 M(-13,-175);C(-7,-174+crook*.5,8,-174,14,-175-crook);line(2.8);
 rest();
}
void legs(double squash,double fly){
 for(int s:{-1,1}){
  save();T(s*26,-3-2*fly);R(-s*fly*.43);
  V ankle={-2*s*squash,-42+13*squash};
  stroke2(ankle,{0,-1},4.4,0xe68c66,2.85);
  for(int j:{-1,0,1})stroke2({0,-6},{13.*j,4.-abs(j)*3},4.3,0xff9766,2.4);
  rest();
 }
}
void body(){
 M(-44,-171);C(-46,-141,-68,-130,-65,-82);C(-62,-42,-35,-25,-2,-25);C(44,-25,64,-51,65,-89);C(67,-124,43,-151,44,-171);Z();paint(0xb9cbe7,4.7);
 oval(0,-70,47,37,0xe0e7f5,0);
}
void perch(double scale,V feet,Look look,double dip,double flight,double ph,double bank=0){
 save();T(feet.x,feet.y);S(scale,scale);R(bank);
 legs(dip,flight);T(0,13*dip);body();
 flapwing(-1,flight,ph);flapwing(1,flight,ph);
 // Closed wing pocket: the spare pencils are already there in the wide return.
 save();T(54,-86);R(.11);rr(-15,-22,36,43,10,0x435781,3.2,0x243457);
 for(int i:{-1,0,1})stripe(-4+8*i,-18,-1+8*i,12,2.3,0xffbd37);
 rest();
 courierHead(look);rest();
}
// The coverts become the top and bottom edges of the exposed inner wing.
// Each feather has a different reach. A sewn strap holds five actual pencils.
void wingLining(double t){
 double u=e(t,29,35);
 double up=e(t,29,34)+.037*arc(t,34,38);
 double bounce=-.066*arc(t,33,37)+.024*arc(t,37,41);
 if(t<=29){flapwing(1,.64*e(t,24,30),.45);return;}
 // Rotate around the shoulder. The inner face comes into view as the wing turns.
 save();T(40,-113-14*u);R(.047*(1-u)+bounce);S(.55+.45*up,.45+.55*u);
 M(-6,-3);C(13,-46,50,-62,86,-57);
 C(103,-55,114,-49,131,-51);C(144,-53,147,-35,129,-26);
 C(149,-28,151,-11,134,-1);C(152,6,146,21,128,26);
 C(143,37,132,48,114,49);C(121,63,105,73,86,66);
 C(72,79,49,73,36,65);C(20,73,5,55,0,42);
 C(-9,33,-14,14,-6,-3);Z();paint(0x8195c0,4.45);
 M(3,6);C(16,-23,48,-46,85,-43);C(99,-42,109,-36,116,-32);
 C(131,-21,122,22,108,38);C(86,65,21,63,8,35);
 Z();paint(0x435781,3.3,0x243457);
 for(int j:{0,1,2}){M(116-j*3,-23+j*25);L(130-j*1.6,-26+j*26);line(3.4,0x273b64);}
 for(int i=0;i<5;i++){
   double side=i-2.;
   double d=side*.035;
   double y=-43+2.55*side*side+.7*side;
   double lift=3.0*arc(t,32+i*.57,36+i*.57);
   V tip={24+20*double(i)+2*side,y-lift};
   pencil(tip,pi/2+d,92-2*abs(side),7.65);
 }
 // Band wraps around every shaft.
 M(7,5);C(27,10,75,12,115,3);L(114,20);C(72,28,27,26,9,22);Z();paint(0x693945,2.55);
 M(12,10);C(34,15,78,16,112,8);line(1.7,0xb36a59);
 for(int i:{0,1,2,3}){
   double x=35.1+19.5*i, y=7-(i>1?i-1:0);
   stripe(x,y+3,x,y+17,2.5,0x371f30);
 }
 for(int i:{0,1})oval(11+100*i,14-2*i,2.25,2.25,0xffd675,1.15);
 if(t<34){
   save();S(1.09-.95*e(t,30,34),1);
   M(-4,-6);C(17,-61,124,-81,136,-45);
   C(153,-21,143,23,125,46);C(87,86,10,81,-6,32);Z();paint(0x697ca4,4);
   M(64,-48);C(92,-18,85,32,62,54);M(91,-49);C(121,-17,103,32,86,53);line(6,0x2d3b64);
   rest();
 }
 rest();
}
void supplier(int t){
 double w=e(t,24,34);
 double scale=1.95-.29*w, x=267-84*w, y=735-8*w;
 save();T(270,724);S(1.36-.18*w,1.36-.18*w);T(-270,-675);backdrop(false,100-52*w);rest();
 oval(x,y+3,72*scale,12*scale,0x713b40,0,ink,.31);
 save();T(x,y);S(scale,scale);
 double dip=.15*arc(t,17,22)+.73*arc(t,21,29)+.26*arc(t,33,38);
 legs(dip,0);T(0,13*dip);
 body();flapwing(-1,0,0);
 wingLining(t);
 Look q{};
 q.dx=-5.4+9.9*e(t,18,20)-5.9*e(t,22,26)+4*arc(t,33,40);
 q.dy=-1.9+3*e(t,20,24)+2.5*arc(t,32,39);
 q.tilt=-.123+.205*e(t,18,21)-.17*e(t,23,30)+.044*e(t,37,43);
 q.shut=arc(t,23,27);
 q.bob=2*sin(.33*t)-5.4*arc(t,28,36)+3.6*arc(t,41,46);
 q.low=.36*e(t,26,33);
 q.open=.77*arc(t,15,21)+.36*arc(t,34,40);
 q.arch=e(t,26,33);
 q.wink=e(t,40,43)-e(t,47,50);
 courierHead(q);
 rest();
}
