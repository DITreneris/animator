"""Covers for "First Search" v39 (UptimeZ episode 10): three concepts, A / B / C, 1080x1920.

The picture is the film's own shot, drawn by fs_film39 at 1080 with a cover camera and no speech bubbles (rules-covers
1.9: the film's rigs, not a cropped 540 frame). It runs in a child process: fs_film39 patches shared modules on import
and must not share a process with anything else (lesson 283). The headline is thumb_ob_v3's yellow Lilita One title,
written out here for the same reason.

  A  100% SATISFIED.        the Client red with rage, Pam holding the taped plan    (the line the picture contradicts)
  B  YOUNG MAN.             Mom's wet thumb on Don's bump, Don in shock             (the gross-out)
  C  WHERE'S MY BLUEPRINT?  Don frozen in shock at the shredder                     (the guilt)

Usage: python3 thumb_fs_v39.py OUTDIR          (needs the same env as fs_film39: PYTHONPATH with kokoro_onnx)
       python3 thumb_fs_v39.py --grab SHOT FRAME CX CY Z OUT.png
"""
import os
import sys
import shutil
import subprocess
import cairo

HERE = os.path.dirname(os.path.abspath(__file__))
INK = (0.10, 0.09, 0.11)
YELLOW = ((1.00, 0.94, 0.40), (1.00, 0.85, 0.10), (0.97, 0.70, 0.04))    # thumb_bc_v4.YELLOW

# name: (shot, frame at 1080, cover camera cx, cy, zoom, headline). The title's place is the standard's, not the cover's.
COVERS = {
    "A": ("R2", 20, 398, 666, 2.04, "100% SATISFIED."),     # hands: canon_hands_a
    "B": ("O4", 12, 514, 650, 2.5, "YOUNG MAN."),
    "C": ("I", 20, 455, 654, 3.2, "WHERE'S MY BLUEPRINT?"),
}


def canon_hands_a(F):
    """Cover A only (20 Dec, Tomas: "blogai su visom rankom"): the hands drawn by the canon's rows, not the film's.
      the Client  client_hands (Gemini): ctm_big_hands.install(), his "stand" pose draws the cut-out's two hands
      Pam         board_two: the taped plan in front of her chest, a clutch on each upper corner (hands_v6.board_two)
    The film's own fury shot (v39, "Lieka") is not changed: this runs only in the cover's child process."""
    import math
    import canon_enforce as ch
    import ctm_big_hands as bh
    import hands_v6 as h6
    import pam_bc as pb
    import acts_ob as ac
    import fs_storyboard as sb
    import fs_film4 as f4
    ch.setup(); ch.job("board_two")
    bh.install()

    def show(k, furious):
        def ex(k_, o):
            c = k_.c
            ps = sb.D("pam", 1.25)
            px, pf = PAM_X, F.F + 44
            sb.fd.shadow(k_, px, pf + 2, 40)
            pw = F.PLS34 * (f4._PLAN[0][3] - f4._PLAN[0][1]) if f4._PLAN[0] else 110.0
            ph = F.PLS34 * (f4._PLAN[0][4] - f4._PLAN[0][2]) if f4._PLAN[0] else 70.0
            cx, cy = px + PLAN_DX * ps, pf - PLAN_UP * ps + ph / 2    # its top edge at her chest
            w = HAND_W * ps
            corners = [(cx + side * (pw / 2 - 0.42 * w), cy - ph / 2) for side in (-1, 1)]
            hands = tuple(((hx - px) / ps, (hy - pf) / ps) for hx, hy in corners)
            with bh.no_hands():
                ac.pam(k_, px, pf, ps, "stand", look=(-1, -0.1), hands=hands)
            h6.board_two(k_, cx, cy, pw, ph, 0.0, w, pb.SKIN, pb.SKIN, lambda kk: f4.wrong_plan(kk, cx, cy, F.PLS34))
            sb.AVOID.append((cx - pw / 2 - 4, cy - ph / 2 - 4, cx + pw / 2 + 4, cy + ph / 2 + 4))
            if furious:                                                   # the film's red head, as _show19 draws it
                hx, hy = o["client"]["head"]
                r = 50 * 0.52
                c.set_source_rgba(0.90, 0.10, 0.10, 0.30)
                c.new_path(); c.arc(hx, hy, r * 1.05, 0, 2 * math.pi); c.fill()
                c.set_source_rgb(0.85, 0.10, 0.12); c.set_line_width(3); c.set_line_cap(1)
                vx, vy = hx - 14, hy - r - 4
                for a in range(4):
                    ang = a * math.pi / 2 + 0.4
                    c.new_path(); c.arc(vx + 7 * math.cos(ang), vy + 7 * math.sin(ang), 5, ang + 2.2, ang + 4.1); c.stroke()
        sb.scene(k, cl=dict(x4=True, x=336, feet=F.F + 10, face="suspicious" if furious else "dawning",
                            look=(1, 0.0) if furious else (1, 0.15), pose="stand"),
                 pm=False, mm=False, sf=False, dn=False, rb=False, counter_plan=False, extra=ex)
    F._show19 = show
    F.blink_at = lambda *a, **kw: False                   # a still: no one caught mid-blink (Pam's shut lids, 20 Dec)


