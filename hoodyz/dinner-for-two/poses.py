"""One scene in master pixels. Explicit joint controls for the seven S2 poses.
R and L are anatomical. Every limb has a constant length budget, including in the fight.
"""
from pathlib import Path
import math,csv
ROOT=Path(__file__).parent
KEYS=(58,73,184,236,294,368,444)
with open(ROOT/'data/frames.csv',encoding='utf-8') as fp:
    ROW={int(r['frame']):r for r in csv.DictReader(fp)}
def span(column,value):
    found=[f for f,r in ROW.items() if r[column]==value]
    assert found and found==list(range(found[0],found[-1]+1)),(column,value)
    return found[0],found[-1]
# The last chip: caught on the grater, breaks free, lands on P2. Retime it in data/frames.csv only.
CHIP_CAUGHT=span('chip','three + one caught')[0]
CHIP_FALL=span('chip','three + one falling')[0]
CHIP_LAND=span('chip','three + one on P2')[0]
HEIGHT=1210
ROBOT_SCALE=.60*HEIGHT/461.5
LENGTHS={'H':(179,184),'E':(192,190),'A':(76*ROBOT_SCALE,76*ROBOT_SCALE)}
# H face x, y, tilt. Waist and entire body follow the bend.
HEAD_H={58:(172,690,6),73:(170,677,4),184:(179,777,27),236:(197,676,-12),
        294:(176,656,-3),368:(177,664,1),444:(180,697,8)}
HEAD_E={58:(829,716,-6),73:(832,686,-5),184:(842,678,5),236:(844,692,-4),
        294:(834,672,-6),368:(835,685,-5),444:(839,698,-7)}
# Visor centre at neutral tilt, body pivot. At the left stool MY AI sits back on bent legs.
HEAD_A={58:(506,805),73:(506,804),184:(517,810),236:(516,802),294:(385,894),368:(384,898),444:(407,875)}
HIPS_H={58:(155,1126),73:(158,1120),184:(137,1164),236:(195,1132),294:(171,1127),368:(161,1129),444:(158,1141)}
# Each entry is shoulder / elbow / grip centre. Explicit projected elbows prevent IK flips.
RIG={
58: {
'H.R':[(76,855),(55,979),(139,1033)],'H.L':[(242,847),(298,975),(241,1057)],
'A.R':[(392,982),(331,1056),(328,1157)],'A.L':[(599,980),(562,1064),(462,1072)],
'E.R':[(744,899),(709,1063),(789,1183)],'E.L':[(917,898),(968,1076),(911,1253)]},
73: {
'H.R':[(81,838),(86,968),(230,895)],'H.L':[(247,841),(302,989),(248,1101)],
'A.R':[(392,980),(431,925),(354,856)],'A.L':[(602,982),(668,1040),(623,1072)],
'E.R':[(739,869),(681,1039),(779,1179)],'E.L':[(928,868),(979,1043),(894,1188)]},
184:{
'H.R':[(69,866),(63,1004),(147,937)],'H.L':[(185,964),(230,1060),(317,923)],
'A.R':[(399,979),(340,885),(281,788)],'A.L':[(598,974),(636,1043),(680,936)],
'E.R':[(754,870),(720,1041),(848,942)],'E.L':[(927,862),(975,1034),(889,1189)]},
236:{
'H.R':[(104,853),(54,957),(58,809)],'H.L':[(309,826),(358,956),(385,851)],
'A.R':[(402,981),(335,901),(307,804)],'A.L':[(611,979),(665,1030),(632,1120)],
'E.R':[(804,887),(833,981),(869,1016)],'E.L':[(928,871),(981,1040),(894,1189)]},
294:{
'H.R':[(82,815),(50,801),(55,654)],'H.L':[(258,815),(319,795),(299,639)],
'A.R':[(245,1050),(187,1144),(244,1206)],'A.L':[(458,1050),(558,1095),(596,1186)],
'E.R':[(799,873),(890,952),(852,1011)],'E.L':[(926,852),(973,1037),(893,1186)]},
368:{
'H.R':[(85,827),(51,958),(69,1090)],'H.L':[(254,823),(253,961),(84,941)],
'A.R':[(248,1052),(188,1148),(275,1190)],'A.L':[(463,1050),(550,1124),(490,1194)],
'E.R':[(758,879),(666,1034),(680,1124)],'E.L':[(925,868),(987,1034),(930,1127)]},
444:{
'H.R':[(81,865),(68,1025),(135,1143)],'H.L':[(243,864),(241,965),(254,1078)],
'A.R':[(287,1009),(372,1079),(465,1091)],'A.L':[(484,1003),(569,1050),(617,949)],
'E.R':[(759,886),(675,1029),(683,1127)],'E.L':[(931,875),(985,1034),(931,1128)]}}
def state(frame):
    i=184 if frame==185 else frame
    return dict(f=i,h=HEAD_H[i],e=HEAD_E[i],a=HEAD_A[i],hip=HIPS_H[i],j=RIG[i],row=ROW[frame])
def error_report():
    out=[]
    for f in KEYS:
        for id,(a,b,c) in RIG[f].items():
            for n,(x,y) in enumerate([(a,b),(b,c)]):
                over=math.dist(x,y)-LENGTHS[id[0]][n]
                if over>.01:out.append((f,id,n,round(over,1)))
    return out
if __name__=='__main__':print(error_report())
