"""Teaser 1: the crop, the faces of the montage, the desk close-ups."""
import math
from mk import *
def view(im,cx,cy,z,rot=0.,ax=540,ay=860):
    """the picture's point (cx,cy) lands on (ax,ay), z times larger, turned by rot degrees"""
    a=math.radians(rot); c,s=z*math.cos(a),z*math.sin(a); return cv2.warpAffine(im,np.float32([[c,-s,ax-c*cx+s*cy],[s,c,ay-s*cx-c*cy]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
#      film, in, frames, cx, cy, zoom, dutch
MONT=[('tooth',6.45,15,765,725,1.86,-5.5,'Klientas'),('her',18.35,15,500,760,1.35,5.5,'Sofía'),('door',3.45,15,640,790,2.3,-5.5,'Benny'),('bug',13.1,15,540,900,1.5,5.5,'Pam'),('jay2',34.12,15,300,1240,1.8,-5.5,'DJ Jay'),('debate',15.75,15,610,610,2.4,5.5,'Cain, perukas šoka')]
DESK=[('e01',17.6,42,798,1090,2.1,'good','Good photo.'),('e01',19.35,48,392,620,1.38,'chair','You can keep my chair.'),('e01',21.0,32,795,590,1.92,'iknow','I know.'),('e01',22.1,40,303,1010,1.79,'welc',"You're welcome.")]
