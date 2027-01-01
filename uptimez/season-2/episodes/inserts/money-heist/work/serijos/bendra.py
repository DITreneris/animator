"""shared by episodes 2-5: the bag with a light edge, so it reads against the night sky (same anchors as lib4.bag)"""
import cv2,numpy as np
def light(bag):
    p=bag(); h,w=p.shape[:2]; q=cv2.copyMakeBorder(p,30,30,30,30,cv2.BORDER_CONSTANT); a=cv2.GaussianBlur(cv2.dilate(q[...,3],cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(45,45))),(0,0),3)
    r=np.dstack([np.repeat(a[...,None],3,2)*np.float32((196,214,190)),a]); o=(q+r*(1-q[...,3:])).astype(np.float32); return lambda:o[30:30+h,30:30+w]
