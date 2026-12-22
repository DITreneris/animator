#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
#include <cstring>
#include <initializer_list>
using namespace std;
// v7 pass, opt-in: without HOODYZ_V7 the v6 frames are unchanged.
static const bool V7=getenv("HOODYZ_V7")!=nullptr;
extern "C" {
typedef void CA;
CA* cairo_image_surface_create(int,int,int); CA *cairo_create(CA*);
unsigned char* cairo_image_surface_get_data(CA*);
void cairo_destroy(CA*);void cairo_surface_destroy(CA*);void cairo_surface_flush(CA*);
int cairo_surface_write_to_png(CA*, const char*);
void cairo_set_source_rgb(CA*,double,double,double);
void cairo_set_source_rgba(CA*,double,double,double,double);
void cairo_set_line_width(CA*, double);
void cairo_set_line_join(CA*,int);void cairo_set_line_cap(CA*,int);
void cairo_translate(CA*,double,double);void cairo_scale(CA*,double,double);
void cairo_rotate(CA*,double);void cairo_curve_to(CA*,double,double,double,double,double,double);
void cairo_move_to(CA*,double,double);void cairo_line_to(CA*,double,double);
void cairo_save(CA*);void cairo_restore(CA*);void cairo_new_path(CA*);
void cairo_close_path(CA*);void cairo_stroke(CA*);void cairo_fill(CA*);
void cairo_fill_preserve(CA*);void cairo_arc(CA*,double,double,double,double,double);
void cairo_rectangle(CA*,double,double,double,double);
void cairo_paint(CA*);void cairo_paint_with_alpha(CA*,double);void cairo_clip(CA*);
CA* cairo_pattern_create_linear(double,double,double,double);
void cairo_pattern_add_color_stop_rgb(CA*,double,double,double,double);
void cairo_pattern_destroy(CA*);void cairo_set_source(CA*,CA*);
}
CA *g;
constexpr double pi=3.141592653589793;
using color=long;
const color ink=0x101127, ivory=0xfffdf6;
double sat(double t){return min(1.,max(0.,t));}
double smooth(double t){t=sat(t);return t*t*(3-2*t);}
double mix(double a,double b,double t){return a+(b-a)*t;}
void save(){cairo_save(g);} void rest(){cairo_restore(g);} void T(double a,double b){cairo_translate(g,a,b);}
void R(double a){cairo_rotate(g,a);}void S(double a,double b){cairo_scale(g,a,b);}
void M(double a,double b){cairo_move_to(g,a,b);}void L(double a,double b){cairo_line_to(g,a,b);}
void C(double a,double b,double c,double d,double e,double f){cairo_curve_to(g,a,b,c,d,e,f);}
void Z(){cairo_close_path(g);}
void col(color c,double a=1){cairo_set_source_rgba(g,((c>>16)&255)/255.,((c>>8)&255)/255., (c&255)/255.,a);}
void line(double w=4,color c=ink,double a=1){col(c,a);cairo_set_line_width(g,w); cairo_stroke(g);}
void paint(color c,double w=4,color b=ink,double a=1){
 if(c!=-1){col(c,a); if(w>0) cairo_fill_preserve(g); else cairo_fill(g);} if(w>0) line(w,b);
}
void oval(double x,double y,double rx,double ry,color c,double w=4,color b=ink,double a=1){
 save();T(x,y);S(rx,ry);cairo_arc(g,0,0,1,0,2*pi);rest();Z();paint(c,w,b,a);
}
void box(double x,double y,double w,double h,color c,double l=0,color b=ink){
 cairo_rectangle(g,x,y,w,h);paint(c,l,b);
}
void rr(double x,double y,double w,double h,double r,color c,double l=4,color b=ink){
 M(x+r,y);L(x+w-r,y);cairo_arc(g,x+w-r,y+r,r,-pi/2,0);cairo_arc(g,x+w-r,y+h-r,r,0,pi/2);
 cairo_arc(g,x+r,y+h-r,r,pi/2,pi);cairo_arc(g,x+r,y+r,r,pi,3*pi/2);Z();paint(c,l,b);
}
void polygon(initializer_list<double> p,color c,double w=4,color b=ink,double a=1){
 auto i=p.begin();M(i[0],i[1]);i+=2;while(i<p.end()){L(i[0],i[1]);i+=2;}Z();paint(c,w,b,a);
}
void grad(double y1,double y2,color a,color b){
 auto p=cairo_pattern_create_linear(0,y1,0,y2);
 for(int i:{0,1}){color c=i?b:a;cairo_pattern_add_color_stop_rgb(p,i,((c>>16)&255)/255.,((c>>8)&255)/255.,(c&255)/255.);}
 cairo_set_source(g,p);cairo_paint(g);cairo_pattern_destroy(p);
}
void star(double x,double y,double a){
 save();T(x,y);S(a,a);M(0,-1.34);C(.14,-.38,.2,-.18,.92,0);C(.2,.15,.1,.4,0,1.34);C(-.12,.4,-.17,.17,-.92,0);C(-.22,-.16,-.1,-.38,0,-1.34);Z();paint(0xfff1c2,0);rest();
}
void backdrop(bool lit,double moonShift=0){
 grad(34,640,0x151640,0x8894d0);
 for(auto &k:vector<vector<double>>{{129,133,2},{221,73,3},{423,308,2},{88,260,2},{316,113,2.4},{254,173,2},{179,239,2.6},{347,180,2},{439,160,1.8},{322,251,2},{195,171,1.6},{82,196,2.1},{250,282,3.2},{394,228,2},{460,266,2},{120,294,1.6}})oval(k[0],k[1],k[2],k[2],0xefe9fd,0);
 star(211,217,7);star(364,90,5);star(279,144,6);star(451,215,5.4);star(89,327,6);star(118,81,4);
 // pale crescent
 save();T(-1-.12*moonShift,43+moonShift);
 if(moonShift>0){T(132,152);S(.74,.74);T(-132,-152);}
 M(150,152);C(107,158,98,220,141,235);C(161,242,183,232,193,213);C(156,224,131,185,150,152);Z();paint(0xffe7a1,0);rest();
 // rear skyline
 for(int i=0;i<8;i++){
   double x=i*82-15, y=355+35*((i*17)%4);
   box(x,y,84,400,0x42487e);box(x+12,y-14,37,18,0x42487e);
   for(int a=0;a<3;a++)for(int j=0;j<4;j++)box(x+a*23+10,y+17+j*45,12,22,(a+3*j+i)%7==0?0xc39588:0x575889);
 }
 // ex's room across the courtyard
 box(269,235,166,496,0x444779,3,0x292a55);box(257,223,191,18,0x5f6094,3.3,0x292a55);
 box(267,244,170,7,0x363864); box(388,194,30,28,0x4c5087,3,0x30335b);box(384,190,38,10,0x666699,3,0x30335b);
 for(int i:{0,1}) for(int y:{396,517}) {box(285+73*i,y,58,87,0x282e5f,3,0x27294f);box(290+73*i,y+6,48,74,0x383c73);}
 rr(295,263,112,105,4,0x7882ab,4,0x21274f);
 box(302,270,98,86,lit?0xffd27a:0x252955,3,0x25264e);
 // lamp, curtains and sill
 for(int side:{-1,1}){
  save();T(351,270);S(side,1);M(22,0);C(30,18,26,34,41,52);L(32,86);L(49,86);L(49,0);Z();paint(lit?0xe58155:0x343760,0);rest();
 }
 box(324,347,60,8,lit?0xb75846:0x1a1f42);
 box(349,318,5,28,lit?0x733848:0x151530);
 oval(351,345,12,3,lit?0x733848:0x151530,0);
 polygon({339,299,363,299,371,322,331,322},lit?0xfff5ac:0x171c40,2.5,lit?0x993c36:0x171c40);
 rr(287,359,128,11,3,0x7d7fa6,3,0x242752);
 // wood interior, window recess and near sill
 box(0,0,540,37,0x634059);box(0,37,540,20,0xa9624d,3);
 box(0,57,540,7,0x3e2946,3);
 for(int s:{0,1}){save();if(s){T(540,0);S(-1,1);}
  box(0,0,37,725,0x90514d,4);
  box(20,0,17,716,0xd78d5a,4);
  rest();}
 box(0,686,540,274,0x352947);box(0,745,540,215,0x463253);
 box(0,720,540,50,0x2a233e);
 // upper side curtains
 for(int s:{0,1}){save();if(s){T(540,0);S(-1,1);}
  M(-4,-6);L(111,-6);C(112,91,93,196,29,333);L(55,642);L(-8,657);Z();paint(0x743c62,4.5);
  M(87,0);C(80,131,56,210,29,317);C(63,246,112,96,109,0);Z();paint(0xa04d6b,0);
  M(53,-4);C(51,64,42,151,22,233);line(4,0x522b56);
  M(3,350);C(28,418,37,546,34,622);line(7,0x5d3052);
  rr(-12,309,51,29,10,0xec985a,4);rest();}
 polygon({26,634,514,634,555,723,-15,723},0xf3b772,4.6);
 box(24,645,492,7,0xde8f52);
 box(-4,712,550,13,0xffd38d);
 rr(-7,718,555,31,6,0xb9684c,5);box(-5,724,554,5,0xe68c54);
 // inner wood panel detail
 box(28,790,484,232,0x4e3a5c,4,0x2c2646);box(40,803,460,203,0x3f3051,3,0x33244b);
}
struct Pose {
 double x,y,dip,air,angle,stretch,dir,cardangle,headbob,footlift,flightphase;
 int id;
 double turn=0;
};
Pose stage(int i,double f){
 const double c=i-1;
 const int land=21+9*i;
 const double t=f-land, lift=f-(i==1?121.:123.5);
 // The flights expand out of the lit window, then fan away on release.
 const double a=sat(-t/20), b=sat(lift/(i==1?17.:14.5)),u=1-a;
 const double entry=mix(351,270+c*141,1-pow(a,2.4))+c*29*sin(pi*u)*a;
 const double x=mix(entry,351+c*32,smooth((b-.13)/.87))+c*38*sin(pi*b)*(1-b);
 const double y=mix(349,679,u*u*(2.45-1.45*u))-43*sin(pi*u)-337*(1-pow(1-b,1.8))-47*sin(pi*b)+24*sin(pi*b)*abs(c);
 const double size=(.001+.999*smooth(min(1.,u*1.13)))*(1-.963*smooth(b));
 const double dip=t<0?0:14*sin(sat(t/7)*pi)*exp(-t/12.)-1.5*sin(sat((t-7)/5.)*pi);
 double bend=12*sin(sat((f-116.)/5.)*pi)+6*abs(c)*sin(sat((f-120.)/3.5)*pi);
 double air=max(smooth(-t/6),smooth((lift+1)/4.));
 double dist=a+b;
 double flap=t<0?(-t/9.0-.12):(lift/8.35+.005+.042*c);
 double swing=-c*min(1.0,dist)*.13;
 if(b>0.0)swing=c*b*.20;
 double nod=0;
 for(int k: {44,78}) {
  // A fast rise, a two-frame crest on the tick and a slower return.
  double w=f-k-6*i;
  if(w>0 && w<13)nod-=9*smooth(w/5.)*(1-smooth((w-7.)/6.));
 }
 return {x,y,dip+bend,air,swing,size,c,dist*(.075*sin(flap*2*pi)+swing),nod,dist,flap*2*pi,i,smooth((lift-.1)/6.7)};
}
void shadow(const Pose&p){
 double n=1-sat((679-p.y)/265.);
 if(n>.002)oval(p.x,680,68*n,12*n,0x743c41,0,ink,.33*n);
}
void flapwing(int s,double air,double phase){
 save();T(43*s,-113);S(s,1);
 double span=.59+.41*air;
 R(-.30-air*(1.16+.99*cos(phase)));
 S(.76+.24*air,span);
 M(-8,-9);C(12,-34,36,-2,32,28);C(29,55,18,77,6,95);
 C(-2,106,-10,99,-10,89);L(-10,80);C(-21,92,-30,85,-28,73);
 L(-25,58);C(-37,66,-41,53,-35,41);C(-27,24,-19,7,-8,-9);Z();paint(0x6879a2,4.6);
 M(-18,37);C(-10,44,9,47,24,44);M(-20,53);C(-6,59,3,62,18,59);line(6,0x2d3b64);
 rest();
}
// v7 (F3 B): typing pulse for a card whose bird has landed but whose bubble is not formed yet.
double v7pulse=0;
bool v7dotsFreeze=false;   // v7 (outside audit): all three dots stop together just before her light goes out
void tile(int id,double bob,double xangle, double seam){
 save();T(0,-174);R(xangle);
 color fill=0xfffefa;
 double h=107;
 M(-70.5+(id==0?51:0),0);L(70.5-(id==2?51:0),0);
 if(id==2){C(51,0,70.5,23,70.5,h*.5);C(70.5,84,51,h,19,h);}else L(70.5,h);
 if(id==0){
   L(-17,h);C(-28,121,-49,124,-65,123);C(-50,115,-46,107,-43,99);
   C(-62,88,-70.5,73,-70.5,53.5);C(-70.5,24,-49,0,-19.5,0);
 }else L(-70.5,h);
 Z(); paint(fill,0);
 // Cover subpixel seams while the three pieces form one speech bubble.
 if(id>0 && seam<.001)box(-72.5,2.1,4.0,h-4.2,fill);
 M(-70.5+(id==0?51:0),0);L(70.5-(id==2?51:0),0);
 if(id==2){C(51,0,70.5,23,70.5,h*.5);C(70.5,84,51,h,19,h);}else{M(70.5,h);}
 if(id==0){L(-17,h);C(-28,121,-49,124,-65,123);C(-50,115,-46,107,-43,99);
 C(-62,88,-70.5,73,-70.5,53.5);C(-70.5,24,-49,0,-19.5,0);}
 else L(-70.5,h);line(4.5);
 if(id>0){M(-70.5,1.0);L(-70.5,h-1);line(3.2,ink,seam);}
 if(id<2){M(70.5,1.0);L(70.5,h-1);line(3.2,ink,seam);}
 const double emphas=v7dotsFreeze?.55:max(sat(-bob/9.),v7pulse);
 // v7 (F3 B): the dot is a light typing dot from the moment its card arrives and darkens on each bob,
 // instead of solid black until the bubble forms.
 double restLight=V7?1-emphas:1-max(emphas,seam);
 int red=16+int(131*restLight), green=17+int(136*restLight), blue=39+int(136*restLight);
 color dot=(red<<16)|(green<<8)|blue;
 oval((1-id)*12,60-21*emphas,19.5+5.4*emphas,19.5+5.4*emphas,dot,0);
 rest();
}
inline double v7gx=1e9,v7gy=0;   // v7: the courier's gaze, set by its shot
void face(int i,double f,double bob,double spin){
 save();T(0,bob);
 // neck and a small flash of iridescent plumage
 M(-46,-200);C(-47,-180,-38,-166,-51,-141);C(-26,-127,29,-129,51,-141);
 C(43,-164,48,-178,45,-202);Z();paint(0x5bbeb6,4);
 M(-43,-172);C(-14,-144,14,-144,43,-172);C(43,-163,46,-155,47,-151);C(14,-126,-18,-130,-48,-149);Z();paint(0x7569b6,0);
 // crest
 M(-12,-236);C(-16,-246,-18,-254,-22,-256);C(-8,-258,-4,-253,1,-247);C(3,-254,10,-257,15,-257);L(10,-240);Z();paint(0x8399c6,4);
 // head
 M(-49,-199);C(-50,-230,-31,-245,-1,-245);C(27,-245,48,-229,49,-200);
 C(52,-175,33,-158,0,-158);C(-30,-158,-50,-175,-49,-199);Z();paint(0x90a7d2,4.6);
 if(spin>=.5){rest();return;}
 save();
 M(-49,-199);C(-50,-230,-31,-245,-1,-245);C(27,-245,48,-229,49,-200);
 C(52,-175,33,-158,0,-158);C(-30,-158,-50,-175,-49,-199);Z();cairo_clip(g);
 double blink=1;
 for(int k:{64+11*i,100+4*i}){
  if(abs(f-k)<=2)blink=min(blink,abs(f-k)*.5);
 }
 const double turn=smooth((f-109-i)*.32)*(1-smooth((f-120)*.33));
 const double gaze=mix((1-i)*2.3,3.8-2.9*i,turn);

 for(int s:{-1,1}){
    double x=23*s*cos(pi*spin)+49*(i==2?-1:1)*sin(pi*spin),y=-204;
    // The courier is rigged separately so its conspiratorial wink never changes the trio.
    bool wink=f<0;
    double opening=wink?smooth((-f-1-(s>0?10:0))*.4):blink;
    double dx=wink?-4.6:gaze;
    double gy=0; if(v7gx<1e8){dx=mix(dx,v7gx,1);gy=v7gy;}
    if(opening>.079){
     oval(x,y,13.3,15.2*opening,0xfffcf4,3);
     oval(x+dx,y+gy+(1.6-5*turn)*opening,7.2,9.3*opening,ink,0);
     oval(x+dx-2.2,y+gy-(2.2+5*turn)*opening,2.4,2.4*opening,ivory,0);
    }
    else {M(x-12,y+1);C(x-6,y+6,x+6,y+6,x+12,y+1);line(4.5);}
 }
 rest();rest();
}
void render_bird(Pose p,double frame){
 save();T(p.x,p.y); S(p.stretch,p.stretch); R(p.angle);
 // feet stretch on landing
 for(int s:{-1,1}){
   save(); T(s*26,-3);R(-s*p.air*.50);
   M(0,-46);L(0,-1);line(10.5);
   M(0,-46);L(0,-3);line(4,0xe68c66);
   for(int j:{-1,0,1}){
    M(0,-6);L(13*j,4-abs(j)*3);line(9);
    M(0,-6);L(13*j,4-abs(j)*3);line(4,0xff9766);
   }
   rest();
 }
 T(0,p.dip);
 // lower belly
 M(-44,-171);C(-46,-141,-68,-130,-65,-82);C(-62,-42,-35,-25,-2,-25);C(44,-25,64,-51,65,-89);C(67,-124,43,-151,44,-171);Z();paint(0xb9cbe7,4.7);
 if(p.turn<.5)oval(0,-70,47,37,0xe0e7f5,0);
 else{
   M(-24,-75);L(-39,-17);C(-16,-5,9,-4,36,-17);L(22,-70);Z();paint(0x6879a2,4.2);
   M(-32,-29);C(-14,-18,14,-20,32,-30);line(7,0x354570);
 }

 flapwing(-1,p.air,p.flightphase);flapwing(1,p.air,p.flightphase);
 face(p.id,frame,p.headbob*.08,p.turn);
 rest();
}
void render_sign(Pose p,double frame){
 save();T(p.x,p.y); S(p.stretch,p.stretch); R(p.angle);T(0,p.dip);
 double seam=max(1-smooth((frame-40)/5.),smooth((frame-119)/4.));
 // Flip with the beak as the messenger turns away from us.
 T(47*(p.id==2?-1:1)*sin(pi*p.turn),0);
 save();S(max(.035,abs(cos(pi*p.turn))),1);
 // Each landed dot darkens in turn (left, middle, right), as in a chat window, until the bubble forms.
 v7pulse=(V7&&seam>.001&&p.air<.05&&p.turn<.01)?pow(max(0.,sin(2*pi*(frame/18.-p.id/3.))),3)*seam:0;
 tile(p.id,p.headbob,p.cardangle,seam);
 v7pulse=0;
 rest();
 if(p.turn>=.5){rest();return;}

 T(0,p.headbob*.08);
 M(-15,-175);C(-14,-190,13,-190,15,-175);L(1,-162);Z();paint(0xf9a52d,3.8);
 M(-13,-175);
 L(13,-175);line(2.6);
 rest();
}
