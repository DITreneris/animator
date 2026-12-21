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
int reactionHeartLocal(int f){return f<SC_REACTION_1_END?f-34:309+(f-SC_SILL_2_END);}
void scene(int f,bool second){
 if(f<SC_PHONE_END)phoneShot(f);
 else if(f<SC_DESK_1_END)sceneDesk(f);
 else if(f<SC_WRITE_END)writeNote(f);
 else if(f<SC_DESK_2_END)sceneDesk(f);
 else if(f<SC_HER_ROOM_1_END)herRoom(f-12);
 else if(f<SC_ANSWER_END)answer(f-216);
 else if(f<SC_SILL_1_END)sill(sillLocal(f));
 else if(f<SC_REACTION_1_END)reaction(reactionLocal(f),reactionHeartLocal(f));
 else if(f<SC_HER_ROOM_2_END)herRoom(204+f-SC_REACTION_1_END);
 else if(f<SC_SILL_2_END)sill(sillLocal(f));
 else if(f<SC_REACTION_2_END)reaction(reactionLocal(f),reactionHeartLocal(f));
 else if(f<SC_DESK_3_END)sceneDesk(f-76);
 else if(f<SC_DRAWER_END)drawer(f-76);
 else endingPose(f-SC_DRAWER_END,second);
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
  save();scene(f,second);rest();cairo_surface_flush(image);
  if(select){char p[100];snprintf(p,sizeof(p),"tests/%c%03d.png",second?'B':'A',f);cairo_surface_write_to_png(image,p);}
  else fwrite(cairo_image_surface_get_data(image),1,w*h*4,stdout);
 }
 cairo_destroy(g);cairo_surface_destroy(image);
}
