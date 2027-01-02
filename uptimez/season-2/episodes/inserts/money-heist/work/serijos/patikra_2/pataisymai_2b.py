"""Going Up, the faults found in the check of v6 (1 Jan 2027): each one tried and seen; no file of the film is touched. The same commands as film.py:
   . /tmp/cv/env.sh; OW=540 python3 pataisymai_2b.py OUT.mkv a-b | python3 pataisymai_2b.py SHEET.png t,t,t          (MUTE=1: no bubbles; ONLY=3,7: only these blocks, SKIP=9: all but these; SHARP=1: block 20 too)
It takes bendri/pataisymai_2.py as it is (v6) and adds the blocks below. Each block is one fault; to leave one out, delete its call. For good: make the same replacement in s2/film.py."""
import os
P="/home/claude/ag/heist/serijos/bendri/pataisymai_2.py"; _s=open(P).read(); _n={"__name__":"x","__file__":P}; exec(compile(_s[:_s.rindex("exec(compile(")],P,"exec"),_n); F=_n["F"]; T="\n".join(_n["L"])
ONLY=[int(x) for x in os.environ.get("ONLY","").split(",") if x]; SKIP=[int(x) for x in os.environ.get("SKIP","").split(",") if x]
def block(n,*pairs):
    """(old, new) pairs: each old text must stand in the film exactly once"""
    global T
    if (ONLY and n not in ONLY) or n in SKIP: return
    for a,b in pairs: assert T.count(a)==1,"block %d: %d times: %s"%(n,T.count(a),a[:70]); T=T.replace(a,b)
# 1. Otto's drill jumped from hand to hand every second frame (two poses, one left-handed): the pose that the wink follows from, trembling as before          5.30-6.13, 6.50-6.73 s, and his dim window after
block(1,('226 if b==1 else 221','226'))
# 2. a pose for three frames: the cut of the story time (7.12-7.50) had left a crumb of the next one          8.23-8.30 s
block(2,('(7.02,("tarp",12,150)),',''))
# 3. Mr. Vale: one size of head in all three poses (on the phone he was a fifth smaller); the white paper between his arm and his coat is cut out; his microphone stands there from the start, it does not pop in and out
MIC='''VMIC=lambda c_:(c_.move_to(CX[1]+164,b_(2)-18),c_.line_to(CX[1]+162,b_(2)-52),c_.line_to(CX[1]+142,b_(2)-66),c_.set_source_rgb(*INK),c_.set_line_width(6),c_.stroke(),c_.save(),c_.translate(CX[1]+138,b_(2)-70),c_.rotate(-.85),c_.rectangle(-9,-18,18,32),fill(c_,(.16,.16,.20),3),c_.restore())
VK=.25'''
block(3,('\nVK=.25\n','\n'+MIC+'\n'),
 ('    if n!="vale_zemyn_telefonas": p[:75,:110]=0','''    if n!="vale_zemyn_telefonas": p[:75,:110]=0
    else: m=((p[...,:3].min(2)>176)&(p[...,3]>.9)).astype(np.uint8); m[:180]=0; m[268:]=0; m[:,:84]=0; m[:,122:]=0; m=cv2.dilate(m,np.ones((3,3),np.uint8)); p=p*(1-np.clip(cv2.GaussianBlur(m.astype(np.float32),(0,0),.6)*1.3,0,1))[...,None]'''),
 ('k=VK*616/305*.97; im=_stick(im,p,k,(x0+x1)/2-8,y0,CX[1]+84,top+3)','k=VK*616/305*1.19; im=_paint(im,VMIC); im=_stick(im,p,k,(x0+x1)/2-8,y0,CX[1]+82,top)'),
 ('    im=GU.front(im,1,2,rm(1,2,VDESK)); o[win(im,1,2)]=im[win(im,1,2)]; return o\n@S.once\ndef S4','    im=GU.front(im,1,2,rm(1,2,VDESK)); im=im if n=="vale_zemyn_telefonas" else _paint(im,VMIC); o[win(im,1,2)]=im[win(im,1,2)]; return o\n@S.once\ndef S4'))
