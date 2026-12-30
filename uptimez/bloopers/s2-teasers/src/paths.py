"""Where things are. Run every script from an empty working folder (its output lands there)."""
import os,glob,json
HERE=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); UZ=os.path.dirname(os.path.dirname(HERE)); REPO=os.path.dirname(UZ)
R0=UZ+'/season-2/'; FONT=REPO+'/fonts/'; ASSETS=HERE+'/assets/'; VOICES=HERE+'/vo/'
FILMS=os.environ.get('UZ_FILMS','films'); GREEN=os.environ.get('UZ_RUBY_GREEN','ruby_green')      # Tomas's finished 1080 films; clip 0fe90b87 as 001.png...
_F=dict(hero='GOOD*',e01='e01*',e03='E03*',e07='E07*',lost='Ruby_TV_3*',door='Ruby_TV_4*',alpha='EVERY*',debate='Ruby_TV_6*',tooth='Tooth*',crisis='Crisis*',next='The_Next*',zoe='Zoe*',her='Her_V*',spoon='Sauk*',jay2='DJ*',bug='Bug*',aim='Good_Aim*')
class _S(dict):
    def __missing__(s,k): g=glob.glob(os.path.join(FILMS,_F[k])); assert g,f'{_F[k]} not in {FILMS} (set UZ_FILMS)'; s[k]=g[0]; return g[0]
S=_S()
VO=json.load(open(HERE+'/src/lines.json'))
for v in VO.values(): v['wav']=R0+v['wav']