PAM_X, PLAN_DX, PLAN_UP, HAND_W = 458, 0.0, 198.0, 15.0


def grab(shot, frame, cam, out, hands=False):
    """One frame of fs_film39's shot at 1080x1920, bubbles off, every drawing of the shot under the cover camera."""
    os.chdir(HERE)
    sys.path.insert(0, HERE)
    import fs_film39 as F
    F.ONLY.clear(); F.ONLY.add(shot)
    F.NOBUB.update({"CLIENT", "DON", "MOM", "ROBOT", "SOFIA", "PAM", "PAM+SOFIA"})
    F.CUSTOM_BUB.clear()
    if hands:
        canon_hands_a(F)
    keys = {d for name, beats in F.LIST if name == shot for (_b, d, _l, _t) in beats}

    class Locked(dict):                                   # build() writes its own cameras; ours wins for this shot
        def __setitem__(s, k, v):
            dict.__setitem__(s, k, cam if k in keys else v)

        def update(s, *a, **kw):
            for k, v in dict(*a, **kw).items():
                s[k] = v

        def get(s, k, d=None):
            return cam if k in keys else dict.get(s, k, d)
    F.CAMD = Locked(F.CAMD)
    for k in keys:
        F.CAMD[k] = cam
    tmp = "/tmp/thumb_fs_v39"
    os.makedirs(tmp, exist_ok=True)
    if "--flag" in sys.argv:                              # the picture gate's pass: every canon hand in magenta
        import canon_picture as cp
        with cp.flagged():
            F.build(tmp, 2)
    else:
        F.build(tmp, 2)
    shutil.copy("/tmp/fs_film39_1080/f%05d.png" % frame, out)


# The UptimeZ cover title standard (20 Dec, after the v39 review): one size, one place, no shrinking to fit.
T_SIZE = 140            # Lilita One: cap height 99 px at 1080
T_LW = 18               # outline 9 px outside the letter (thumb_ob_v3 was 24; hc_v12's soft gold title is 18)
T_TOP = 280             # top of the first line's outline
T_MAXW = 840            # widest line, outline included
T_GAP = 14              # between the outlines of two lines
T_CX = 540              # centred: the button rail starts at y 760 (speech_gate.RAIL), the title ends by y 530
T_LINES = 2
CAP = 99


def title_lines(c, words):
    """Greedy break at T_MAXW at the fixed size; never shrinks. A title that needs a third line fails the gate."""
    c.select_font_face("Lilita One"); c.set_font_size(T_SIZE)
    lines, cur = [], ""
    for w in words.split():
        t = (cur + " " + w).strip()
        if cur and c.text_extents(t).width + T_LW > T_MAXW:
            lines.append(cur); cur = w
        else:
            cur = t
    lines.append(cur)
    return lines


def title_box(n):
    """(top, bottom) of the title's outline, n lines."""
    return T_TOP, T_TOP + n * (CAP + T_LW) + (n - 1) * T_GAP


def headline_yellow(c, words):
    """thumb_ob_v3's yellow title (gradient, light top edge, drop), set to the standard: returns the lines' boxes."""
    lines = title_lines(c, words)
    boxes = []
    for i, txt in enumerate(lines):
        e = c.text_extents(txt)
        top = T_TOP + T_LW / 2 + i * (CAP + T_LW + T_GAP)
        y = top + CAP
        x = T_CX - e.width / 2 - e.x_bearing
        bot = top + CAP
        c.move_to(x + 7, y + 9); c.text_path(txt); c.set_source_rgba(0, 0, 0, 0.30); c.fill()
        c.move_to(x, y); c.text_path(txt)
        c.set_source_rgb(*INK); c.set_line_width(T_LW); c.set_line_join(1); c.stroke_preserve()
        g = cairo.LinearGradient(0, top, 0, bot)
        g.add_color_stop_rgb(0.0, *YELLOW[0]); g.add_color_stop_rgb(0.45, *YELLOW[1]); g.add_color_stop_rgb(1.0, *YELLOW[2])
        c.set_source(g); c.fill()
        c.save(); c.move_to(x, y); c.text_path(txt); c.clip()
        c.set_source_rgba(1, 0.97, 0.85, 0.55); c.rectangle(x - 10, top - 4, e.width + 20, CAP * 0.16); c.fill()
        c.restore()
        boxes.append((x + e.x_bearing - T_LW / 2, top - T_LW / 2, x + e.x_bearing + e.width + T_LW / 2, bot + T_LW / 2))
    return lines, boxes


