# 1 Jan (his word: shorten the lines, make room for Flora's comebacks): Don talks a little faster (1.15),
# "They droop." a touch faster (1.10) so it still ends before the mic snip at 6.49
SPEED = {'don': 1.15, 'flora': 1.05}
LINE_SPEED = {5.84: 1.10}
VOICE = {'don': 'am_onyx', 'flora': 'af_heart'}
def speed(t0, who): return LINE_SPEED.get(t0, SPEED[who])
