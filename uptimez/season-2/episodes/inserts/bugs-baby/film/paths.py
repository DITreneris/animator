# where things are: BB = this folder, ANIM = the animator repo, UPZ = DITreneris/uptimez beside it (or UPTIMEZ=<path>)
import builtins,os
BB=os.path.dirname(os.path.abspath(__file__))+'/'
ANIM=os.path.abspath(os.environ.get('ANIMATOR') or BB+'../../../../../..').rstrip('/')+'/'
UPZ=os.path.abspath(os.environ.get('UPTIMEZ') or ANIM+'../uptimez').rstrip('/')+'/'
builtins.BB,builtins.ANIM,builtins.UPZ=BB,ANIM,UPZ
os.makedirs(BB+'view',exist_ok=True)
