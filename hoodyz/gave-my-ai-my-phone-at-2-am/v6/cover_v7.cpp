// 2AM v7 cover (/cover, 22 Dec): the film's own scenes drawn as vectors through a cover camera, the Hoodyz bar once,
// the headline in Lilita One. Three versions:  ./cover A|B|C  -> cover_v7_<v>.png (1080x1920)
//   A  SHE'S TYPING...  the three pigeons as the typing bubble (all three cold viewers' screenshot), his blush below
//   B  LET GO.          his tug of war with MY AI over the pencil
//   C  PSST.            the pigeon dealer with a wing full of pencils
#define main film_main
#include "episode.cpp"
#undef main
void cam(int f,double z,double cx,double cy,double ty){   // zoom z on (cx,cy) of the 540 frame, put it at y=ty
 save();T(270,ty);S(z,z);T(-cx,-cy);coverNoTitle=true;scene(f,false);coverNoTitle=false;rest();
}
void headline(const char* t,double x,double y,double h,color c,double rot){
 save();T(x,y);cairo_rotate(g,rot);cairo_select_font_face(g,"Lilita One",0,0);cairo_set_font_size(g,h);
 TE a;cairo_text_extents(g,t,&a);M(-a.xb-a.w/2,-a.yb-a.h/2);cairo_text_path(g,t);
 line(h*.22,0x10121f);
 M(-a.xb-a.w/2,-a.yb-a.h/2);cairo_text_path(g,t);paint(c,0);rest();
}
int main(int argc,char** argv){
 char v=argc>1?argv[1][0]:'A';
 CA* image=cairo_image_surface_create(1,1080,1920); g=cairo_create(image);
 cairo_set_line_join(g,1);cairo_set_line_cap(g,1);cairo_set_antialias(g,6);S(2,2);
 if(v=='A'){
   cam(285,1.12,270,500,470);                                  // the sill: three pigeons hold the typing bubble, whole
   save();M(0,690);L(540,650);L(540,960);L(0,960);Z();cairo_clip(g);cam(322,1.0,262,440,800);rest();   // his blush below
   save();M(0,690);L(540,650);line(7,0x0f1222);rest();
   headline("SHE'S",150,236,64,yellow,-.05); headline("TYPING...",290,300,78,light,-.05);
 }else if(v=='B'){
   // B2 (outside review 22 Dec): characters +20 %, the camera up to the wall above the shelf so the title has a plain
   // wall and no empty band between title and tug
   cam(497,1.40,204,505,560);
   headline("LET GO.",306,268,112,yellow,-.04);
 }else{
   cam(608,1.25,300,480,500);
   headline("PSST.",270,260,120,yellow,-.04);
 }
 titlebar();
 char p[64];snprintf(p,64,"cover_v7_%c.png",v);cairo_surface_write_to_png(image,p);
}
// build:  g++ -std=c++17 -O3 -Wno-narrowing cover_v7.cpp -l:libcairo.so.2 -o cover
//         for v in A B C; do HOODYZ_V7=1 FONTCONFIG_FILE=$PWD/fonts.conf ./cover $v; done; python3 cover_v7_checks.py
