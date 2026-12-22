#pragma once
// v7: hands from the Hoodyz hands library (hoodyz/assets/hands-gemini-v1), drawn as PNGs.
// One PNG is one hand (with its cuff or joint ring and any held prop) at one moment; where it is used, the
// film's own hand and prop for that wrist are not drawn (one hand per wrist).
#include <map>
#include <string>
extern "C" {
CA* cairo_image_surface_create_from_png(const char*);
void cairo_set_source_surface(CA*,CA*,double,double);
CA* cairo_get_source(CA*);
void cairo_pattern_set_filter(CA*,int);
}
inline CA* handPNG(const std::string& n){
 static std::map<std::string,CA*> cache;
 auto it=cache.find(n); if(it!=cache.end())return it->second;
 const char* d=getenv("HANDS_DIR");
 std::string p=std::string(d?d:"../../assets/hands-gemini-v1")+"/"+n;
 CA* s=cairo_image_surface_create_from_png(p.c_str());
 cache[n]=s; return s;
}
// Where a point of the PNG lands: the PNG's anchor goes to `at`, then rotate by `ang` and scale by `s` (flip mirrors x).
inline V handMap(V p,V anchor,V at,double ang,double s,bool flip=false){
 double x=(p.x-anchor.x)*s*(flip?-1:1), y=(p.y-anchor.y)*s;
 return {at.x+x*cos(ang)-y*sin(ang), at.y+x*sin(ang)+y*cos(ang)};
}
inline void drawHand(const std::string& n,V anchor,V at,double ang,double s,bool flip=false){
 save();T(at.x,at.y);R(ang);S(flip?-s:s,s);T(-anchor.x,-anchor.y);
 cairo_set_source_surface(g,handPNG(n),0,0);cairo_pattern_set_filter(cairo_get_source(g),2);cairo_paint(g);
 rest();
}
// A forearm tube that continues a PNG's forearm off the frame: from `a` along `dir` (unit), width w (film units).
inline void tubeArm(V a,V dir,double w,color fill,double outline){
 V b=a+dir*700;
 M(a.x,a.y);L(b.x,b.y);line(w+2*outline,ink);
 M(a.x,a.y);L(b.x,b.y);line(w,fill);
}
// v7: a full-canvas layer of this film (v7layers/), cached
inline CA* v7layer(const std::string& n){
 static std::map<std::string,CA*> cache;
 auto it=cache.find(n); if(it!=cache.end())return it->second;
 CA* s=cairo_image_surface_create_from_png(("v7layers/"+n).c_str());
 cache[n]=s; return s;
}
