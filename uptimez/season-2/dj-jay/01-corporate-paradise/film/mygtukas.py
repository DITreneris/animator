"""The Runway take of the button (local/mygtukas_v1.mp4) as frames: rw/F.npy."""
import cv2,numpy as np
c=cv2.VideoCapture('local/mygtukas_v1.mp4'); F=[]
while 1:
    o,f=c.read()
    if not o: break
    F.append(f)
assert len(F)==97; np.save('rw/F.npy',np.array(F))
