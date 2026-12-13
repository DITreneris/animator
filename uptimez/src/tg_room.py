"""Raises for Everyone v5, W1 (Tomas 13 Dec: "w1"): the party in the canon office.

The room is the canon's (DITreneris/uptimez the-blueprint/set-16x9.md, lock v3; bp_set.py is byte-identical in
animator, checked by tg5_regress), drawn piece by piece in draw()'s order the way Day One v4 does
(day1_bp_layers.back), minus what arrives in later episodes (STORYLINE.md): the 0 FOUND poster (ep 8), the OUR FIRST
CLIENT portrait, the ARCHIVE shredder (ep 9), Mom and her desk things, the taped plan. Episode 3's own: the HR robot
(this film), the Thanksgiving garland, the THANKFUL banner and the party table in front of the counter.

Scale (Day One's, day1_bp_room.scale): Don is 221 tall at the canon's front plane (feet y 500), smaller with depth
toward the horizon at y 37. The party stands at the canon's zone-B depth (feet y 452), so one canon unit is
1 / 0.5596 film units, and Don's feet (film 560, 786) sit on the canon floor at (XD, 452).

The canon's props are never moved for a shot (the set rule); a sign half in frame is fixed by the camera.
enable() / disable() swap tg_set.wall (v4's plain wall and its UPTIMEZ INC. card) and nothing else.
SIGNS records, per frame, every wall sign's rectangle on screen for the sign check (G3)."""
import math

import kit

DON_FEET = (560.0, 786.0)       # tg_sb: X["don"], DON_FEET
DEPTH = 452.0                   # the canon's zone-B feet line (Day One's Don)
SC_DON = 221.0 / 354.0 * (DEPTH - 37.0) / (500.0 - 37.0)
S = 1.0 / SC_DON                # film units per canon unit (1.787)
XD = [420.0]                    # the canon x under Don's feet: every wall sign whole or out in every shot (sign check, 13 Dec)
_SAVED = {}
SIGNS = []                      # (name, (x0, y0, x1, y1) device) for the frame being drawn

# the canon's wall signs (bp_set.draw's arguments), canon units: name -> (draw, rect)
def _signs():
    import bp_set as bs
    import fs_set as fs
    return [("UPTIMEZ FIND screen", lambda k: (fs.screen(k, "query", 148, 48, 136, 72), blank_query(k, 148, 48, 136, 72)),
             (148, 48, 284, 120)),
            ("UPTIMEZ INC. logo", bs._logo, (330, 18, 330 + 40 * 6.2, 58)),
            ("clock", lambda k: bs._clock(k, 612, 118), (590, 96, 634, 140)),
            ("board", lambda k: bs._board(k, 668, 88), (668, 88, 748, 150)),
            ("CCTV", lambda k: bs._cctv(k, 756, 100), (748, 92, 786, 124)),
            ("BEST BOSS", lambda k: bs._certificate(k, 796, 96), (796, 96, 846, 136))]


_EXT = {}


def _extent(name, fn):
    """The sign's ink, measured once (canon units): drawn alone on a recording surface."""
    if name not in _EXT:
        import cairo
        r = cairo.RecordingSurface(cairo.CONTENT_COLOR_ALPHA, None)
        fn(kit.Ctx(cairo.Context(r), 0))
        x, y, w, h = r.ink_extents()
        _EXT[name] = (x, y, x + w, y + h)
    return _EXT[name]


def blank_query(k, x, y, w, h):
    """Day One v4's (day1_bp_layers.blank_query, not importable here: it moves the process into the uptimez checkout):
    before the Client the search box is empty, the cursor at its start."""
    from kit import INK
    c = k.c
    sc = w / 150.0
    bx, by, bw, bh = x + 8 * sc, y + 21 * sc, w - 16 * sc, 18 * sc
    c.set_source_rgb(1, 1, 1); c.rectangle(bx + 1.2, by + 1.2, bw - 2.4, bh - 2.4); c.fill()
    c.set_source_rgb(*INK); c.rectangle(bx + 6 * sc, by + 3 * sc, 1.6 * sc, 12 * sc); c.fill()


FICUS_DX = [-52.0]                                   # canon units (v5 only; bp_set's ficus at x 188 is untouched)
FICUS_ALPHA = [0.82]


def to_canon(c):
    c.translate(*DON_FEET); c.scale(S, S); c.translate(-XD[0], -DEPTH)


def wall(k):
    """The canon room behind the party (tg_set.wall's place in tg_set.set_dressing)."""
    import bp_set as bs
    import set_ob as st
    c = k.c
    SIGNS.clear()
    c.save()
    to_canon(c)
    saved = st.DOOR
    st.DOOR = (18, bs.F - 214, 116, 214)
    try:
        x0, w = bs._span()
        c.set_source_rgb(*bs.WALL); c.rectangle(x0 - 600, -600, w + 1200, bs.F + 600); c.fill()
        bs._wall_band(k)
        c.set_source_rgb(*bs.FLOOR_C); c.rectangle(x0 - 600, bs.F, w + 1200, 600); c.fill()
        bs._floor(k)
        bs._ambience(k)
        st.door(k, 0.85)
        bs._glass_cool(k)
        if bs.DOOR_BLINDS[0]:
            bs.blinds.draw(k, st.DOOR, bs.DOOR_BLINDS[0], tone=bs._day_tone, seed=4900, cord=2)
        bs._mat(k)
        c.save(); c.translate(FICUS_DX[0], 0)        # 13 Dec review P2: its leaves grew out of Sofía's head in s4b/s8d/s10c
        c.push_group()
        bs._ficus(k)
        c.pop_group_to_source(); c.paint_with_alpha(FICUS_ALPHA[0])   # a touch less contrast: it sits further back
        c.restore()
        for name, fn, _r in _signs():
            fn(k)
            rx0, ry0, rx1, ry1 = _extent(name, fn)
            pts = [c.user_to_device(px, py) for px, py in ((rx0, ry0), (rx1, ry0), (rx1, ry1), (rx0, ry1))]
            SIGNS.append((name, (min(p[0] for p in pts), min(p[1] for p in pts),
                                 max(p[0] for p in pts), max(p[1] for p in pts))))
        bs._office_glass(k)
        bs._ceo_door(k)
        bs._counter(k)
    finally:
        st.DOOR = saved
        c.restore()


def sign_faults(W=540, H=960, scale=1.0, extra=()):
    """G3: a sign is whole in the frame or out of it. Returns the signs cut by the frame's edge."""
    out = []
    for name, (x0, y0, x1, y1) in list(SIGNS) + list(extra):
        x0, y0, x1, y1 = (v / scale for v in (x0, y0, x1, y1))
        inside = x0 >= 0 and y0 >= 0 and x1 <= W and y1 <= H
        outside = x1 <= 0 or y1 <= 0 or x0 >= W or y0 >= H
        if not inside and not outside:
            out.append("%s cut by the frame (%.0f, %.0f, %.0f, %.0f)" % (name, x0, y0, x1, y1))
    return out


def enable():
    if _SAVED:
        return
    import tg_set as ts
    _SAVED["wall"] = ts.wall
    ts.wall = wall


def disable():
    if not _SAVED:
        return
    import tg_set as ts
    ts.wall = _SAVED.pop("wall")
    SIGNS.clear()