# 4. Cain grabbed him and was gone for two frames, the thief flew out of the lift alone: now Cain runs out first and pulls him          12.47-12.53 s
block(4,('v=(u-.5)*2; im=man(im,F("reakcijos",8),118,XC-10-110*v,fl,True); return im','v=(u-.5)*2; im=man(im,F("reakcijos",8),118,XC+10-129*v,fl,True); im=man(im,cainp(6),156,XC-24-150*v,fl-(0,3)[n%2]); return im'))
# 5. the handshake: one frame of the clip with the hands already apart; and two frames of his finger tips left in the air by the cut down the middle          13.70, 13.87-13.90 s
block(5,('int(min(52,c_))','int(min(51,c_))'),('q=p.copy(); q[:,511:]=0','q=p.copy(); q[:,490:]=0'))
# 6. Cain stood cut by the edge of his window and then jumped a hundred pixels to the middle with his thumb up: he takes the step there, in the three pictures of the clip where his foot is in the air          14.03-14.33 s
block(6,('int(min(60,54+(t-14.0)*24)),X,fl,half=True)','int(min(60,54+(t-14.0)*24)),X+64*es((t-14.02)/.17),fl,half=True)'))
# 7. the lift's blow (2.92) shook the picture again after the door shot, 1.5 s later, without a cause          4.47-4.67 s
block(7,('(2.92,13),',''))
# 8. thrown up when the lift stops: no higher than his head has room, the beam cut his hair and brow off          7.13-7.27, 11.97-12.10, 14.70-14.83 s
block(8,('return 30*4*u*(1-u)','return 20*4*u*(1-u)'))
# 9. the lift drops away under him: a frightened pose, whole in the cabin; he cheered, and the beam cut off both hands          11.17-11.43 s
block(9,('(11.02,("tarp",10,166))','(11.02,("reakcijos",5,158))'),('return 26*eo((t-a)/.10)','return 15*eo((t-a)/.10)'),('return 26*(1-(t-b)/.10)','return 15*(1-(t-b)/.10)'))
# 10. the beam started while he was still in the air: it waits until he has landed (three frames)          14.83 s
block(10,('if 14.95<=t<16.12:\n        v=.5-.5*math.cos((t-14.95)/1.17*2','if 15.05<=t<16.12:\n        v=.5-.5*math.cos((t-15.05)/1.07*2'))
# 11. the robot shut its eyes and he waved in the same frame: its lids go down four frames sooner, he sees it, then waves          18.93-19.07 s
block(11,('if u<2.10: return (1,1,1)','if u<1.96: return (1,1,1)'),('if u<2.18: return (1,.55,.55)','if u<2.04: return (1,.55,.55)'))
# 12. the sticker says YES. where he stands in the lift and where he hugs the bag (the drawings had letters of nothing), under his hand and sleeve; the same way as film 4, pose 507          19.90-20.27, 21.00-23.05 s
STK='''def _yes(p,cx,cy,rx,ry,rot,size,clip=None):
    def f(c_):
        if clip: c_.move_to(*clip[0]); [c_.line_to(*q) for q in clip[1:]]; c_.close_path(); c_.clip()
        c_.translate(cx,cy); c_.rotate(rot); c_.save(); c_.scale(rx/ry,1); c_.arc(0,0,ry,0,7); c_.set_source_rgb(.12,.25,.62); c_.fill(); c_.arc(0,0,ry-1,-1.3,1.5); c_.set_source_rgb(.80,.15,.17); c_.set_line_width(2.4); c_.stroke(); c_.arc(0,0,ry-2.6,0,7); c_.set_source_rgb(.98,.97,.93); c_.fill(); c_.restore()
        c_.select_font_face("Lilita One"); c_.set_font_size(size); e=c_.text_extents("YES."); c_.set_source_rgb(*INK); c_.move_to(-e.width/2-e.x_bearing,-e.height/2-e.y_bearing); c_.show_text("YES.")
    p=p.copy(); q=_paint(p[...,:3].copy(),f,1); p[...,:3]=np.where(p[...,3:]>.95,q,p[...,:3]); return p
'''
block(12,('FKK=156/388.',STK+'_fk0=fk\n@S.once\ndef fk(n): return _yes(_fk0(6),143,297.5,14,17.8,-.22,11.5) if n==6 else _yes(_fk0(17),106.5,128,17,16.5,-.86,12,[(85,108),(122,108),(123.5,117),(118,127),(114.5,137),(90,140.5),(85,136)]) if n==17 else _fk0(n)\nFKK=156/388.'))
# 13. her lips halved their width in one frame: the two press shapes are as wide as her own lips; the faint line of the old upper lip over them is covered          25.03-25.73 s
block(13,('"M":(POSE["M"],.52),"P":((62,20,8,0,24,0,0,0,2),.52)','"M":(POSE["M"],.61),"P":((62,20,8,0,24,0,0,0,2),.82)'),('(Y-cy)/37.','(Y-cy)/43.'))
# 14. the glass loses its shine in the frame where the mirror starts to fall          27.30 s
block(14,('a=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.)[...,None]; return im*(1-a)+R*a\ndef mirror(t):','a=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.)[...,None]; R=_paint(R.copy(),lambda c_:[(c_.move_to(x+q,y-520),c_.line_to(x+q+t,y-520),c_.line_to(x+q+t-560,y+520),c_.line_to(x+q-560,y+520),c_.close_path(),c_.set_source_rgba(1,1,1,.13),c_.fill()) for q,t in ((500,60),(600,26))],1); return im*(1-a)+R*a\ndef mirror(t):'))
# 15. a green rim round Cain (left of the green screen): nothing in him is green, so green stays under the middle of red and blue          0.0-2.9, 11.9-12.5, 14.3 s on
block(15,('CAINW=[','_c0=S.cainp\n@S.once\ndef cainp(n): p=_c0(n).copy(); p[...,1]=np.minimum(p[...,1],(p[...,0]+p[...,2])*.51+2*p[...,3]) if n!=8 else p[...,1]; return p\nCAINW=['))
# 16. two bubbles stood 30 px from the edge, the series' line is 36
block(16,('9.66,10.90,30,560,600,180','9.66,10.90,42,560,600,180'),('16.16,17.03,30,760,560,180','16.16,17.03,42,760,560,180'))
# 17. behind Ruby he slid through the room in one frozen stride: two drawings now, the stride and the legs together (the bag stays in the same hand), a new one every four frames          23.07-24.27 s
block(17,('def run(q): p=fk(7)[:,::-1];','def run(q): p=fk((7,5)[n//2%2])[:,::-1];'),('x+w/2*FKK,fl,(0,-3)[n//2%2])','x+w/2*FKK+11*(n//2%2),fl,(0,-3)[n//2%2])'))
# 18. "Perfect.": F, E, K and T were shown three to five frames before they are heard (measured on the take); each shape now leads its sound by a frame, with one drawing between two shapes from the same lips function          25.73-26.47 s
block(18,('MOUTH=[(0,"")','for _a,_b in ("MR","RF","FE","EC",("C","E2"),("E2","grin")): MO[_a+">"+_b]=(tuple((np.array(MO[_a][0],float)+np.array(MO[_b][0],float))/2),(MO[_a][1]+MO[_b][1])/2)\nMOUTH=[(0,"")'),
 ('(RL+.07,"R"),(RL+.20,"F"),(RL+.30,"E"),(RL+.40,"C"),(RL+.52,"E2"),(RL+.62,"grin")]','(RL+.04,"M>R"),(RL+.07,"R"),(RL+.22,"R>F"),(RL+.25,"F"),(RL+.35,"F>E"),(RL+.38,"E"),(RL+.52,"E>C"),(RL+.55,"C"),(RL+.65,"C>E2"),(RL+.68,"E2"),(RL+.75,"E2>grin"),(RL+.78,"grin")]'))
