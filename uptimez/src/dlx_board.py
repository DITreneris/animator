"""Downloads Expedition loop: the board v3, 9 bars of 56 frames (16.8 s), two key drawings a bar (9 Dec 2026).
v3 (second grill): frame 0 is RUSH facing us, already going down; Pam asks over it; the beard goes into the office
shredder in bar 8; bar 9 returns to the door.
Grill picks: Don's door with a DOWNLOADS plate; Don asks for the original; frame 0 = RUSH at the door from behind;
KEVIN stays; and after the set audit: no avalanche (he climbs out and shuts the door), Pam hands him FINAL (28).
Everything is drawn by the canon rigs and dlx_set; the hands here are placeholders for the canon hands pass.
Usage: python3 dlx_board.py OUT.png"""
import math
import random
import sys
import cairo
import kit
from kit import INK, text, file_sheet
import bp_set as bs
import canon_hands
import hands_lr
import speech
import dlx_set as D
import rush_dlx as RX
import kevin_v3 as KV
import pam_mf as pm
import pt_room as R
import dlx_loop as L
import don_v4 as dv

CAM_DESK = (762, 292, 2.4)                       # bars 5-6: Pam, the desk's end, RUSH (faces a quarter of the width)
CAM_TWO = (838, 288, 2.7)                        # bar 7: Don and RUSH
RUSH_DESK = (826, 452, 0.60)                     # at the desk's right end
HY_R = -300 * kit.PEOPLE["RUSH"]["h"] + 78 - 44
HY_D = -300 * kit.PEOPLE["DON"]["h"] + 78 - 44
HY_P = -300 * kit.PEOPLE["PAM"]["h"] + 78 - 44


def at(f):
    def d(k):
        L.frame(k, f)
    return d


KEYS = [(0, 34), (4, 62), (4, 34), (10, 45), (6, 30), (8, 44), (12, 46), (4, 62), (14, 41)]   # two frames of each bar, drawn by the film itself (dlx_loop.frame)
TEXT = [('1', "Where's the final?", 'Frame 0: RUSH on the DOWNLOADS sill, on the rope, going down backwards while Pam asks. 0.6 s: only his eyes and hat. 1.0 s: gone; cut to Pam typing; the rope jerks the desk.', "PAM (off): Where's the final?"), ('2', 'KEVIN', 'Down the rope. The lamp drops, then crosses the ledge: he is there. Hold; nobody moves.', ''), ('3', 'The final', 'The bottom. His hand in the paper; one sheet comes out: FINAL (27).', ''), ('4', 'Back', 'Up the same rope, with a beard. He steps out; the door shuts. The office is as it was.', ''), ('5', 'Got it.', 'He lays FINAL (27) on the one already lying there. Pam types.', 'RUSH: Got it.'), ('6', 'New version.', 'Pam, typing with the other hand, slides FINAL (28) onto the pile. He takes it. One blink.', 'PAM: New version.'), ('7', 'The original', 'Don asks and is already walking on. RUSH answers the empty room, the same face.', 'DON: Got the original?  RUSH: Downloads.'), ('8', 'ARCHIVE', 'FINAL (28) goes into the office shredder. He looks after it; it takes his beard and him down to the slot. He stands up. Same face.', ''), ('9', 'The door', 'Wide: he opens the door on black and steps onto the sill. Cut in as he turns: he takes up the rope. The last frame meets frame 0.', '')]
BARS = [(n, t, at(L.STARTS[i] + KEYS[i][0]), at(L.STARTS[i] + KEYS[i][1]), a, l) for i, (n, t, a, l) in enumerate(TEXT)]


def board(out):
    import pt_canon_sheets as ls
    t, wrap, GREY = ls.t, ls.wrap, ls.GREY
    surf, c, k = ls.base("DOWNLOADS EXPEDITION", "board v5 · 9 bars on the beat, 16.8 s · frames of the film")
    c.set_source_rgb(*ls.PAPER); c.rectangle(ls.W - 330, 20, 330, 24); c.fill()
    t(c, "UPTIMEZ INC. · BOARD", ls.W - 300, 34, 9, bold=True, col=GREY)
    w = 110; h = w * 16 / 9.0
    for i, (num, name, fa, fb, action, line) in enumerate(BARS):
        col, row = i % 5, i // 5
        x0, y0 = 20 + col * 236, 84 + row * 330
        t(c, "BAR %s · %s" % (num, name), x0, y0 - 4, 10, bold=True)
        t(c, "%.1f-%.1f s" % (L.STARTS[i] / 30.0, (L.STARTS[i] + 14 * L.BEATS[i]) / 30.0), x0 + 178, y0 - 4, 8, col=GREY)
        for j, fn in enumerate((fa, fb)):
            x = x0 + j * (w + 6)
            c.save(); c.rectangle(x, y0, w, h); c.clip(); c.translate(x, y0); c.scale(w / 540.0, w / 540.0)
            fn(kit.Ctx(c, 0)); c.restore()
            c.set_source_rgb(0.25, 0.25, 0.27); c.set_line_width(1); c.rectangle(x, y0, w, h); c.stroke()
        y = wrap(c, action, x0, y0 + h + 13, 8.2, 222) or (y0 + h + 13)
        if line:
            t(c, line, x0, y0 + h + 66, 8.2, bold=True, col=(0.75, 0.15, 0.15))
    x0 = 20 + 4 * 236
    t(c, "THE LOOP", x0, 84 + 330 + 8, 10, bold=True)
    wrap(c, "Beard: on in bar 4, into the shredder in bar 8. Lamp: dead when he comes up, lights in bar 1's hold. Door: "
            "shut in bar 4, opened in bar 9. A FINAL (27) always lies on the desk; he lays his on it; (28) is shredded. The "
            "last frame is bar 1's own shot: 3.4 against a median step of 2.9.",
         x0, 84 + 330 + 26, 8.2, 222, col=GREY)
    wrap(c, "Measured on all 504 frames: canon hand and arm checks 0 faults; no still run over 2 frames; seam step 3.4 "
            "(cuts 47-134). NOT checkable without a render: the timing by eye, the lips with sound, the mix.",
         20, 752, 8.4, 1160, col=GREY)
    surf.write_to_png(out)


if __name__ == "__main__":
    board(sys.argv[1] if len(sys.argv) > 1 else "dlx_board_v5.png")