HANDS = {"A"}                                            # covers whose hands are the canon's rows (canon_hands_a)


def cover(name, out_dir):
    shot, frame, cx, cy, z, words = COVERS[name]
    pic = os.path.join(out_dir, "_pic_%s.png" % name)
    subprocess.run([sys.executable, os.path.abspath(__file__), "--grab", shot, str(frame), str(cx), str(cy), str(z), pic]
                   + (["--hands"] if name in HANDS else []),
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    surf = cairo.ImageSurface.create_from_png(pic)
    c = cairo.Context(surf)
    lines, boxes = headline_yellow(c, words)
    p = os.path.join(out_dir, "fs_cover_v39_%s.png" % name)
    surf.write_to_png(p)
    res = gate(name, pic, p, words, lines, boxes)
    os.remove(pic)
    return p, res


def gate(name, pic, out, words, lines, boxes):
    """The cover gate (rules-covers 1-2, measured): returns [(check, pass, value)]. Emotion, conflict, object and
    the faces' reactions are read by eye on the 120 px strip; everything measurable is measured here."""
    import numpy as np
    from PIL import Image
    im = Image.open(out); a = np.asarray(Image.open(pic).convert("RGB")).astype(int)
    x0 = min(b[0] for b in boxes); x1 = max(b[2] for b in boxes); top, bot = title_box(len(lines))
    wall = np.median(a[top:bot, int(x0):int(x1)].reshape(-1, 3), axis=0)
    diff = np.abs(a - wall).max(axis=2) > 40
    behind = diff[top - 24:bot + 24, int(x0) - 24:int(x1) + 24].mean()
    rows = np.nonzero(diff[int(bot):, int(x0) - 30:int(x1) + 30].sum(axis=1) > 3)[0]
    gap = int(rows[0]) if len(rows) else 999
    small = np.asarray(im.convert("RGB").resize((120, 213), Image.LANCZOS)).astype(float) / 255
    mx, mn = small.max(2), small.min(2); sat = (mx - mn) / np.maximum(mx, 1e-6)
    r, g_, b = small[..., 0], small[..., 1], small[..., 2]
    hue = np.where(mx == r, ((g_ - b) / np.maximum(mx - mn, 1e-6)) % 6, np.where(mx == g_, (b - r) / np.maximum(mx - mn, 1e-6) + 2,
                   (r - g_) / np.maximum(mx - mn, 1e-6) + 4)) * 60
    ok = sat > 0.30
    bins = {"warm": ok & ((hue < 70) | (hue >= 330)), "green": ok & (hue >= 70) & (hue < 170),
            "blue": ok & (hue >= 170) & (hue < 260), "purple": ok & (hue >= 260) & (hue < 330)}
    big = max(bins, key=lambda k: bins[k].sum())
    n = len(words.split())
    return [
        ("size 1080x1920", im.size == (1080, 1920), "%dx%d, %d KB" % (im.size + (os.path.getsize(out) // 1024,))),
        ("headline 2-4 words", 2 <= n <= 4, "%d words" % n),
        ("<= %d lines at the fixed size" % T_LINES, len(lines) <= T_LINES, " / ".join(lines)),
        ("widest line <= %d px" % T_MAXW, x1 - x0 <= T_MAXW + 1, "%d px" % (x1 - x0)),
        ("title top y %d, inside the grid crop" % T_TOP, top >= 240 and bot <= 1680, "y %d-%d" % (top, bot)),
        ("plain wall behind the title", behind < 0.01, "%.1f %% not wall" % (100 * behind)),
        ("gap title to picture 30-90 px", 30 <= gap <= 90, "%d px (more: empty wall, faces too small)" % gap),
        ("title at 120 px >= 10 px tall", CAP * 120 / 1080 >= 10, "%.1f px" % (CAP * 120 / 1080)),
        ("biggest colour at 120 px not green", big != "green", "%s (green %.0f %% of colour)" % (
            big, 100 * bins["green"].sum() / max(1, sum(v.sum() for v in bins.values())))),
    ]


def checks(paths, out):
    from PIL import Image, ImageDraw
    old = Image.open(os.path.join(HERE, "../first-search/fs_thumbs_v14.png")).convert("RGB")
    n = len(paths)
    sh = Image.new("RGB", (n * 380 + 20, 1300), "white"); d = ImageDraw.Draw(sh)
    for i, (name, p) in enumerate(paths):
        im = Image.open(p).convert("RGB"); x = 10 + i * 380
        sh.paste(im.resize((360, 640), Image.LANCZOS), (x, 0)); d.text((x, 644), "%s full (1/3)" % name, fill="black")
        g = im.crop((0, 240, 1080, 1680)).resize((240, 320), Image.LANCZOS)
        sh.paste(g, (x, 670)); d.text((x, 994), "grid crop 1080x1440", fill="black")
        sh.paste(im.resize((120, 213), Image.LANCZOS), (x + 250, 670)); d.text((x + 250, 886), "120 px", fill="black")
        a = Image.new("RGB", (1080, 1920), (0, 0, 0)); d2 = ImageDraw.Draw(a)
        a.paste(im)
        for r in ((0, 0, 1080, 240), (0, 1680, 1080, 1920), (940, 760, 1080, 1720)):
            d2.rectangle(r, outline=(230, 30, 30), width=8)
        sh.paste(a.resize((150, 267), Image.LANCZOS), (x, 1012)); d.text((x + 156, 1012), "app controls", fill="black")
    o = old.resize((240, int(old.size[1] * 240 / old.size[0])), Image.LANCZOS)
    sh.paste(o, (sh.size[0] - 250, 1150 - o.size[1])); d.text((sh.size[0] - 250, 1155), "old (v14 3-up, 240 px)", fill="black")
    sh.save(out)


def selftest():
    """Plants: each check must fail on its own fault (CLAUDE.md: validate a check on a known failure first)."""
    import numpy as np
    from PIL import Image
    tmp = "/tmp/thumb_fs_v39_plant"; os.makedirs(tmp, exist_ok=True)
    wall = np.full((1920, 1080, 3), (232, 221, 196), np.uint8)
    busy = wall.copy(); busy[300:500:6] = 0; busy[560:] = (40, 160, 60)
    far = wall.copy(); far[800:] = (200, 60, 40)
    for nm, arr in (("busy", busy), ("far", far)):
        Image.fromarray(arr).save(os.path.join(tmp, nm + ".png"))
    out = {}
    for nm, words in (("busy", "ONE TWO THREE FOUR FIVE SIX SEVEN EIGHT NINE TEN ELEVEN"), ("far", "YOUNG MAN.")):
        surf = cairo.ImageSurface.create_from_png(os.path.join(tmp, nm + ".png")); c = cairo.Context(surf)
        lines, boxes = headline_yellow(c, words)
        surf.write_to_png(os.path.join(tmp, nm + "_t.png"))
        out[nm] = {k: ok for k, ok, _ in gate(nm, os.path.join(tmp, nm + ".png"), os.path.join(tmp, nm + "_t.png"), words, lines, boxes)}
    want = [("busy", "headline 2-4 words"), ("busy", "<= %d lines at the fixed size" % T_LINES), ("busy", "plain wall behind the title"),
            ("busy", "biggest colour at 120 px not green"), ("far", "gap title to picture 30-90 px")]
    bad = [w for w in want if out[w[0]][w[1]]]
    print("selftest", "FAIL: passed a plant: %s" % bad if bad else "ok: every plant caught")
    return not bad


if __name__ == "__main__":
    if sys.argv[1] == "--selftest":
        sys.exit(0 if selftest() else 1)
    if sys.argv[1] == "--grab":
        s, f, cx, cy, z, o = sys.argv[2:8]
        grab(s, int(f), (float(cx), float(cy), float(z)), o, hands="--hands" in sys.argv)
        sys.exit(0)
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    names = sys.argv[2:] or list(COVERS)
    done = []
    for n in names:
        p, res = cover(n, out)
        done.append((n, p)); print("wrote", p)
        for chk, ok, v in res:
            print("  %-4s %-40s %s" % ("ok" if ok else "FAIL", chk, v))
    checks(done, os.path.join(out, "fs_cover_v39_checks.png")); print("wrote checks")

