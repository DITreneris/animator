"""Reproduce the office framing and red booth checks from a local animator checkout.
Example from the animator root (use the project's Python environment)
python /path/to/camera_probe.py uptimez/src --out /tmp/uptimez-frames
The program imports the show's render modules. It never writes to those sources.
The host is a neutral scale marker. The feed, staging and counts are proposals.
"""
import argparse
import csv
import math
import sys
from pathlib import Path
import cairo

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("src", type=Path, help="Local animator/uptimez/src directory at 9e24e55")
parser.add_argument("--out", type=Path, default=Path("location-probes"))
args = parser.parse_args()
args.out.mkdir(parents=True, exist_ok=True)
sys.path.insert(0,str(args.src.resolve()))
import kit, pt_room as room, robot_ps, pm_ps, don_ps, client_ps, dh_cast, fs_set

import canon_enforce
canon_enforce.setup()

CAMERAS = {"R_base":(218,350,2.15), "TV_pair":(216,190,2.55),
           "TV_detail":(216,154,3.2), "TV_count":(216,154,3.2),
           "Ask":(181,246,1.84), "Gone":(181,246,1.84)}
ACTIVE=(148,48,136,72)
def start(scale):
    surface=cairo.ImageSurface(cairo.FORMAT_RGB24,540*scale,960*scale)
    surface.set_device_scale(scale,scale)
    context=cairo.Context(surface)
    return surface,context,kit.Ctx(context,0)
def save(s,name):
    s.write_to_png(str(args.out/f"{name}.png"))
def project(camera,x,y):
    a,b,z=camera
    return (270+(x-a)*z,480+(y-b)*z)
def dot(c,x,y,r,col):
    c.set_source_rgb(*col)
    c.arc(x,y,r,0,2*math.pi)
    c.fill()
def wall_feed(k,mode):
    c=k.c
    fs_set.screen(k,'query',*ACTIVE)
    c.save()
    c.rectangle(*ACTIVE)
    c.clip()
    c.translate(148,48)
    c.set_source_rgb(.075,.143,.318)
    c.paint()
    if mode in ('TV_count','Ask','Gone'):
        c.select_font_face('DejaVu Sans',0,1)
        c.set_font_size(15)
        c.move_to(12,21)
        c.set_source_rgb(.98,.77,.23)
        c.show_text('MENTIONS')
        c.set_font_size(40)
        c.move_to(26,62)
        c.set_source_rgb(1,1,1)
        c.show_text('027')
    else:
        dot(c,69,55,31,(.99,.65,.16))
        c.set_source_rgb(.13,.25,.49)
        c.rectangle(0,51,136,21)
        c.fill()
        # This plain head-and-shoulders shape is a size marker, not a host design.
        c.set_source_rgb(.23,.52,.56)
        c.rectangle(15,46,39,40)
        c.fill()
        dot(c,34,29,20,(.87,.91,.89))
        don_ps.don(k,98,29+302*.41,.41,pose="stand",look=(-.55,0))
    c.restore()
def render(name,camera,scale=2):
    s,c,k=start(scale)
    room.view(c,*camera)
    sample={}
    def robot(k):
        room.contact(k,248,458,24)
        o=robot_ps.robot(k,248,458,.48)
        sample['robot']=o.get('screen')
    def pam(k):
        o=pm_ps.pam(k,255,409,.62,face="neutral",look=(-1.1,-1.7),mug=False)
        sample['pam']=o.get('head')
    keep=room.DECOR[0]
    try:
        room.DECOR[0]=False
        back=[] if name=='R_base' else [lambda k:wall_feed(k,name)]
        front=[robot] if name=='R_base' else ([pam] if name=='TV_pair' else [])
        if name in ('Ask','Gone'):
            def ask(k):
                o=pm_ps.pam(k,111,446,.62,face='neutral',look=(1,1.2),mug=False)
                sample['pam']=o.get('head')
            front=([ask] if name=='Ask' else [])+[robot]
        room.room(k,behind=back,front=front)
    finally:
        room.DECOR[0]=keep
    save(s,name)
    a=project(camera,148,48)
    b=project(camera,284,120)
    samples=' / '.join(n+' '+','.join(f'{v:.1f}' for v in project(camera,*pt)) for n,pt in sample.items() if pt)
    return [name,*camera,'off' if name=='R_base' else 'screen only',*[round(v,2) for v in (*a,*b)],round((b[0]-a[0])/2,1),round((b[1]-a[1])/2,1),samples]
def booth():
    # Keep the shot 4.3 side of the print. No guard, counterparty or telephone.
    s,c,k=start(2)
    client_ps.booth_room(k,540,960,760,700)
    client_ps.handprint(k,430,610,1.6,.2)
    client_ps.table(k,540,700)
    save(s,'Booth_empty')
    s,c,k=start(2)
    client_ps.booth_room(k,540,960,760,700)
    client_ps.handprint(k,430,610,1.6,.2)
    dh_cast.father(k,110,930,.62/.52*1.15,face='hard',look=(.6,.5))
    client_ps.table(k,540,700)
    save(s,'Booth_scale')
rows=[render(n,cam) for n,cam in CAMERAS.items()]
booth()
with (args.out/'camera_check.csv').open('w',newline='',encoding='utf-8') as f:
    w=csv.writer(f)
    w.writerow(['test','cx','cy','zoom','screen_mode','x0','y0','x1','y1','width_at_270','height_at_270','rig_centres_540'])
    w.writerows(rows)
for row in rows:
    print(*row)
assert rows[0][8] < 0
assert all(18 <= p[5] < p[7] <= 522 and 96 <= p[6] < p[8] <= 380 for p in rows[1:])

# Reuse First Search's large existing screen inserts. The 136 x 72
# rectangle above belongs only to the Blueprint world-space master.
import fs_storyboard_v17 as first
def large_display():
    for name,src,rect,media in [
        ("FS_45",first.f_4_5,(40,300,460,290),"original"),
        ("FS_82",first.f_8_2,(40,260,460,290),"original"),
        ("FS_on_air",first.f_4_5,(40,300,460,290),"studio"),
        ("FS_mentions",first.f_8_2,(40,260,460,290),"mentions")]:
        surf,cr,k=start(2)
        x,y,w,h=rect
        if media=="original":
            src(k)
        else:
            first.bg(cr)
            fs_set.screen(k,"query",*rect,cursor=False)
            cr.save()
            cr.rectangle(*rect)
            cr.clip()
            cr.translate(x,y)
            cr.set_source_rgb(.075,.143,.318)
            cr.paint()
            if media=="studio":
                dot(cr,232,193,104,(.99,.65,.16))
                cr.set_source_rgb(.13,.25,.49)
                cr.rectangle(0,177,w,h-177)
                cr.fill()
                cr.set_source_rgb(.23,.52,.56)
                cr.rectangle(35,178,151,154)
                cr.fill()
                dot(cr,110,115,72,(.87,.91,.89))
                don_ps.don(k,340,115+302*1.50,1.50,pose="stand",look=(-.55,0))
            else:
                fs_set._text(cr,'MENTIONS',230,82,46,col=(.98,.77,.23),font="DejaVu Sans")
                fs_set._text(cr,'027',230,227,150,font="DejaVu Sans")
            cr.restore()
            if media=="mentions":
                cr.save()
                first.view(cr,first.P["robot"][0],600,2.6)
                first.robot(k,first.P["robot"][0],first.P["robot"][1],first.P["robot"][2],"eager",arm="remote")
                cr.restore()
        save(surf,name)
large_display()
