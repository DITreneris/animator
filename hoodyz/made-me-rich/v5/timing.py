"""My AI Made Me Rich v5: the ONE source of timing (PROCESS stage 7). 30 fps. Shot starts and every line's start frame;
everything else (animatic, bubbles, mix, qa lines.json) reads from here.
Stage 7 (14 Dec): Tomas's takes set the timeline. Only shot 14 changed: 2.5 s -> 3.2 s for "I said make ME rich!" (1.84 s)
and MY AI's "You said, make me rich." (0.85 s); the film 25.5 s -> 26.2 s.
  python3 timing.py      prints the shot table and the line table, and writes vo/final/voice_track.wav (lines only)"""
import os, json

FPS = 30
SHOTS = [  # number, first frame, last frame
    ('1', 0, 59), ('2', 60, 104), ('3', 105, 164), ('4', 165, 194), ('5', 195, 269), ('6', 270, 329), ('7', 330, 359),
    ('8', 360, 434), ('9', 435, 479), ('10', 480, 524), ('11', 525, 599), ('12', 600, 629), ('13', 630, 689), ('14', 690, 785)]
FRAMES = SHOTS[-1][2] + 1                                                                # 786: frame 786 is frame 0 again (the loop)

LINES = [  # file (vo/final), speaker, shot, start frame, text on screen (the bubble), why there
    ('h_makemerich', 'Hoody', '1', 0, 'MAKE ME RICH!', 'frame 0, mid-tug; RICH lands on the yank (F24-F28)'),
    ('ai_trust', 'MY AI', '1', 40, 'Trust me.', 'F40, after the bill is out'),
    ('h_oh_gasp', 'Hoody', '4', 168, None, 'his palm still up in the empty room'),
    ('ai_reinvest', 'MY AI', '8', 395, 'Reinvesting.', 'as it picks the coin from the cup'),
    ('h_sigh', 'Hoody', '11', 560, None, 'the jaw drop'),
    ('h_oh_hope', 'Hoody', '13', 668, None, 'the $100 lands in the cup'),
    ('h_isaid', 'Hoody', '14', 696, 'I said make ME rich!', 'the robot pinches the bill from his cup'),
    ('ai_yousaid', 'MY AI', '14', 756, "You said 'make me rich'.", 'runs into frame 0 "MAKE ME RICH!"'),
]
UNUSED = {'h_effort': 'R1: the yank falls inside "MAKE ME RICH!" (F24-F28 vs 0-1.06 s): his shout carries the effort'}

if __name__ == '__main__':
    import numpy as np, soundfile as sf
    here = os.path.dirname(os.path.abspath(__file__)); fin = os.path.join(here, 'vo', 'final'); meta = json.load(open(os.path.join(fin, 'lines.json')))
    print('shot  frames      s');
    for n, a, b in SHOTS: print('%-4s  %3d-%3d  %4.2f' % (n, a, b, (b - a + 1) / FPS))
    print('film  %d frames = %.2f s\n' % (FRAMES, FRAMES / FPS))
    sr = 48000; track = np.zeros(int(FRAMES / FPS * sr) + sr, np.float32); prev = None
    for name, who, shot, f, text, why in LINES:
        a, _ = sf.read(os.path.join(fin, name + '.wav'), dtype='float32'); s = f / FPS; e = s + len(a) / sr
        lo, hi = [(x[1], x[2]) for x in SHOTS if x[0] == shot][0]
        flag = '' if hi / FPS + 1 / FPS >= e else '  ENDS AFTER ITS SHOT'
        if prev and s < prev: flag += '  OVERLAPS THE LINE BEFORE'
        print('%-13s %-6s shot %-3s %5.2f-%5.2f s  %-26s %s%s' % (name, who, shot, s, e, text or '(reaction)', why, flag)); prev = e
        i = int(s * sr); track[i:i + len(a)] += a
    sf.write(os.path.join(fin, 'voice_track.wav'), track[:int(FRAMES / FPS * sr)], sr)
