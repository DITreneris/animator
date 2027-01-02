"""Rebuild the V3 frame log, key poses and optional checks for the two exported films."""
import argparse, csv, hashlib, json, math, subprocess
from pathlib import Path
import numpy as np
from scipy.io import wavfile
import film as g
import Mosquito_Timing as T

STORY=[0,17,46,81,120,138,199,227,242,271,294,345,415,435,450,479]
CHOICE=[282,288,293,302,339,345,361,390,400,406,414,418,419,425,434,435,450]
DETAILS=[4,27,105,116,119,123,128,151,216,248,258,261,274,292,298,326,351,398,420,432,443,464,475]
EVENTS={0:'feet touch',9:'eye snap',42:'mouth animation begins',68:'scan',90:'pat',
        110:'escape',120:'palm hits cheek',124:'handprint',133:'one eye peeks',135:'check open palm',151:'stare',177:'grips',184:'yellow deploys',196:'teal deploys',
        217:'flight to lamp',227:'pillow',237:'land on shade',249:'leave lamp',258:'lamp',261:'land on rail',262:'B released',274:'leave rail',282:'rail',284:'reach',292:'second hand closes',298:'A released',
        300:'room settles',311:'puff',326:'glance down',345:'visor',351:'THEIR ENEMY',358:'tighten',390:'lift',
        400:'insect takes off',402:'first lift complete',406:'insect clear and both eyes up',409:'lower swatter',411:'relief',414:'gaze returns',416:'cheek print shown',418:'point at slap print',420:'eyes shrink',422:'raise again',
        425:'full hold',433:'swing',435:'contact',438:'turn',447:'visor grid',458:'shut eyes',465:'nose close-up',475:'HIS ENEMY',479:'wrap'}
FILES={'HOODYZ_Mosquito_V3.mp4':480,'HOODYZ_Mosquito_V3_Clean.mp4':480}

