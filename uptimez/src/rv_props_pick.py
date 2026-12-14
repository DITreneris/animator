"""Approved. (E16): the props pick sheet, 14 Dec. Tomas, after cameras v3 "tinka": the props are picked from the repo,
as much reuse as possible. One row per prop the board needs, the candidates the repo already draws side by side,
each tagged with its film and whether that film was approved. Nothing here is used by the board yet; the picks go into
rv_set_bp / rv_props after Tomas chooses.

  python3 rv_props_pick.py   ->  ../the-review/rv_props_pick_v1.png
"""
import os, math, traceback
import cairo
import numpy as np
from PIL import Image, ImageDraw, ImageFont

import kit

EP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "the-review")
TILE = (250, 250)
BG = (238, 230, 214)


def _render(fn, box=900):
    """Draw fn(k) around (box/2, box*0.75) on a transparent surface; return the drawing cropped to its ink, or the error."""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, box, box)
    c = cairo.Context(s)
    k = kit.Ctx(c, 0)
    try:
        fn(k, box / 2, box * 0.75)
    except Exception as e:                                      # shown on the tile, never hidden
        return None, f"{type(e).__name__}: {e}"[:60]
    s.flush()
    a = np.ndarray((box, box, 4), np.uint8, s.get_data())
    ys, xs = np.nonzero(a[:, :, 3] > 10)
    if len(xs) == 0:
        return None, "drew nothing"
    rgba = a[:, :, [2, 1, 0, 3]].copy()
    im = Image.fromarray(rgba, "RGBA").crop((xs.min() - 4, ys.min() - 4, xs.max() + 5, ys.max() + 5))
    return im, None


# ---- the candidates (label, source, status, draw(k, x, y)) -----------------------------------------------------------
def _c_folding(k, x, y):
    import rv_props as p; p.folding_chair(k, x, y, s=0.9)


def _c_bc_chair(k, x, y):
    import bc_set as b
    k.c.save(); k.c.translate(x - (b.POS["chair"]), y - b.FEET); b.chair(k); k.c.restore()


def _c_fs_chair(k, x, y):
    import fs_storyboard as f; f._chair(k, x, y - 120, s=1.0)


def _c_stool(k, x, y):
    import pm_ps as p; p.stool(k, x, y, 1.0)


def _c_washer(k, x, y):
    import rv_props as p; p.washer(k, x, y, s=3.0)


def _c_wedge(k, x, y):
    import pt_loop as p; p.printout(k, x, y, 0.0, s=0.5, flat=0.25)


def _c_bill(k, x, y):
    import on4_lying as o; o.bill(k, x, y, 0.0, s=2.0)


def _c_report(unfurl):
    def d(k, x, y):
        import rv_props as p; p.report(k, x, y - 120, s=1.0, unfurl=unfurl)
    return d


def _c_printout(k, x, y):
    import pt_loop as p; p.printout(k, x, y - 60, -0.06, s=1.0)


def _c_invoice(k, x, y):
    import rv_props as p; p.invoice(k, x, y - 70, s=1.2)


def _c_visitor_invoice(k, x, y):
    import dh_poses as d
    d.visitor_invoice(k, x, y, 0.55, big=True)


def _c_screen(kind):
    def d(k, x, y):
        import rv_props as p; p.screen(k, x, y - 80, 60, kind)
    return d


def _c_tg_words(state):
    def d(k, x, y):
        import robot_tg as r
        k.c.save(); k.c.translate(x, y - 80); k.c.scale(2.2, 2.2); r.screen(k, state); k.c.restore()
    return d


def _c_visor(kind):
    def d(k, x, y):
        import robot_ps as r; r.visor_icon(k, x, y - 80, 60, kind)
    return d


def _c_gauge(needle):
    def d(k, x, y):
        import rv_props as p; p.gauge(k, x, y, 1.6, needle=needle)
    return d


def _c_machine(state):
    def d(k, x, y):
        import dh_props as p; p.coffee_machine(k, x, y, s=0.9, state=state)
    return d


def _c_steam_rv(k, x, y):
    import rv_layouts as L
    k.c.save(); k.c.set_source_rgb(0.3, 0.3, 0.32); k.c.rectangle(x - 30, y - 20, 60, 20); k.c.fill(); k.c.restore()
    L.steam(k, x, y - 24)


def _c_steam_on(k, x, y):
    import on_film as o
    k.c.save(); k.c.set_source_rgb(0.3, 0.3, 0.32); k.c.rectangle(x - 30, y - 20, 60, 20); k.c.fill(); k.c.restore()
    o.steam(k.c, 0.4, x, y - 24)


def _c_steam_on4(k, x, y):
    import on4_weather as o
    k.c.save(); k.c.set_source_rgb(0.3, 0.3, 0.32); k.c.rectangle(x - 30, y - 20, 60, 20); k.c.fill(); k.c.restore()
    o.steam(k.c, x, y - 24, 0.7, s=1.4)


def _c_mug(k, x, y):
    import da_cups as m; m.mug(k, x, y, 1.6)


