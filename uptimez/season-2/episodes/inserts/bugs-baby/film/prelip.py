import paths
import os; from multiprocessing import Pool
from casino import *; import kaz, city as CT, lips as LS
os.makedirs('pov/filmL',exist_ok=True); os.makedirs('pov/rightL',exist_ok=True); K=kaz.LK()
def one(i):
    K.g=48+i
    if i>=16: Image.fromarray(loopframe(i,K[(i//2)%32])).save(f'pov/rightL/{i:03d}.png',compress_level=1)
    Image.fromarray(CT.comp(CT.city(i/256),CT.cabin(CT.key((i//2)%32+1,LS.idx(112+i)),i/256))).save(f'pov/filmL/{i:03d}.png',compress_level=1)
with Pool(2) as p: list(p.imap(one,range(64)))
