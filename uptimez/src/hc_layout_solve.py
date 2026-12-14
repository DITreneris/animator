"""Happy Compliance v12, stage 2: the layout as a linear programme (marks and camera lefts, maximising the slack).
Usage: python3 hc_layout_solve.py TREE_HALF_WIDTH. Extents are the rigs measured by hc_layout_check."""
import numpy as np, sys, json
from scipy.optimize import linprog
ht=float(sys.argv[1])
SK=float(sys.argv[2]) if len(sys.argv)>2 else 1.0   # Sofía's size factor (stage 3, Tomas 14 Dec: A, her head level with Pam's)
SL,SR=38*SK,33.3*SK
V="T Sf P D Rs Rt Rso Re L2 L3 L4 L5 L6a L6b L8 s".split(); I={v:i for i,v in enumerate(V)}
A=[];b=[]
def c(lhs,k,slack=True):
    row=np.zeros(len(V))
    for v,cc in lhs.items(): row[I[v]]-=cc
    if slack: row[I['s']]+=1
    A.append(row); b.append(k)
m25,r25,W25=7.2,188,216; m15,r15=12,313.3
c({'T':1,'L2':-1},-ht-m15); c({'L2':1,'P':-1},r15-37.3); c({'L2':1},-213,False); c({'L2':-1},250,False)
c({'L3':1,'T':-1},-ht); c({'Sf':1,'L3':-1},-SL-m25); c({'L3':1,'P':-1},r25-37.3); c({'L3':1,'P':-1},W25-m25-42)
c({'P':1,'L4':-1},-42-m25); c({'L4':1,'D':-1},r25-33.3); c({'L4':1,'D':-1},W25-m25-40); c({'D':1,'P':-1},-84); c({'L4':1,'Sf':-1},-SL)
c({'D':1,'L5':-1},-46.7-m25); c({'L5':1,'Rs':-1},r25-46); c({'Rs':1,'D':-1},-72); c({'L5':1,'P':-1},-42)
c({'Rt':1,'L6a':-1},-48-m25); c({'L6a':1,'T':-1},r25-ht); c({'Sf':1,'L6a':-1},-SL-W25); c({'T':1,'Rt':-1},-(ht-5)-47.3)
c({'Rso':1,'L6b':-1},-48-m25); c({'L6b':1,'Sf':-1},r25-SR); c({'P':1,'L6b':-1},-42-W25); c({'Sf':1,'Rso':-1},-84)
c({'T':1,'L8':-1},-ht-m25); c({'L8':1,'Re':-1},r25-46); c({'Re':1,'T':-1},-ht-43)
c({'P':1,'Sf':-1},-80)
c({'T':1},-(230+ht),False); c({'D':-1},640,False)
cost=np.zeros(len(V)); cost[I['s']]=-1
bounds=[(None,None)]*len(V); bounds[I['s']]=(None,3)
r=linprog(cost,A_ub=np.array(A),b_ub=np.array(b),bounds=bounds)
print(json.dumps({v:round(float(x),1) for v,x in zip(V,r.x)}))
