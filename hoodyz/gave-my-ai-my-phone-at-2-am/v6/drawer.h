// Shot 12. A flat overhead view across the same rails and desk.
// Frame numbers refer to the full 30 fps master.
void slot(double x, double y, double w, double h, double r) {
 rr(x,y,w,h,r,0x151b34,4);
 stripe(x+r,y+h+3,x+w-r,y+h+3,2,0x697ca4);
}
// Show the phone's navy case. Use the same heart, rim and single lens as in the wide.
void confiscatedPhone(){
 slot(116,298,308,162,28);
 phoneSmall({270,381},pi/2,3.55);
}
// The discarded pencils have splintered shoulders, ragged erasers and the same gauge.
void shortPencil(double x,double y,double len,double angle=0,double zoom=1,double wear=0) {
 pencil({x,y},angle,len*zoom,15*zoom,wear,true);
}
void screwhead(double x, double y, double phi) {
 save();T(x,y);R(phi);oval(0,0,6.6,6.6,0x687ca4,2.7);
 stripe(-3.2,0,3.2,0,2.8,ink);rest();
}
void tray(){
 // The frame, front lock plate and the two tracks for the sliding cover.
 rr(39,273,475,512,24,0x7d423f,0);
 rr(35,263,470,506,22,0x485680,6.3);
 rr(55,663,430,89,13,0x6074a4,4.2);
 rr(204,712,132,42,9,0xd2dcf1,4.6);
 oval(270,733,7,7,ink,0);stripe(270,734,270,742,5.6);
 for(int j:{221,319})screwhead(j,733,.6*(j%3));
 rr(35,252,470,458,16,0x7187b5,6.4);
 rr(52,270,436,421,10,0x415270,4.8);
 rr(61,277,418,408,8,0x546986,3.6);
 for(int k: {261,701})stripe(50,k,490,k,4,0x202542);
 for(int x: {76,464})for(int y:{295,666})screwhead(x,y,x*.05+y*.07);
 confiscatedPhone();
 for(int i=0;i<4;i++){
    double yy=492+49*i;
    slot(94,yy-20,352,40,16);
    if(i<3){
       const double len[]={86.,168.,244.}, used[]={1.,.72,.44};
       const double tail[]={428.,434.,430.}, skew[]={.039,-.021,.014};
       shortPencil(tail[i]-len[i],yy-.5*len[i]*skew[i],len[i],skew[i],1,used[i]);
    }
 }
}
void lid(double x, double latch,double squash=0){
 save();T(x,0);
 rr(36,261,477,461,15,0x36466e,5.8);
 rr(30,249,480,459,15,0x97aada,6);
 rr(47,266,446,423,9,0x8ba1cf,4.1,0x465882);
 stripe(59,274,480,274,4.2,0xc3d1ef);
 stripe(59,681,480,681,4.2,0x7087b9);
 for(int j:{65,475})for(int k:{288,665})screwhead(j,k,.65);
 // The contact ridge is attached to the cover.
 rr(431,298,38,92,10,0x5c709c,4);
 for(double yy:{315.,331.,347.,363.})stripe(441,yy,458,yy,4.4,0xb7c7e9);
 // A sprung clasp seated in the cover.
 double bow=27*(1-latch);
 save();T(270,484);S(1+.035*squash,1-.065*squash);
 
 auto hoop=[&](double w,color c){
  M(-47,4);L(-47,-38-bow);C(-47,-103-bow,47,-103-bow,47,-38-bow);L(47,-20-bow*1.93);line(w,c);
 };
 hoop(33,ink);hoop(22,0xe3ebfb);
 rr(-79,-29,158,121,15,0x5b70a0,5.6);
 rr(-79,-35,158,115,15,0xffca31,5.6);
 stripe(-60,-22,60,-22,5,0xffe994);
 oval(0,13,17,17,ink,0);
 polygon({-7,18,7,18,13,51,-13,51},ink,0);
 rest();
 rest();
}
void drawer(int f){
 grad(190,813,0x995257,0xe5a16c);
 for(int k:{0,1,2}){stripe(0,216+315*k,540,216+315*k,4,0x844148);stripe(0,221+315*k,540,221+315*k,3,0xf5b272);}
 tray();
 const double put=e(f,445,453);
 const double seat=arc(f,453,457);
 const double rise=1-put;
 V tip={105+50*rise,639-17*rise-3*seat};
 double angle=-.104*rise+.013*seat;
 double scale=1+.09*rise;
 V grasp=tip+polar(angle,98*scale);
 double retract=e(f,453,460);
 V palm=move(grasp+V{0,8},{-69,588},retract);
 palm.y-=37*arc(f,453,460);
 if(f<455){
  save();T(tip.x,tip.y+6+13*rise);R(angle);S(scale,scale);
  rr(15,-13,310,28,12,0x1e233d,0);rest();
 }
 // Let the eye travel from the new pencil all the way up to the stub.
 const double slide=e(f,471,480);
 const double overshoot=4*arc(f,480,483);
 const double xL=-429*(1-slide)+overshoot;
 const double lock=e(f,479.6,482)-.09*arc(f,482,484);
 // Base of the grip goes behind the shaft. The thumb curls clear first.
 if(f>=460)shortPencil(tip.x,tip.y,329,angle,scale);
 lid(xL,lock,arc(f,481,483));
 if(f<460){
    V elbow={-8-108*retract,586-71*retract};
    palm=armIK({-120,385},palm,108,96,55,light,5.6);
    palmHand(palm,40,light,5.4);
 }
 if(f<460)shortPencil(tip.x,tip.y,329,angle,scale);
 if(f<460){
    double lift=e(f,452.8,456);
    V finger=move(palm+V{-8,-7},palm+V{2,-8},lift);
    save();T(finger.x,finger.y);R(-.12-.26*lift);
    M(-25,7);C(-22,-29,6,-36,21,-15);
    C(38,10,19,24,7,23);C(-7,23,-25,19,-25,7);Z();paint(light,0);
    M(-25,7);C(-22,-29,6,-36,21,-15);
    C(38,10,19,24,7,23);line(5,ink,1-lift);
    rest();
 }
 // His other palm is on the raised runner from the first frame.
 V contact={xL+450,338};
 double pressure=arc(f,469,473);
 V wrist=contact+V{-6-4*pressure,0};
 V shoulder={-94,218};
 wrist=reachPoint(shoulder,wrist,108,96);
 V elbow=ik2(shoulder,wrist,108,96);
 arm(shoulder,elbow,wrist,53,light,5.6);
 // A fixed hinge and a small sliding sleeve keep the arm attached to the lid.
 {
  V d=wrist-elbow;
  double phi=atan2(d.y,d.x);
  save();T(elbow.x,elbow.y);R(phi);
  rr(-2,-30,73+24*slide,60,8,0xe6edf8,5.1);
  oval(0,0,34,34,light,5.3);
  oval(0,0,13,13,0xc0cce1,3.8);
  rest();
 }
 palmHand(wrist,40-2*pressure,light,5.3);
}
