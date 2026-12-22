#include "timing.h"
#include "sets.h"
#include <iostream>
void sill(int f){
 int tick=f-204;
 backdrop(tick<116);
 // v7 (F4 C): from the release on, the take-off runs 1.6x slower and fills the empty sill that followed it
 // (ticks 138-149), so the cards narrow with the turn instead of flicking; no frame outside this shot moves.
 const double ft=(V7&&tick>118)?118+(tick-118)*20./32.:tick;
 vector<Pose> poses;
 for(int id=0;id<3;id++){
   if(tick<=1+id*9 || ft>=138)continue;
   poses.push_back(stage(id,ft));shadow(poses.back());
 }
 if(poses.empty())return;
 if(tick<39){
   // Full shapes overlap in perspective before landing.
   for(auto p=poses.rbegin();p!=poses.rend();++p){render_bird(*p,ft);render_sign(*p,ft);}
 }else if(ft>121){
   // Centre bird moves into the distance first. Side birds occlude its wings.
   for(int id:{1,0,2}){
    const Pose &p=poses[id];
    if(p.turn>=.5)render_sign(p,ft);
    render_bird(p,ft);
    if(p.turn<.5)render_sign(p,ft);
   }
 }else{
   for(auto p:poses)render_bird(p,ft);
   for(auto p:poses)render_sign(p,ft);
 }
}
#include "other.h"
#include "reply.h"
#include "drawer.h"
#include "tag.h"
// Both cuts keep the first 564 frames of V4.
constexpr int NA=624, NB=645;
int sillLocal(int f){return f<SC_SILL_1_END?f-34:f-76;}
int reactionLocal(int f){return f<SC_REACTION_1_END?f-34:f-76;}
int reactionHeartLocal(int f){
 if(f<SC_REACTION_1_END)return f-34;
 if(V7)return 309+(f-SC_SILL_2_END);   // v7 keeps the clock its pose-to-pose plates and eye moves were timed to
 if(f>=459)return 395;                 // v6 fix from main (d6ac5b42)
 return 309+(f-SC_SILL_2_END)*86/29;
}
// v7: Gemini keys for the hands, pose to pose (v7layers/key_*.png, made by mk.py); heads, pigeon and bubbles stay
// the film's. Drawn over the finished shot in the 1080 crop space of the shot (film y 280..820).
void v7keys(int f){
 struct Clr{~Clr(){herBirdFn=nullptr;}} clr;
 auto key=[&](const char* k){ save();T(0,280);S(.5,.5);
   cairo_set_source_surface(g,v7layer(std::string("key_")+k+".png"),0,0);cairo_pattern_set_filter(cairo_get_source(g),2);cairo_paint(g);rest(); };
 if(f<SC_PHONE_END){
   // the phone group moves; the key was registered to frame fr, so it rides the same move
   // his left hand (key A1) rides the phone; the thumb slides in and out like v6's (touch)
   auto P=[](int q,double&x,double&y,double&r){double t=e(q,34,48);x=278-50*t;y=534+12*t+1.5*sin(q*.19);r=-.018-.085*t;};
   double x,y,r,x0,y0,r0;P(f,x,y,r);P(18,x0,y0,r0);
   double touch=e(f,0,8)-e(f,29,39);
   save();T(x,y);R(r-r0);T(-x0,-y0);key("A1h");
   T(110*(1-touch),130*(1-touch));key("A1t");rest();
 }
 else if(f>=SC_DRAWER_END&&f<SC_DRAWER_END+15)key("E");
 else if(f>=SC_DESK_2_END+18&&f<SC_HER_ROOM_1_END){   // the key dissolves in over 5 frames: no pop of her body
   double a=e(f,SC_DESK_2_END+18,SC_DESK_2_END+23);
   save();T(0,280);S(.5,.5);cairo_set_source_surface(g,v7layer("key_C1.png"),0,0);cairo_pattern_set_filter(cairo_get_source(g),2);cairo_paint_with_alpha(g,a);rest();
   if(herBirdFn)herBirdFn();}
 else if(f>=SC_REACTION_1_END&&f<SC_HER_ROOM_2_END){
   // her "ye" (outside audit): reads his note (C1), writes "ye" (W, word revealed left to right), her AI snatches
   // the pencil (S), she looks at her empty hand (E), deadpan at her AI (D). Full Gemini plates, pose to pose.
   auto plate=[&](const char* k,double clipx=-1){ save();T(0,280);S(.5,.5);
     if(clipx>=0){cairo_rectangle(g,0,0,clipx,1080);cairo_clip(g);}
     cairo_set_source_surface(g,v7layer(std::string("yeplate_")+k+".png"),0,0);cairo_pattern_set_filter(cairo_get_source(g),2);cairo_paint(g);rest(); };
   // the whole shot is Gemini (no film face then Gemini face inside one shot); changes dissolve except the pull
   auto platea=[&](const char* k,double a){ save();T(0,280);S(.5,.5);
     cairo_set_source_surface(g,v7layer(std::string("yeplate_")+k+".png"),0,0);cairo_pattern_set_filter(cairo_get_source(g),2);cairo_paint_with_alpha(g,a);rest(); };
   if(f<362){plate("W2");plate("W2text",465+90*e(f,346,358));}
   else if(f<367)plate("R1");   // tug of war: both hold the pencil (hard cut: her AI wakes and grabs)
   else if(f<375)plate("R2");   // the pull is a hard cut: it's gone up; her fingers still pinch nothing
   else plate("R3");   // the deadpan look at her AI (hard cut: a dissolve doubled her face)
 }
}
void scene(int f,bool second){
 v7herRoom=false;
 if(f<SC_PHONE_END)phoneShot(f);
 else if(f<SC_DESK_1_END)sceneDesk(f);
 else if(f<SC_WRITE_END)writeNote(f);
 else if(f<SC_DESK_2_END)sceneDesk(f);
 else if(f<SC_HER_ROOM_1_END)v7herRoom=true,herRoom(f-12);
 else if(f<SC_ANSWER_END)answer(f-216);
 else if(f<SC_SILL_1_END)sill(sillLocal(f));
 else if(f<SC_REACTION_1_END)reaction(reactionLocal(f),reactionHeartLocal(f));
 else if(f<SC_HER_ROOM_2_END)v7herRoom=true,herRoom(V7?204+std::min(f-SC_REACTION_1_END,2):204+f-SC_REACTION_1_END);   // v7: her AI stays asleep until the Gemini plates take over
 else if(f<SC_SILL_2_END){v7dotsFreeze=V7&&f>=391&&f<402;sill(sillLocal(f));v7dotsFreeze=false;}
 else if(f<SC_REACTION_2_END)reaction(reactionLocal(f),reactionHeartLocal(f));
 else if(f<SC_DESK_3_END)sceneDesk(f-76);
 else if(f<SC_DRAWER_END){
   // v7 (F5): a slow push-in on the safe (8 %; 15 % pushes the safe's sides past the frame edge)
   if(V7){double z=1+.08*e(f,SC_DESK_3_END,SC_DRAWER_END);save();T(270,480);S(z,z);T(-270,-480);drawer(f-76);rest();}
   else drawer(f-76);
 }
 else endingPose(f-SC_DRAWER_END,second);
 if(V7)v7keys(f);
 titlebar();
}
int main(int argc,char** argv){
 if(argc<2)return 1;
 int w=atoi(argv[1]);int h=w*16/9;
 if(argc<3 || w%9 || w<=0)return 1;
 bool second=argv[2][0]=='B';
 bool clip=argc>3&&!strcmp(argv[3],"ending");
 bool select=argc>3 && !clip;
 int first=clip?522:0, end=second?NB:NA;
 CA* image=cairo_image_surface_create(1,w,h);
 g=cairo_create(image);
 cairo_set_line_join(g,1);cairo_set_line_cap(g,1);cairo_set_antialias(g,6);S(w/540.,w/540.);
 for(int i=0;i<(select?argc-3:end-first);i++){
  int f=select?atoi(argv[i+3]):first+i;
  if(V7&&!select&&!second&&f>=536&&f<546)continue;   // v7 (outside audit): the safe reveal 1/3 s shorter; render_v7.sh cuts the same samples
  save();scene(f,second);rest();cairo_surface_flush(image);
  if(select){char p[100];snprintf(p,sizeof(p),"tests/%c%03d.png",second?'B':'A',f);cairo_surface_write_to_png(image,p);}
  else fwrite(cairo_image_surface_get_data(image),1,w*h*4,stdout);
 }
 cairo_destroy(g);cairo_surface_destroy(image);
}
