"""Where everything is. Inputs: gemini/ (in git), local/ (not in git, see local/README.md). Everything built goes to W."""
import os
HERE=os.path.dirname(os.path.abspath(__file__))+'/'
W=os.environ.get('BUG_WORK',HERE+'rw').rstrip('/')+'/'                       # about 4 GB of layers
GEM,LOCAL,FONTS=HERE+'gemini/',HERE+'local/',HERE+'fonts/'
SONG=LOCAL+'Bug_in_My_Sobriety.mp3'
AN=os.path.abspath(HERE+'../../../..')                                      # animator/uptimez
UP_REPO=os.environ.get('UPTIMEZ',os.path.abspath(AN+'/../../uptimez'))       # a checkout of DITreneris/uptimez beside animator
for d in('cacheHD','vid','hd'):os.makedirs(W+d,exist_ok=True)
