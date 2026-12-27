"""Keliai: J2 – šio filmo aplankas, J1 – 1 filmo aplankas (studija, Jay veidai ir burna imami iš ten)"""
import os,sys
J2=os.path.dirname(os.path.abspath(__file__))+'/'; J1=os.path.abspath(J2+'../../01-corporate-paradise/film')+'/'; os.chdir(J1); sys.path[:0]=[J2,J1]; os.makedirs(J2+'out',exist_ok=True)
