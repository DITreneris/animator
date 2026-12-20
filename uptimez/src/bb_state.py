"""THE BIG BANG (episode 17): one STATE per shot, and a gate (process v1.2 §7 V4.2; 20 Dec, Tomas: "darom").

Outside audit 2 found the page, the Client and the room changing between shots with nothing causing it. Here each
shot's state is written once, in story order, and every change has the shot that causes it (CAUSE). The board draws
from this table (`page`, `client`, `room`, `don`), and `gate(drawn)` fails a shot whose drawing says otherwise.

  page    offer (Don reads the OFFER) · signed (from 7.1: the same page, signed; it drifts onto the throne in 9.1)
  client  oil (D-V4-1, Tomas 20 Dec: B, the E14 garage look in every shot, the terrace takes included) · oil+soot
  room    whole · blown (from 8.1)
  don     there · shoes (from 9.2: his shoes on his mark)

  python3 bb_state.py          ->  prints the table, runs the planted faults (must fail), writes the state sheet
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.join(HERE, "..", "the-big-bang")
ORDER = ["1.1a", "1.1b", "1.2", "1.3", "2.1", "2.2", "2.3", "2.4", "3.1", "3.1i", "3.2", "3.3", "4.1", "5.1", "5.2",
         "5.3", "5.4", "5.5", "6.2", "6.3", "7.1", "7.2", "7.3", "8.1", "8.2", "8.3", "9.1", "9.2", "9.3", "9.4", "9.5",
         "10.1", "10.2"]
# the shot that changes a state, and to what (story order); nothing else may change it
CAUSE = {"7.1": {"page": "signed"},                    # Don signs
         "8.1": {"room": "blown", "client": "oil+soot", "don": "gone"},   # the bang
         "9.2": {"don": "shoes"}}
START = {"page": "offer", "client": "oil", "room": "whole", "don": "there"}
# where a thing is not in the picture, its state is not checked
SHOWS = {"page": {"2.3", "2.4", "5.3", "5.4", "7.1", "7.2", "9.1"},
         "client": {"1.1a", "1.2", "1.3", "2.2", "2.3", "2.4", "3.1", "5.1", "6.2", "8.3", "10.2"},
         "room": {"8.3", "9.1", "9.2", "9.3", "9.4", "9.5"},
         "don": {"2.1", "2.2", "2.3", "2.4", "3.1", "5.3", "5.4", "7.1", "7.2", "9.2"}}
# the terrace (1.x, 10.2) is outside the room: the Client there is not marked by the bang (the concept: "both clean"
# of the room's soot; his oil is his own) -> his state on the terrace is "oil" at the start and at the end
TERRACE = {"1.1a", "1.1b", "1.2", "1.3", "10.1", "10.2"}


def table():
    st, out = dict(START), {}
    for sid in ORDER:
        st.update(CAUSE.get(sid, {}))
        row = dict(st)
        if sid in TERRACE:
            row["client"] = "oil"
        if sid == "7.1":
            row["page"] = "signing"
        out[sid] = row
    return out


def gate(drawn):
    """drawn: shot -> {thing: state as drawn}. Returns the faults (a thing shown in a state the table does not give)."""
    want, faults = table(), []
    for sid, d in drawn.items():
        for thing, val in d.items():
            if sid in SHOWS.get(thing, ()) and want[sid][thing] != val:
                faults.append((sid, thing, "drawn %s, the story says %s" % (val, want[sid][thing])))
    return faults


def selftest():
    """planted: 7.2 with an unsigned OFFER after 7.1; the Client clean in 2.3; 9.5 in a whole room"""
    bad = {"7.2": {"page": "offer"}, "2.3": {"client": "clean"}, "9.5": {"room": "whole"}}
    f = gate(bad)
    assert len(f) == 3, f
    good = {"7.2": {"page": "signed"}, "2.3": {"client": "oil"}, "9.5": {"room": "blown"}}
    assert not gate(good), gate(good)
    return True


def sheet(drawn, path):
    from PIL import Image, ImageDraw
    want = table()
    f = {(s, t) for s, t, _ in gate(drawn)}
    rows = [s for s in ORDER]
    W, H = 760, 26 + 18 * len(rows)
    im = Image.new("RGB", (W, H), (248, 246, 240)); d = ImageDraw.Draw(im)
    cols = ["shot", "page", "client", "room", "don"]
    for i, c in enumerate(cols):
        d.text((10 + i * 150, 6), c.upper(), fill=0)
    for j, sid in enumerate(rows):
        y = 26 + j * 18
        d.text((10, y), sid, fill=0)
        for i, thing in enumerate(cols[1:]):
            shown = sid in SHOWS[thing]
            val = want[sid][thing]
            col = (190, 30, 30) if (sid, thing) in f else ((20, 20, 20) if shown else (170, 170, 170))
            txt = val + ("" if shown else " (not shown)")
            if (sid, thing) in f:
                txt += "  FAIL: drawn " + drawn[sid][thing]
            d.text((10 + (i + 1) * 150, y), txt, fill=col)
        if sid in CAUSE:
            d.text((W - 90, y), "<- cause", fill=(30, 90, 200))
    im.save(path)
    return path


if __name__ == "__main__":
    print("selftest", selftest())
    for sid, row in table().items():
        print(sid, row)
