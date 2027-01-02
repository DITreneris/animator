"""Safe-zone gate: every text box and the speech tail inside x 60-960, y 210-1600 on every frame."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import film as F
import lettering as L

def inside(x0,y0,x1,y1):
    return x0>=L.SAFE['x0'] and y0>=L.SAFE['y0'] and x1<=L.SAFE['x1'] and y1<=L.SAFE['y1']

def overlaps(a,b):
    return not (a[2]<=b[0] or b[2]<=a[0] or a[3]<=b[1] or b[3]<=a[1])

def head_box(f):
    x,y,r,sx,sy=F.headpose(f)
    hx,hy=F.T.project(f,(x,y))
    # Hair and ears, in screen pixels after the camera transform.
    z=F.T.cam(f)[0]
    return hx-118*sx*z, hy-96*sy*z, hx+118*sx*z, hy+92*sy*z

def main():
    F.RAIL=True
    bad=0;n=0
    for f in range(F.T.N):
        F.still(f,1080)
        for lab,x0,y0,x1,y1 in L.boxes(F,f):
            n+=1
            pad=8 if lab!='tail' else 4
            box=(x0-pad,y0-pad,x1+pad,y1+pad)
            if not inside(*box):
                bad+=1
                print(f'FAIL f{f} {lab!r}: ({box[0]:.1f},{box[1]:.1f})-({box[2]:.1f},{box[3]:.1f})')
        if 37<=f<=64:
            tip=L.speaker_tip(F,f)
            ear=F.T.project(f,L._stage_on_head(F,f,104,18))
            mouth=F.T.project(f,L._stage_on_head(F,f,0,82))
            if abs(tip[0]-(ear[0]+20))>0.6 or abs(tip[1]-mouth[1])>0.6:
                bad+=1
                print(f'FAIL f{f} tail tip {tip} is not 20 px beside the ear at mouth height')
            balloon=L.balloon_box(F,f)
            k=L.balloon_pose(F,f)[0]
            # Pop frames shrink toward the mouth; judge the readable balloon against the hair.
            if balloon and k>=0.9 and overlaps(balloon, head_box(f)):
                bad+=1
                print(f'FAIL f{f} balloon {tuple(round(v,1) for v in balloon)} covers the head')
            if balloon and k>=0.9:
                tail_len=tip[1]-balloon[3]
                if tail_len>230:
                    bad+=1
                    print(f'FAIL f{f} tail length {tail_len:.1f} px')
    print(f'{n} boxes checked, {bad} outside the safe area or off the speaker')
    print('SAFE PASS' if not bad else 'SAFE FAIL')
    sys.exit(1 if bad else 0)

if __name__=='__main__':
    main()
