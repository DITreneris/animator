"""Synchronized split-screen editorial proof. Feed the two unlettered AVC exports without further drawing."""
import subprocess,json,sys,hashlib,csv
from pathlib import Path as P
from PIL import Image,ImageFont,ImageDraw
from functools import lru_cache
import numpy as np
W,H=1080,1920
ink='#101b31';off='#fffdf8';yellow='#ffce31';ice='#c4d2e7';mint='#80e5c4'
font_dir=P('/usr/share/fonts/truetype/artifacts')
@lru_cache(None)
def font(size,key='b'):
    f=font_dir/{'b':'inter/Inter_700Bold.ttf','r':'inter/Inter_400Regular.ttf','m':'dm-mono/DMMono_400Regular.ttf'}[key]
    return ImageFont.truetype(str(f) if f.exists() else 'DejaVuSans'+('Mono' if key=='m'else '-Bold'if key=='b'else '')+'.ttf',size)
def text(d,x,y,s,size=32,color=off,weight='b',anchor='lm',width=1000):
    while d.textlength(s,font=font(size,weight))>width:size-=1
    assert size>=18,s
    d.text((x,y),s,font=font(size,weight),anchor=anchor,fill=color)
def head(path):
    sz=1080*696*3
    ff=subprocess.Popen(['ffmpeg','-v','error','-threads','2','-i',str(path),'-an','-frames:v','48','-vf','crop=1080:696:0:416,format=rgb24','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE)
    images=[]
    for i in range(48):
        rgb=ff.stdout.read(sz)
        assert len(rgb)==sz
        images.append(Image.frombytes('RGB',(1080,696),rgb))
    assert not ff.stdout.read() and ff.wait()==0
    return images
def input_files():
    if not P('baseline/Dinner_for_Two_G3b_clean.mp4').is_file():
        raise SystemExit('needs baseline/Dinner_for_Two_G3b_clean.mp4: the G3b master is not in git, copy it from the machine that rendered it')
    return head('baseline/Dinner_for_Two_G3b_clean.mp4'),head('review/Dinner_for_Two_G4_1_clean.mp4')
def words(f):
    for n,label,desc in [
        (7,'Dvi vietos','Pirštai juda stalo link.'),
        (11,'Kvietimas','Eva linkteli ir paliečia krūtinę.'),
        (14,'Dvigubas suėmimas','Abu dar laiko tas pačias žnyples.'),
        (17,'Truktelėjimas','Žnyplės jau roboto rankoje.'),
        (21,'Tuščia sauja','ME pirštai susigniaužia pavėluotai.'),
        (30,'„Ir aš“','Nykštys pasisuka į krūtinę.'),
        (47,'Bendras tęsinys','Nuo F031 piešiniai sutampa.')]:
        if f<=n:return label,desc
def frame(clips,f,seq,end):
    im=Image.new('RGB',(W,H),ink)
    d=ImageDraw.Draw(im)
    text(d,41,46,'HOODYZ    /    ME + MY AI',25,yellow,'m')
    text(d,41,110,'Dinner for Two',60)
    text(d,1036,48,'F%03d'%f,34,yellow,'m','rm')
    text(d,1036,110,['1×    ·    PRADŽIA','0,25×    ·    SULĖTINTA','1×    ·    PAKARTOJIMAS'][seq],26,off,'b','rm')
    d.rectangle((43,161,1037,167),fill='#344860')
    d.rectangle((43,161,43+round(994*(f+1)/end),167),fill=yellow)
    for i,(tag,caption,color,y)in enumerate([('G3b','ANKSTESNĖ VERSIJA',ice,239),('G4.1','NAUJA VERSIJA',mint,1015)]):
        d.rounded_rectangle((40,y-55,164,y-11),10,fill=color)
        text(d,102,y-33,tag,26,ink,'b','mm')
        text(d,189,y-33,caption,24,color,'b')
        im.paste(clips[i][f],(0,y))
    if seq==1:
        key,desc=words(f)
        text(d,46,1771,key,44,yellow)
        text(d,46,1836,desc,36,off,'r')
    else:
        text(d,46,1771,'Kas paima žnyples?',44,yellow)
        text(d,46,1836,'Abiejų versijų laikas ir mastelis sutampa.',33,off,'r')
    return im
def movie(clips):
    file='review/Dinner_for_Two_G4_1_AB.mp4'
    proc=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-an','-vf','scale=iw:ih:out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1','-c:v','libx264','-threads','5','-crf','15','-preset','veryfast','-tune','animation','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-force_key_frames','0,1.6,6.4','-movflags','+faststart',file],stdin=subprocess.PIPE)
    log=[]
    for seq,(n,k) in enumerate(((48,1),(36,4),(48,1))):
        for f in range(n):
            im=frame(clips,f,seq,n)
            if seq==1 and f==15:im.resize((450,800),Image.Resampling.LANCZOS).save('qa/comparison.png')
            b=im.tobytes()
            for j in range(k):
                log.append((len(log),f,1/k))
                proc.stdin.write(b)
    proc.stdin.close()
    assert proc.wait()==0 and len(log)==240
    with open('qa/comparison-frames.csv','w',newline='')as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(['output','source_each_version','speed']);w.writerows(log)
    v=json.loads(subprocess.check_output(['ffprobe','-v','error','-count_frames','-show_streams','-of','json',file]))['streams']
    assert len(v)==1 and (v[0]['nb_read_frames'],v[0]['duration'],v[0]['r_frame_rate'])==('240','8.000000','30/1')
    print('Split-screen, both clips are synced, 240 frames at 30 fps')
def proof(clips):
    w=1464;pad=40;gap=18;wi=(w-pad*2-gap)//2
    hh=round(wi*696/1080)
    H=254+3*(hh+87)+142;page=Image.new('RGB',(w,H),ink);d=ImageDraw.Draw(page)
    text(d,40,49,'HOODYZ   /   ME + MY AI',25,yellow,'m')
    text(d,w-40,49,'G4.1    /    F000–030',25,ice,'m','rm')
    text(d,38,127,'Dinner for Two',75)
    for j,(version,cap,color)in enumerate([('G3b','Ankstesnė pradžia',ice),('G4.1','Nauja pradžia',mint)]):
        x=pad+j*(wi+gap)
        d.rounded_rectangle((x,190,x+116,235),radius=8,fill=color)
        text(d,x+58,212,version,25,ink,'b','mm')
        text(d,x+138,213,cap,27,color)
    for i,(n,desc)in enumerate([(0,'Du pirštai pasisuka stalo link.'),(10,'ME rodo į Evą. Ji linkteli ir priglaudžia delną prie krūtinės.'),(16,'Robotas trukteli žnyples. ME lieka ištiesta tuščia ranka.')]):
        y=254+i*(hh+87)
        for j in range(2):
            x=pad+j*(wi+gap)
            page.paste(clips[j][n].resize((wi,hh),Image.Resampling.LANCZOS),(x,y))
        text(d,pad,y+hh+38,'F%03d'%n,27,yellow,'m')
        text(d,pad+100,y+hh+38,desc,29,off,'b',width=1270)
    d.line((pad,H-132,w-pad,H-132),fill='#405572',width=2)
    text(d,pad,H-89,'31 naujas kadras     /     473 nepakeisti piešiniai     /     16,8 s',29,mint)
    text(d,pad,H-39,'F012–014 žnyples abu laiko kartu. F015 jas laiko tik MY AI. Pirmas spragtelėjimas lieka ties 0,50 s.',23,ice,'r',width=1385)
    page.save('review/Dinner_for_Two_G4_1.png')
    page.resize((732,H//2),Image.Resampling.LANCZOS).save('qa/compare-sheet.jpg',quality=92)
if __name__=='__main__':
    clips=input_files()
    proof(clips)
    if '--still-only' not in sys.argv:movie(clips)