# 19. the theft: his hand stopped short of the bag, and in the next frame it was in both his hands, 128 px away; he steps up to it and his hand is over the handles first, and the lifted bag starts nearer the desk (a drawing of the grip itself does not exist for a bag on a desk)          19.33-19.87 s
block(19,('if u<2.62: return putk(q,1,X+90,fl)','if u<2.62: return putk(q,1,X+75,fl)'),('if u<3.00: return putk(q,4,X+87,','if u<3.00: return putk(q,4,X+78,'))
# 21. the frame stands still (Tomas, 29 Dec): no camera jolt on the bag, the lift or the door
block(21,("def shake(t):","def shake(t):\n    return 0."))
# 20. for 1080: the house is painted 1080 wide and the close view shows 2.8 pixels of the film for each painted one, so it is soft behind crisp people; a light sharpening of the painting alone (the people are not touched). Only with SHARP=1, because it changes the look of the whole approved house          seen best 16.9-22.3 s
if os.environ.get("SHARP"): block(20,('GC_=(789,1069,929,1268)','for _p in (GU.P0,PL): _p[:]=np.clip(_p+1.1*(_p-cv2.GaussianBlur(_p,(0,0),2.2)),0,255)\nGC_=(789,1069,929,1268)'))
exec(compile(T,F,"exec"),{"__name__":"__main__","__file__":F})
