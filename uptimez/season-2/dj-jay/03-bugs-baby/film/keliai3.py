"""Keliai: O3 – šio filmo aplankas, L3 – klipai (ne git), F2 – 2 filmas, S2 – season-2, UZ – DITreneris/uptimez kopija ($UPTIMEZ)"""
import os,sys
O3=os.path.dirname(os.path.abspath(__file__))+'/'; L3=O3+'local/'; S2=os.path.abspath(O3+'../../..')+'/'; F2=S2+'dj-jay/02-bug-in-my-sobriety/film/'
UZ=os.path.abspath(os.environ.get('UPTIMEZ') or S2+'../../../uptimez'); sys.path.insert(0,O3)
for d in ('out/v','out/virs'): os.makedirs(O3+d,exist_ok=True)
