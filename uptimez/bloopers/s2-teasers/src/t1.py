"""Teaser 1: the news strap over the blast, and its own voice takes."""
import soundfile as sf
from mk import *
HF=FONT+'Inter-800.ttf'
def strap(im):
    p=Image.fromarray(im[...,::-1]); d=ImageDraw.Draw(p); d.rectangle((24,370,660,440),fill=(243,229,207)); d.rectangle((24,370,31,440),fill=(190,30,45)); d.text((48,378),'UPTIMEZ EXPLODED.',font=ImageFont.truetype(HF,48),fill=(38,24,22)); return np.array(p)[...,::-1].copy()
def rv(n): 
    a,sr=sf.read(VOICES+f'{n}.wav'); import scipy.signal as sg; a=sg.resample_poly(a,2,1); return np.stack([a,a],1)
