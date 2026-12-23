import payday_paths as PTH
import sys,os
S=PTH.UZ+'/src';sys.path.insert(0,S);os.chdir(S)
import cairo
import rv_board4_act1, kit, dh_cast, bld_staging as ST, don_ps, pam_mf, robot_ps
def person(c,who,x,feet,s,look=(0,0),face=None,pose=(-8,0,8,0)):
    k=kit.Ctx(c,0)
    if who=='father': ST._canon_draw(lambda:dh_cast.father(k,x,feet,s,pose=pose,look=look))
    if who=='don': ST._canon_draw(lambda:don_ps.don(k,x,feet,s,pose=pose,look=look))
    if who=='pam': ST._canon_draw(lambda:pam_mf.pam(k,x,feet,s,pose=pose,look=look,**({'face':face} if face else {})))
    if who=='robot': robot_ps.robot(k,x,feet,s,arms=((pose[0],pose[1]),(pose[2],pose[3])))
if __name__=='__main__':
    sf=cairo.ImageSurface(cairo.FORMAT_RGB24,1400,800);c=cairo.Context(sf);c.set_source_rgb(.8,.8,.85);c.paint()
    for i,w in enumerate(['father','don','pam','robot']): person(c,w,180+350*i,780,2)
    for y in range(0,800,100):
        c.set_source_rgb(.6,.6,.7);c.move_to(0,y);c.line_to(1400,y);c.stroke();c.move_to(2,y+12);c.show_text(str(y))
    sf.write_to_png(PTH.OUT+'/line.png')
