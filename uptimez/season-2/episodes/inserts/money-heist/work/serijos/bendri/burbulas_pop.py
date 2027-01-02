"""The series' bubble pop, one for all films. The box opens from the tip of its tail in four frames (.80, 1.05, 1.02, 1.0), then it and its text stand still.
  from burbulas_pop import pop, on, layer_of
  L=layer_of(lambda im: my_bubble(im,...), H, W)     any function that draws the bubble on a BGR picture -> the bubble alone
  L=pop(L, (tip_x,tip_y), n)                         n: frames (30 fps, on ones) since the bubble's first frame, 0 = the first
  im=on(im, L)
Layers: float32 BGRA, premultiplied, colour 0..255, alpha 0..1, as large as the picture; the tip in the picture's own pixels."""
import cv2,numpy as np
SCALES=(.80,1.05,1.02,1.)
def layer_of(draw,h,w):
    """drawn on black and on white: what differs is how clear it is"""
    a=np.asarray(draw(np.zeros((h,w,3),np.float32)),np.float32); b=np.asarray(draw(np.full((h,w,3),255,np.float32)),np.float32); al=np.clip(1-(b-a).mean(2)/255.,0,1); return np.dstack([a,al]).astype(np.float32)
def pop(layer,tip,n):
    s=SCALES[min(max(int(n),0),len(SCALES)-1)]
    if s==1.: return layer
    x,y=tip; return cv2.warpAffine(layer,np.float32([[s,0,x*(1-s)],[0,s,y*(1-s)]]),(layer.shape[1],layer.shape[0]),flags=cv2.INTER_LINEAR if s>1 else cv2.INTER_AREA)
def on(im,layer): return im*(1-layer[...,3:])+layer[...,:3]
