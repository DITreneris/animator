"""Opt-in adapters for the parent animator checkout. No source path changes at import."""
from .core import stage
from .ink import local


class Project:
    """The host supplies its own src directory on PYTHONPATH. Use once per process."""
    def __init__(self, *, initialize=True, boil=0):
        import kit
        import canon_enforce
        import client_ps
        import da_cups
        if initialize:
            canon_enforce.setup()
        else:
            canon_enforce.require()
        self.kit, self.client, self.cups = kit, client_ps, da_cups
        self.boil = boil

    def ctx(self, c):
        return self.kit.Ctx(c, self.boil)

    def mug(self, c, x, y, s, handle):
        self.cups.mug(self.ctx(c), x, y, s, handle=handle, kind="mustard")

    def booth(self, c, seat_y):
        self.client.booth_room(self.ctx(c), 540, 960, seat_y,
                               700 if seat_y == 760 else 425)

    def print_on_booth(self, c):
        self.client.handprint(self.ctx(c), 430, 610, 1.6, .2)

    def booth_table(self, c):
        self.client.table(self.ctx(c), 540, 700)


# Reuse only the active image of the existing display in First Search.
INSERT_ORIGINS = {"4.5": (40, 300), "8.2": (40, 260)}


def on_air(target, shot="4.5", *, actors=None, fry_height=0):
    """Call after the existing screen and before its foreground props."""
    c = getattr(target, "c", target)
    if shot not in INSERT_ORIGINS:
        raise ValueError(f"unknown First Search insert {shot}")
    x, y = INSERT_ORIGINS[shot]
    with local(c, x, y):
        marks = stage("broadcast", fry_height=fry_height).draw(c, actors=actors)
    return {k: (x+u, y+v) for k,(u,v) in marks.items()}