ROWS = [
    ("Father's chair (sits, wobbles: \"Executive.\")", [
        ("A rv_props.folding_chair", "E16 own, never approved", _c_folding),
        ("B bc_set.chair", "The Best Candidate (approved): the candidate's chair", _c_bc_chair),
        ("C fs_storyboard._chair", "front desk (approved): office chair, castors", _c_fs_chair),
        ("D pm_ps.stool", "Pick a Side (E14): two-step stool", _c_stool),
    ]),
    ("Under the short leg (the fix)", [
        ("A rv_props.washer", "E16 own, never approved", _c_washer),
        ("B pt_loop.printout, folded", "Prompt Telephone (canon room)", _c_wedge),
        ("C on4_lying.bill", "Office Noir 4: a banknote", _c_bill),
    ]),
    ("The report (folded, then unfurled)", [
        ("A rv_props.report folded", "E16 own", _c_report(0.0)),
        ("A' rv_props.report unfurled", "E16 own", _c_report(1.0)),
        ("B pt_loop.printout", "Prompt Telephone (canon room)", _c_printout),
    ]),
    ("The $80 invoice", [
        ("A rv_props.invoice", "E16 own", _c_invoice),
        ("B dh_poses.visitor_invoice", "Daddy's Home (approved): the same $80, callback", _c_visitor_invoice),
    ]),
    ("The robot's screens", [
        ("A rv_props.screen", "E16 own: word fills the face", _c_screen("NOTED.")),
        ("A rv_props.screen", "E16 own", _c_screen("HUMAN APPROVAL REQUIRED")),
        ("B robot_tg words", "Raises for Everyone (canon room)", _c_tg_words("accurate")),
        ("C robot_ps.visor_icon", "E14/E15 robot: pictogram", _c_visor("barrier")),
    ]),
    ("Coffee machine and its panel", [
        ("A dh_props.coffee_machine ok", "Daddy's Home (approved), on the set now", _c_machine("ok")),
        ("A dh_props.coffee_machine broken", "Daddy's Home (approved)", _c_machine("broken")),
        ("B rv_props.gauge", "E16 own: needle green → red", _c_gauge("red")),
    ]),
    ("The steam", [
        ("A rv_layouts.steam", "E16 own", _c_steam_rv),
        ("B on_film.steam", "The Onboarding (approved)", _c_steam_on),
    ]),
    ("Locked (reused, nothing to pick)", [
        ("tape: ps_set.tape_line", "Pick a Side (E14)", None),
        ("throne: dh_props.ceo_chair", "Daddy's Home (E12)", None),
        ("tag: rv_props.review_tag", "as E15's REVIEW ticket", None),
        ("mug: da_cups.mug", "The Double Agent (E15)", _c_mug),
    ]),
]


PT = {"B pt_loop.printout, folded", "B pt_loop.printout"}        # pt_loop pins its own canon edition: own process
TMP = "/tmp/rv_pick"


def pass_pt():
    os.makedirs(TMP, exist_ok=True)
    import pt_loop  # noqa: F401  (sets its edition first)
    for _, cands in ROWS:
        for lab, _, fn in cands:
            if lab in PT:
                im, err = _render(fn)
                if im is not None:
                    im.save(os.path.join(TMP, lab.replace(" ", "_").replace(",", "") + ".png"))
                else:
                    print("FAIL", lab, err)


def sheet(out):
    import subprocess, sys
    subprocess.run([sys.executable, os.path.abspath(__file__), "pt"], check=True)
    import rv_board3 as b3
    b3.install()
    cols = max(len(r[1]) for r in ROWS)
    lw = 260
    W = 20 + lw + cols * (TILE[0] + 16)
    H = 70 + len(ROWS) * (TILE[1] + 70)
    S = Image.new("RGB", (W, H), (246, 244, 238))
    d = ImageDraw.Draw(S)
    try:
        fb = ImageFont.truetype("DejaVuSans-Bold.ttf", 18); f = ImageFont.truetype("DejaVuSans.ttf", 13)
        fh = ImageFont.truetype("DejaVuSans-Bold.ttf", 15)
    except OSError:
        fb = f = fh = ImageFont.load_default()
    d.text((20, 18), "APPROVED. (E16) props pick v1: what the repo already draws, per prop · pick one letter per row",
           fill=(0, 0, 0), font=fb)
    log = []
    for i, (name, cands) in enumerate(ROWS):
        y0 = 60 + i * (TILE[1] + 70)
        import textwrap
        for j, ln in enumerate(textwrap.wrap(name, 26)):
            d.text((20, y0 + 20 + j * 20), ln, fill=(0, 0, 0), font=fh)
        for j, (lab, src, fn) in enumerate(cands):
            x0 = 20 + lw + j * (TILE[0] + 16)
            d.rectangle((x0, y0, x0 + TILE[0], y0 + TILE[1]), fill=BG)
            if lab in PT:
                pth = os.path.join(TMP, lab.replace(" ", "_").replace(",", "") + ".png")
                im, err = (Image.open(pth), None) if os.path.exists(pth) else (None, "pt pass failed")
            if fn is not None:
                if lab not in PT:
                    im, err = _render(fn)
                if im is None:
                    d.text((x0 + 8, y0 + 110), err, fill=(170, 30, 30), font=f); log.append((lab, err))
                else:
                    sc = min((TILE[0] - 20) / im.width, (TILE[1] - 20) / im.height, 1.6)
                    im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))))
                    S.paste(im, (x0 + (TILE[0] - im.width) // 2, y0 + (TILE[1] - im.height) // 2), im)
            else:
                d.text((x0 + 8, y0 + 110), "as on the set (rv_set_bp_v1)", fill=(90, 90, 90), font=f)
            d.text((x0, y0 + TILE[1] + 6), lab[:34], fill=(0, 0, 0), font=fh)
            for jj, ln in enumerate(textwrap.wrap(src, 36)[:2]):
                d.text((x0, y0 + TILE[1] + 26 + jj * 16), ln, fill=(70, 70, 70), font=f)
    S.save(out)
    print("wrote", out)
    for l in log:
        print("FAIL", *l)


if __name__ == "__main__":
    import sys
    if sys.argv[1:] == ["pt"]:
        pass_pt(); raise SystemExit
    sheet(os.path.join(EP, "rv_props_pick_v1.png"))