def report(out, video_dir=None):
    out.mkdir(parents=True,exist_ok=True)
    (out/'keys').mkdir(exist_ok=True)
    message=['V3 | Main and clean editions | Inclusive frames | 30 fps']
    overlap=[]
    caught=[]
    with (out/'frames.csv').open('w',newline='',encoding='utf-8-sig') as file:
        w=csv.writer(file)
        w.writerow(('master_frame','seconds','status','shot','zoom','stage_cx','stage_cy','insect_sx','insect_sy','yellow_owner','teal_owner','yellow_head_sx','yellow_head_sy','teal_head_sx','teal_head_sy','freeze','event'))
        for f in range(480):
            z,x,y=g.cam(f)
            def screen(pt):
                a,b=pt
                return [round(540+z*(a-x),3),round(960+z*(b-y),3)]
            bug=screen(g.bugxy(f))
            assert 0<bug[0]<1080 and 0<bug[1]<1920, f
            ownerA,ownerB=T.owner(f)
            heads=['']*4
            if 177<=f<=464:
                a,b=g.blade(f,-1),g.blade(f,1)
                heads=screen(a[1])+screen(b[1])
                for q,v,attached in ((-1,a,f<298),(1,b,f<262)):
                    if attached:
                        overlap.append(math.dist(g.ai_hand(f,q),v[0]))
                if 292<=f<=297:
                    caught.append(math.dist(g.hoodyhand(f),T.pt(g.ai_hand(f,-1),-T.TAIL,a[2])))
            w.writerow([f,round(f/30,6),T.label(f),T.shot(f)[0],z,x,y,*bug,ownerA,ownerB,*heads,int(425<=f<=432),EVENTS.get(f,'')])
    assert len(caught)==6 and max(caught+overlap)<.01, (max(caught),max(overlap))
    message.append(f'AI grip to tool | {len(overlap)} contact samples | max error {max(overlap):.5f} px in stage space')
    message.append(f'Hoody grip to second mark | 292 to 297 | max error {max(caught):.5f} px')
    contact=[math.dist(g.cheek(i),g.striking_pose(i)[:2]) for i in range(120,124)]
    assert max(contact)<.01
    assert min(math.dist(g.bugxy(i),g.cheek(i)) for i in range(120,124))>190
    message.append(f'Palm centre to moving cheek | 120–123 | max error {max(contact):.5f} px in stage space')
    cuts=[f for f in range(1,T.N) if g.cam(f-1)!=g.cam(f)]
    assert cuts==[36,66,165,339,465]
    message.append('Change of camera setup | '+str(cuts))
    assert all(T.owner(f)==('both','lamp') for f in range(292,298))
    assert T.owner(298)==('Hoody','lamp')
    assert all(g.aiface(f)[0]=='happy' for f in range(411,420))
    assert all(g.aiface(f)[0]=='blank' for f in range(420,433))
    assert g.look(406)[1]<-16 and g.look(414)==(17,0) and g.look(419)==(17,0)
    assert g.manpose(406)[2]<-8 and g.manpose(414)[2]>12 and g.manpose(425)[2]>14
    assert g.manpose(418)[2]>20 and 70<math.dist(g.farhand(419),g.cheek(419))<86
    assert math.dist(g.farhand(417),g.cheek(417))>100
    assert math.dist(g.point_tip(419),g.cheek(419))<36
    assert g.farhand(414)[1]>1280 and g.farhand(425)[1]>1280
    assert g.lids(49)<.1 and g.lids(61)>.9
    assert all(g.life(f)==0.0 for f in list(range(0,36))+list(range(425,433))+list(range(465,480)))
    assert g.hoodyhand(292)==T.tail(292) and g.carry(435)==0
    for f in range(298,435):
        assert abs(g.hoodyhand(f)[1]-(T.tail(f)[1]+g.carry(f)))<1e-6
    for f in (433,434):
        xx,yy,_=g.manpose(f)
        reach=math.dist((xx+72,yy+172),g.hoodyhand(f))
        assert 80<=reach<=g.HOODY_REACH
    assert g.blade(414,-1)[1][1]-g.blade(425,-1)[1][1]>90
    assert g.bugxy(406)==(714,642) and all(g.bugxy(f)[0]>=780 for f in range(414,436))
    assert abs(g.blade(425,-1)[1][0]-T.X)<40
    message.append('Insect safe F406 and off the visor from F414 | relief F411–419 | gaze and head reach robot F414 | pupils shrink F420')
    message.append('Contact follows clear pose by 29 frames (0.967 s). No cut on the two swings.')
    for f,q,p in [(227,-1,(196,1175)),(258,1,(825,1175)),(282,-1,(709,1310)),(435,-1,(676,896.4))]:
        xy=g.blade(f,q)[1]
        delta=math.dist(xy,p)
        assert delta<2,(f,xy,p)
        message.append(f'F{f} | blade centre ({xy[0]:.1f}, {xy[1]:.1f}) | {delta:.2f} px from planned stage mark')
    def digest(f):
        surface=g.still(f,1080)
        return hashlib.sha256(surface.get_data()).hexdigest()
    d={i:digest(i) for i in [0,479,*range(424,434)]}
    assert d[0]==d[479]
    assert len(set(d[i] for i in range(425,433)))==1
    assert d[424]!=d[425]!=d[433]
    message.extend(['Raw 1080 x 1920 BGRA, before lossy encoding', 'F000 = F479 | SHA256 '+d[0],'F425 through F432 identical | SHA256 '+d[425],'F424 and F433 both differ from the held drawing.'])
    g.RAIL=False
    assert digest(0)==digest(479)
    assert len(set(digest(i) for i in range(425,433)))==1
    assert digest(425)!=d[425]
    g.RAIL=True
    assert [f for f in range(1,480) if T.label(f-1)!=T.label(f)]==[351,475]
    message.append('Clean edition | F000 = F479 | F425 through F432 identical')
    message.append('Main label changes at F351 and F475')
    for wav in ['mix.wav','effects_only.wav']:
        sr,x=wavfile.read(Path(__file__).resolve().parents[1]/'audio'/wav)
        assert sr==48000 and x.shape==(768000,2)
        for start,end in ((300,345),(390,435)):
            assert not x[start*1600:end*1600].any()
        message.append(wav+' | digital silence from 10.00 to 11.50 and 13.00 to 14.50 seconds')
    for name,keys in [('story',STORY),('acting',CHOICE)]:
        g.strip(keys,out/(name+'.png'),4,360)
    for f in sorted(set(CHOICE+STORY+DETAILS)):
        g.still(f,1080).write_to_png(str(out/'keys'/f'F{f:03}.png'))
    if video_dir:
        for name,count in FILES.items():
            video=video_dir/name
            info=json.loads(subprocess.check_output(['ffprobe','-v','error','-count_frames','-show_streams','-of','json',str(video)]))['streams']
            assert len(info)==2
            audio=info[1]
            assert audio['codec_name']=='aac' and int(audio['sample_rate'])==48000 and audio['channels']==2 and float(audio['duration'])==16
            s=info[0]
            assert s['codec_name']=='h264' and s['width']==1080 and s['height']==1920
            assert s['avg_frame_rate']=='30/1' and s['r_frame_rate']=='30/1'
            assert s['color_space']=='bt709' and s.get('color_primaries')=='bt709' and s.get('color_transfer')=='bt709' and s['pix_fmt']=='yuv420p'
            assert int(s['nb_read_frames'])==count and abs(float(s['duration'])-count/30)<.0001
            message.append(f'{name} | {count} decoded frames | {count/30:.2f} s | 1080x1920 | 30 fps | H.264 | yuv420p | bt709 | AAC 48 kHz stereo')
            raw=subprocess.check_output(['ffmpeg','-v','error','-i',str(video),'-map','0:a:0','-f','f32le','-'])
            mix=np.frombuffer(raw,'<f4').reshape(-1,2)
            assert len(mix)>=768000
            quiet=max(np.max(np.abs(mix[a*1600:b*1600])) for a,b in [(300,345),(390,435)])
            assert quiet<1e-4,quiet
            message.append(f'Peak absolute sample across both quiet intervals in AAC decode: {quiet:.8f} (full scale = 1)')
            message.append('SHA256 '+hashlib.sha256(video.read_bytes()).hexdigest())
    message.append(f'Key drawings | {len(set(CHOICE+STORY+DETAILS))} full-resolution PNG files')
    message.append('Geometry tests cover joint centres. Inspect finger occlusion visually. Audience interpretation requires a separate viewing.')
    text='\n'.join(message)+'\n'
    print(text)
    (out/'checks.txt').write_text(text,encoding='utf-8')

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--out',type=Path,default=Path(__file__).resolve().parents[1]/'review')
    parser.add_argument('--videos',type=Path)
    opt=parser.parse_args()
    report(opt.out,opt.videos)
