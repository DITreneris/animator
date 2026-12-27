import sys; from keliai import J1,J2
import lenta; from lenta import *
O=J2+'out/'
LIB=R_+'characters/new_faces_library/'
def poza(k=3):                                                 # Flora su žirklėmis ir rože, be fono
    a=cv2.imread(LIB+'bodies_v2/flora_01-08.jpg'); H,W=a.shape[0]/2,a.shape[1]/4; c=a[int(H)+6:int(2*H)-4,6:int(W)-4].copy(); c[:75,:75]=c[90,90]
    b=cv2.resize(c,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); return bgcut(b,16)
lenta._noF=True
def fonas(tv): return lenta.shop(2,None,tv)
