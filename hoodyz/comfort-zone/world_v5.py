"""Comfort Zone (Hoodyz) - the world, v5 (29 Nov, TV frame 0 audit, Tomas ok): the diagram's label COMFORT ZONE is written
INSIDE the circle, on the rug's front under the sofa (whole and readable in the sofa shots: "the line is the episode, not
decoration"); the chalked motto LEAVE YOUR / COMFORT ZONE! stays on the cold floor at the line, shown only while he says it.
world_v4.py untouched."""
import cairo
from world_v4 import *                                                   # noqa: F401,F403
import world_v4 as _V4

RX_, RY_, RSZ = 300, GL + 72, 50

def label(c, motto=0.0):
    txt(c, 'COMFORT ZONE', RX_, RY_, RSZ, CHALK, lw=6)                    # on the rug, inside the line
    if motto > 0:
        c.push_group()
        txt(c, 'LEAVE YOUR', LX, L1Y, LSZ, GOLD, lw=5); txt(c, 'COMFORT ZONE!', LX + 5, L2Y, LSZ, GOLD, lw=5)
        c.pop_group_to_source(); c.paint_with_alpha(motto)

def island(c, glow=1.0, motto=0.0):
    _V4.label, keep = (lambda c_, m_=0.0: None), _V4.label
    try: _V4.island(c, glow, 0.0)
    finally: _V4.label = keep
    label(c, motto)
