import paths as PT
import os,sys
R=PT.AN
os.environ.setdefault('SOFIA_LIB3',PT.UP_REPO+'/the-blueprint/rough_work/pic_hands/sofia_gemini/library_v3')
sys.path[:0]=[R+'/season-2/characters',R+'/src']
import cairo,math
import canon_enforce as CE; CE.setup()
import canon_hands as CH; CH.setup()
import kit
from kit import Ctx,INK
import sofia_s2 as S2, sofia_faces_s2 as SF, sofia_fs as sfs
SF.install(); sfs.FS_FACES=tuple(sfs.FS_FACES)+("b901",)
import ctm_big_hands as BH, client_ob as co
import dh_office as DO
def new(w=1080,h=1920,s=2): 
    q=cairo.ImageSurface(cairo.FORMAT_RGB24,w,h); c=cairo.Context(q); c.scale(s,s); return q,c,Ctx(c,0)
