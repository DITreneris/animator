"""python3 dek.py name=blobpart ...: one capture (three panels) -> one 997 square"""
import sys,cv2,glob,numpy as np
S,V=997,732; R=S-V
for q in sys.argv[1:]:
    n,b=q.split("="); a=cv2.imread(glob.glob("/tmp/claude-tool-results/*/*%s*.jpg"%b)[0]); o=np.zeros((S,S,3),np.uint8); o[:V]=a[:V,:S]; o[V:,:V]=cv2.rotate(a[:V,S:S+R],cv2.ROTATE_90_COUNTERCLOCKWISE); o[V:,V:]=a[:R,S+R:S+2*R][:, :R]; cv2.imwrite(n+".png",o); print(n,a.shape,o.mean())
