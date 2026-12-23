"""Where PAYDAY's files are. Everything is found from this file; three things can be moved with the environment:
UPTIMEZ_CANON  a checkout of DITreneris/uptimez (default: next to the animator checkout)
PAYDAY_SONG    Corporate_Paradise.mp3 (not in git)
PAYDAY_OUT     where frames, stems, mixes and films go (default: uptimez/payday/out, ignored by git)"""
import os
SRC=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(SRC);UZ=os.path.dirname(ROOT);REPO=os.path.dirname(UZ)
CANON=os.environ.get('UPTIMEZ_CANON',os.path.join(os.path.dirname(REPO),'uptimez'));PIC=CANON+'/the-blueprint/rough_work/pic_hands/'
OUT=os.path.abspath(os.environ.get('PAYDAY_OUT',ROOT+'/out'));SONG=os.environ.get('PAYDAY_SONG',ROOT+'/Corporate_Paradise.mp3')
ART=ROOT+'/art';S2=UZ+'/season-2'
for d in(OUT,OUT+'/gem',OUT+'/stems'):os.makedirs(d,exist_ok=True)
