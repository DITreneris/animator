"""THE BIG BANG (episode 17): Don's and the Client's hands in the board's medium shots, Gemini paints on our own work
frames (20 Dec; Tomas: "čia yra blogos rankos ir Don ir Client ... pagal geriausias praktikas", then "proceed").

The canon's way (uptimez docs/cast-pose-library-v1.md, "Two kinds of sheet"): a film still paints its own shot on a
work frame and cuts it out against the same frame drawn without the rig's hands (animator ctm_big_hands.py). The
library cells are references only. One prop, one hold, the whole film: the OFFER page is held the same way in every
shot (Don: both hands at its lower edge, chest high, the fingers on its front; Gemini's paper and hands are one cut-out,
as the canon's sheet_hold insert row of 15 Dec).

Jobs (hand-jobs table, 20 Dec):
  2.3  Client: holds the OFFER page out to Don in one hand (sheet_hold); the other hangs (quiet)
       Don: reads the OFFER page, two hands at its lower edge (sheet_hold x2)
  2.4  Client: both hands rest (quiet; the watch beat dropped for now: a new gesture needs its silhouette test)
       Don: as 2.3
  5.3  Don: the page in his left hand, the right index finger up (sheet_hold + point, raised)
  7.1  Don: signs: the page in his left hand, a pen in his right on it (sheet_hold + pinch)
  5.4, 7.2 use 2.3's Don (the same camera family) placed by his rig.

  python3 bb_board_hands.py work      ->  the-big-bang/gemini/hands_<sid>_work.png (+ _nohands, the cut-out's base)
  python3 bb_board_hands.py cut       ->  the-big-bang/gemini/hands_<sid>_cut.png from hands_<sid>_gemini.png
"""
import os
import sys

import numpy as np
from PIL import Image
from scipy import ndimage

import bb_talkboard as B
import bb_talkboard3 as T
import bb_shots as P

EP = B.EP
G = os.path.join(EP, "gemini")
SHOTS = ("2.3", "2.4", "5.3", "7.1")
NO_PAPER = [False]
NOHANDS = [False]
ORIG_KEY = [None]
# the arms in the job's pose (rig angles: upper, fore for the screen-left arm, then the screen-right), tried 20 Dec:
DON_HOLD = (-30, 80, 30, -80)            # the page at the belt, both hands at its lower corners, ~32 units apart
POSE = {("2.3", "Don"): DON_HOLD, ("2.4", "Don"): DON_HOLD, ("5.4", "Don"): DON_HOLD, ("7.2", "Don"): (-30, 80, 20, -95),     # 7.2: still the signing pose, the pen in hand (V4.3)
        ("5.3", "Don"): (-30, 80, 40, -150),          # the page in his left, the right index up by the shoulder
        ("7.1", "Don"): (-30, 80, 20, -95),           # the page in his left, the right (pen) on it
        ("2.3", "Client"): (-10, 5, 55, -20),
        ("5.1", "Don"): DON_HOLD}                     # continuity: the page held as in 2.4 (PAGE_51)         # the page held out toward Don; the other hand hangs
CUR = [None]
FACE_FN = [None]                         # opt-in (V4.5): who -> a face name for this key, or None for the default
# 2.4, the watch beat by the eyes (Tomas 20 Dec: A, after the silhouette test failed: both cold viewers read the raised
# arm as "holding a card or a phone"): his hand hangs with the watch on, his eyes go watch, Don, watch
CLIENT_LOOK = {("2.4", "watch"): (0.35, 1.0), ("2.4", "don"): (1, 0), ("2.4", "rattle"): (0.35, 1.0)}


def _ready():
    import speech
    speech.series_look()
    import bb_scenes as b
    b.times(); P.SCRIPT_CAM.update({s["id"]: s["cam"] for s in b.S})
    order = list(P.SH)
    for sid in order:
        k_ = order.index(sid)
        st = ("ok" if k_ < order.index("3.1i") else "amber" if k_ < order.index("5.5")
              else "red" if k_ < order.index("8.1") else "destroyed")
        B.MACHINE_STATE[sid] = st; P.MACHINE[sid] = st
    B.CAM_OVERRIDE.update(T.CAMS)
    import rv_set_bp as S
    import client_ps as cp

    def _don(x, f, pose="stand", look=(0, 0)):
        def d(k):
            import don_ps as dp
            p_ = POSE.get((CUR[0], "Don"), pose)
            fc = (FACE_FN[0] and FACE_FN[0]("Don")) or "neutral"
            if not NOHANDS[0]:
                return dp.don(k, x, f, 0.60, p_, fc, look)
            import kit as kk
            old = kk.HAND[0]; kk.HAND[0] = lambda *a, **kw: None       # inside people(): its hand is off too
            try:
                return dp.don(k, x, f, 0.60, p_, fc, look, hands=False)
            finally:
                kk.HAND[0] = old
        return d

    def _client(x, f, look=(0, 0)):
        def d(k):
            p_ = POSE.get((CUR[0], "Client"), "open")
            lk = CLIENT_LOOK.get((CUR[0], B.PHASE[0]), look)
            if not NOHANDS[0]:
                return cp.client(k, x, f, 0.52, pose=p_, look=lk)
            import kit as kk
            old = kk.HAND[0]; kk.HAND[0] = lambda *a, **kw: None
            try:
                return cp.client(k, x, f, 0.52, pose=p_, look=lk)
            finally:
                kk.HAND[0] = old
        return d
    S._don, S._client = _don, _client
    keep_hand = cp.hand

    def hand(*a, **kw):
        if NOHANDS[0]:
            return None
        return keep_hand(*a, **kw)
    cp.hand = hand
    keep = B.props

    def props(sid, heads):
        if NO_PAPER[0]:                      # the sketch pages and props off; the board's extras (2.4's rattle) stay
            def extra(c):
                for f_ in B.PROPS_EXTRA:
                    f_(c, sid, heads)
            return extra
        return keep(sid, heads)
    B.props = props


def frame(sid, hands):
    import ctm_big_hands as CB
    import contextlib
    NO_PAPER[0] = not hands; NOHANDS[0] = not hands; CUR[0] = sid
    with (contextlib.nullcontext() if hands else CB.no_hands()):
        img, heads, cam = (ORIG_KEY[0] or B.key_image)(sid)
    NO_PAPER[0] = False; NOHANDS[0] = False
    w, h = img.get_width(), img.get_height()
    a = np.ndarray((h, img.get_stride() // 4, 4), np.uint8, img.get_data())[:, :w, :3][..., ::-1].copy()
    return a, heads, cam


def work():
    _ready()
    os.makedirs(G, exist_ok=True)
    for sid in SHOTS:
        a, heads, cam = frame(sid, False)
        Image.fromarray(a).save(os.path.join(G, "hands_%s_work.png" % sid.replace(".", "_")))
        h_, _, _ = frame(sid, True)      # what Gemini is given: the rig's hands and the sketch page as the placement
        Image.fromarray(h_).resize((1080, 1920), Image.LANCZOS).save(os.path.join(G, "hands_%s_hint_1080.png" % sid.replace(".", "_")))
        print(sid, a.shape, cam, {k: v.get("hands") for k, v in heads.items()})


def cut(sid, boxes, tag="", th=30):
    """the paint minus the handless work frame, inside the hands' boxes (work px): hands and the page, one cut-out"""
    s_ = sid.replace(".", "_")
    base = np.asarray(Image.open(os.path.join(G, "hands_%s%s_work.png" % (s_, tag))).convert("RGB")).astype(np.int16)
    H, W = base.shape[:2]
    gem = np.asarray(Image.open(os.path.join(G, "hands_%s%s_gemini.png" % (s_, tag))).convert("RGB")
                     .resize((W, H), Image.LANCZOS)).astype(np.float32)
    bg = np.abs(gem - base).max(axis=2) < 24                              # tone match on what both share
    for ch in range(3):
        gs, ws = gem[..., ch][bg], base[..., ch][bg].astype(np.float32)
        a_ = ws.std() / max(1e-3, gs.std()); b_ = ws.mean() - a_ * gs.mean()
        gem[..., ch] = np.clip(a_ * gem[..., ch] + b_, 0, 255)
    d = np.abs(gem.astype(np.int16) - base).max(axis=2)
    box = np.zeros((H, W), bool)
    for x0, y0, x1, y1 in boxes:
        box[y0:y1, x0:x1] = True
    m = (d > th) & box
    for x0, y0, x1, y1 in (CW_SOLID.get(sid, []) if tag == "_cw" else []):
        m[y0:y1, x0:x1] = True                        # no opening: at 540 the page's ink line is 1-2 px and must stay
    lab, n = ndimage.label(m)
    sizes = ndimage.sum(m, lab, range(1, n + 1))
    m = np.isin(lab, [i + 1 for i, s2 in enumerate(sizes) if s2 > 40])
    m = ndimage.binary_fill_holes(ndimage.binary_closing(m, iterations=3))   # the white page on the white shirt:
    lab, n = ndimage.label(m)                                                 # its closed outline fills it
    sizes = ndimage.sum(m, lab, range(1, n + 1))
    m = np.isin(lab, [i + 1 for i, s2 in enumerate(sizes) if s2 > 300])
    m = ndimage.binary_dilation(m, iterations=1)
    al = ndimage.gaussian_filter(m.astype(np.float32), 0.8)
    rgba = np.dstack([gem.astype(np.uint8), (np.clip(al, 0, 1) * 255).astype(np.uint8)])
    p = os.path.join(G, "hands_%s%s_cut.png" % (s_, tag))
    Image.fromarray(rgba, "RGBA").save(p)
    return p


def cw_cut(sid):
    """the Client's hands from the "cw" paint, greased like the paints that drew grease, edges kept"""
    p = os.path.join(G, "hands_%s_cw_cut.png" % sid.replace(".", "_"))
    if not os.path.exists(p):
        cut(sid, CW_BOXES[sid], "_cw", th=CW_TH.get(sid, 30))
        im = Image.open(p).convert("RGBA")
        im = _plate(im, sid)
        for b_ in CW_BOXES[sid]:
            im = _grease(im, b_, seed=hash(sid) % 97)
        im.save(p)
    return Image.open(p).convert("RGBA")


BOXES = {"2.3": [(285, 515, 415, 665), (365, 650, 525, 800)],
         "2.4": [(185, 630, 295, 745), (365, 650, 525, 800)],
         "5.3": [(180, 350, 540, 760)],
         "7.1": [(140, 515, 345, 670)]}
DON_FROM = ("2.4", [(365, 650, 525, 800)])      # Don's two-hand hold, cut once, laid into 5.4 and 7.2 by the camera


def _don_cut():
    p = os.path.join(G, "hands_don_hold_cut.png")
    if not os.path.exists(p):
        q = cut(DON_FROM[0], DON_FROM[1]); os.replace(q, p); cut(DON_FROM[0], BOXES[DON_FROM[0]])
    return p


def don_page_cut():
    """continuity (20 Dec): 2.4's cut of Don's two hands on the page, repainted as the REPAIR $80 page (camera 2.4)"""
    rp = os.path.join(G, "hands_don_hold_repair_cut.png")
    if not os.path.exists(rp):
        cut_im = Image.open(_don_cut()).convert("RGBA")
        bg = Image.new("RGBA", cut_im.size, (120, 120, 120, 255)); bg.alpha_composite(cut_im)
        pg = _signed_page(bg, cut_im, sign=False, stamp=False, lines=PAGE_LINES).convert("RGBA")
        out = np.array(pg); out[..., 3] = np.asarray(cut_im)[..., 3]
        Image.fromarray(out).save(rp)
    return rp


# continuity (Tomas 20 Dec: "5.1: the page"): Don holds the $80 page in 5.1 too, not the red wad; his Gemini wad hands
# are taken out of the 5.1 cut and 2.4's page cut is laid on his hands at DON_HOLD
PAGE_51 = [True]
DON51_BOX = (330, 520, 540, 668)
DON_HANDS_24 = [None]


def _moved(path, cam1, cam2):
    """a 540 cut-out drawn under camera cam1, as camera cam2 would see it (the same world)"""
    im = Image.open(path)
    x1, y1, z1 = cam1; x2, y2, z2 = cam2
    k = z2 / z1
    # x2 = (x1s - 270) * k + 270 + (x1 - x2) * z2 ; the same in y with 480
    ox = 270 - 270 * k + (x1 - x2) * z2; oy = 480 - 480 * k + (y1 - y2) * z2
    out = im.transform(im.size, Image.AFFINE, (1 / k, 0, -ox / k, 0, 1 / k, -oy / k), Image.BICUBIC)
    return out


def install():
    """the board draws these shots with the rigs' hands off and the Gemini cut-outs laid in"""
    _ready()
    import cairo
    keep = B.key_image
    ORIG_KEY[0] = keep
    cuts = {sid: os.path.join(G, "hands_%s_cut.png" % sid.replace(".", "_")) for sid in BOXES}
    for sid in BOXES:
        if not os.path.exists(cuts[sid]):
            cut(sid, BOXES[sid])
    donc = _don_cut()

    def key_image(sid):
        if sid in BLOWN:
            surf, heads, cam = keep(sid)                        # the heads for the bubble; the picture is the paint
            im = Image.open(BLOWN[sid]).convert("RGB").resize((surf.get_width(), surf.get_height()), Image.LANCZOS)
            rgb = np.asarray(im)
            h, w = rgb.shape[:2]
            out = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
            buf = np.ndarray((h, out.get_stride() // 4, 4), np.uint8, out.get_data())
            buf[:, :w, 0] = rgb[..., 2]; buf[:, :w, 1] = rgb[..., 1]; buf[:, :w, 2] = rgb[..., 0]; buf[:, :w, 3] = 255
            out.mark_dirty()
            return out, heads, cam
        if NEW_ON[0] and (sid in NEW_BOXES or sid in FROM):
            return _new_key(sid)
        if sid not in POSE_SHOTS:
            return keep(sid)
        a, heads, cam = frame(sid, False)
        base = Image.fromarray(a).convert("RGBA")
        cut_im = None
        if sid in cuts:
            cut_im = Image.open(cuts[sid]).convert("RGBA")
            if CLIENT_OIL[0] and sid in CLIENT_BOX:
                cut_im = _oil(cut_im, CLIENT_BOX[sid])
            if CW_ON[0] and sid in CW_BOXES and sid in CLIENT_BOX:   # the first cut's Client hand and page go:
                a_ = np.asarray(cut_im).copy()                       # the cw cut brings both (no ghost page)
                x0, y0, x1, y1 = CLIENT_BOX[sid]
                a_[y0:y1, x0:x1, 3] = 0
                cut_im = Image.fromarray(a_, "RGBA")
            base.alpha_composite(cut_im)
            if CW_ON[0] and sid in CW_BOXES:
                base.alpha_composite(cw_cut(sid))
        elif sid == "7.2":                    # after signing: 7.1's hands, the page and the pen, under 7.2's camera
            cut_im = _moved(cuts["7.1"], T.CAMS["7.1"], cam)
            base.alpha_composite(cut_im)
        else:
            cut_im = _moved(donc, T.CAMS[DON_FROM[0]], cam)
            base.alpha_composite(cut_im)
        if PAGE_REPAIR[0]:
            if sid in CLIENT_PAGE:
                base = _signed_page(base, None, sign=False, stamp=False, lines=PAGE_LINES,
                                    box=CLIENT_BOX[sid]).convert("RGBA")
            base = _signed_page(base, cut_im, sign=False, stamp=sid in SIGNED, lines=PAGE_LINES).convert("RGBA")
        elif sid in SIGNED:
            base = _signed_page(base, cut_im, sign=False).convert("RGBA")   # 7.1 and 7.2: the pen's own signature
        if sid in CARDS:
            base.alpha_composite(Image.open(CARDS[sid][0]).convert("RGBA"), CARDS[sid][1])
        rgb = np.asarray(base.convert("RGB"))
        h, w = rgb.shape[:2]
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
        buf = np.ndarray((h, surf.get_stride() // 4, 4), np.uint8, surf.get_data())
        buf[:, :w, 0] = rgb[..., 2]; buf[:, :w, 1] = rgb[..., 1]; buf[:, :w, 2] = rgb[..., 0]; buf[:, :w, 3] = 255
        surf.mark_dirty()
        return surf, heads, cam
    def _new_key(sid):
        src, (dx, dy) = FROM.get(sid, (sid, (0, 0)))
        a, heads, cam = frame(sid, False)
        base = Image.fromarray(a).convert("RGBA")
        c_ = Image.open(new_cuts[src]).convert("RGBA")
        if dx or dy:
            c_ = c_.transform(c_.size, Image.AFFINE, (1, 0, -dx, 0, 1, -dy), Image.BICUBIC)
        if sid == "5.1" and PAGE_51[0]:
            a_ = np.asarray(c_).copy(); x0, y0, x1, y1 = DON51_BOX; a_[y0:y1, x0:x1, 3] = 0
            c_ = Image.fromarray(a_, "RGBA")
        base.alpha_composite(c_)
        if sid == "5.1" and PAGE_51[0]:
            if DON_HANDS_24[0] is None:
                DON_HANDS_24[0] = keep("2.4")[1]["Don"]["head"]
            h24 = np.array(DON_HANDS_24[0]); h51 = np.array(heads["Don"]["head"])
            pc = _moved(don_page_cut(), T.CAMS["2.4"], cam)
            ox, oy = (h51 - h24) * cam[2]
            pc = pc.transform(pc.size, Image.AFFINE, (1, 0, -ox, 0, 1, -oy), Image.BICUBIC)
            base.alpha_composite(pc)
        if CW_ON[0] and sid in CW_BOXES:
            base.alpha_composite(cw_cut(sid))
        if OCCLUDE_ON[0] and sid in OCCLUDE:                  # a prop nearer than the pasted person, drawn again over him
            base = _occlude(base, sid, cam)
        if sid in NEW_CLIENT_BOX:                             # the Client's own rig hands, from the hands-on key
            on = keep(sid)[0]
            w_, h_ = on.get_width(), on.get_height()
            arr = np.ndarray((h_, on.get_stride() // 4, 4), np.uint8, on.get_data())[:, :w_, :3][..., ::-1]
            on_im = Image.fromarray(arr.copy()).convert("RGBA")
            for b_ in NEW_CLIENT_BOX[sid]:
                base.paste(on_im.crop(b_), b_[:2])
        return _surf(base), heads, cam

    new_cuts = {}
    for sid, bx in NEW_BOXES.items():
        p = os.path.join(G, "hands_%s_cut.png" % sid.replace(".", "_"))
        if not os.path.exists(p):
            cut(sid, bx)
            if sid in RING_FIX:
                _move_ring(p, *RING_FIX[sid])
        new_cuts[sid] = p
    if HANDED_23[0]:                         # 20 Dec (Tomas: "Sheet already handed"): 2.3 is 2.4's picture (the same
        _k = key_image                       # camera): only Don holds the $80 page, the Client's arm hangs; no arm over
                                             # Don's face, no second sheet; the robot's line over it (OFF_FRAME card)
        def key_image(sid):
            if sid == "2.3":
                ph = B.PHASE[0]; B.PHASE[0] = "watch"
                try:
                    return _k("2.4")
                finally:
                    B.PHASE[0] = ph
            return _k(sid)
    B.key_image = key_image


def _surf(base):
    import cairo
    rgb = np.asarray(base.convert("RGB"))
    h, w = rgb.shape[:2]
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    buf = np.ndarray((h, surf.get_stride() // 4, 4), np.uint8, surf.get_data())
    buf[:, :w, 0] = rgb[..., 2]; buf[:, :w, 1] = rgb[..., 1]; buf[:, :w, 2] = rgb[..., 0]; buf[:, :w, 3] = 255
    surf.mark_dirty()
    return surf


def _plate(im, sid):
    """where the paint drew background over the rig's wider forearm, its background is a shade off ours (a ghost
    patch): any cut pixel within 35 of the clean plate (the shot drawn without the Client) takes the plate's pixel"""
    p = os.path.join(G, "hands_%s_cw_plate.png" % sid.replace(".", "_"))
    if sid == "1.3" or not os.path.exists(p):           # the roof's plate keeps him (tr_set's cast); nothing to fix there
        return im
    plate = np.asarray(Image.open(p).convert("RGB")).astype(int)
    a = np.asarray(im).copy()
    near = (np.abs(a[..., :3].astype(int) - plate).max(-1) < 52) & (a[..., 3] > 0) & (a[..., :3].astype(int).sum(-1) < 700) \
        & (a[..., 0].astype(int) - a[..., 2].astype(int) < 55)        # never the skin (warmer than the wall)
    a[near, :3] = plate[near]
    return Image.fromarray(a, "RGBA")


def _wall_tone(im, sid):
    """where the paint drew wall over the rig's wider forearm, its wall is a shade off ours (a ghost patch): those
    pixels take our wall's median colour"""
    s_ = sid.replace(".", "_")
    base = np.asarray(Image.open(os.path.join(G, "hands_%s_cw_work.png" % s_)).convert("RGB")).astype(float)
    a = np.asarray(im).astype(float).copy()
    for x0, y0, x1, y1 in CW_BOXES[sid]:
        r, b = a[y0:y1, x0:x1], base[max(0, y0 - 40):y1 + 40, max(0, x0 - 40):x1 + 40]
        beige = lambda q: ((q[..., :3].sum(-1) > 560) & (q[..., 0] >= q[..., 1]) & (q[..., 1] >= q[..., 2])
                           & (q[..., 0] - q[..., 2] > 18) & (q[..., 0] - q[..., 2] < 60))   # the wall: not the blinds' grey,
        bw = b[beige(b)]                                                                    # the page's white or the skin
        pw = (r[..., 3] > 0) & beige(r)
        if len(bw) > 50 and pw.sum() > 20:
            tgt = np.median(bw[:, :3], axis=0)
            r[pw, :3] = tgt
        a[y0:y1, x0:x1] = r
    return Image.fromarray(a.astype(np.uint8), "RGBA")


def _wrist(im, boxes):
    """the Client's painted hand meets the rig's forearm (Tomas: "nelygiai suklijuota"): the hand's skin and grease
    taken to the rig's own SKIN (median to median), and the paint's dark rim along the top of the hand dropped, so the
    forearm runs into the hand with no line and no change of tone"""
    import client_ob as co
    a = np.asarray(im).astype(float).copy()
    tgt = np.array(co.SKIN) * 255
    for x0, y0, x1, y1 in boxes:
        r = a[y0:y1, x0:x1]
        al = r[..., 3] > 128
        skin = al & (r[..., 0] > 170) & (r[..., 0] > r[..., 2] + 40)
        if skin.sum() > 20:
            k_ = tgt / np.median(r[skin][:, :3], axis=0)
            body = al & (r[..., :3].sum(-1) > 250)                     # skin and grease, not the ink
            r[body, :3] = np.clip(r[body, :3] * k_, 0, 255)
        above = np.zeros_like(al); above[3:] = al[:-3]                  # pixels whose 3-up is outside the hand
        top = al & ~above
        dark = top & (r[..., :3].sum(-1) < 300)
        r[ndimage.binary_dilation(dark, iterations=1) & al & (r[..., :3].sum(-1) < 330), 3] = 0
        a[y0:y1, x0:x1] = r
    return Image.fromarray(a.astype(np.uint8), "RGBA")


def _grease(im, box, seed=7):
    """a few soft oil smudges on the skin inside box (the client_ps oil colour), only where the cut-out is skin"""
    import random
    from PIL import ImageDraw, ImageFilter
    a = np.asarray(im).astype(int)
    x0, y0, x1, y1 = box
    r = a[y0:y1, x0:x1]
    skin = (r[..., 3] > 200) & (r[..., 0] > 170) & (r[..., 0] > r[..., 2] + 40)
    ys, xs = np.nonzero(skin)
    if len(xs) < 20:
        return im
    rnd = random.Random(seed)
    lay = Image.new("L", im.size, 0); d = ImageDraw.Draw(lay)
    for _ in range(5):
        i = rnd.randrange(len(xs)); cx, cy = xs[i] + x0, ys[i] + y0
        rx, ry = rnd.uniform(2.5, 5), rnd.uniform(2, 4)
        d.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill=rnd.randint(110, 170))
    lay = lay.filter(ImageFilter.GaussianBlur(1.2))
    m = np.zeros(im.size[::-1], bool); m[y0:y1, x0:x1] = skin
    al = np.asarray(lay).astype(float) / 255 * m
    out = a.astype(float)
    oil = np.array([0.21, 0.15, 0.11]) * 255
    out[..., :3] = out[..., :3] * (1 - al[..., None]) + oil * al[..., None]
    return Image.fromarray(out.astype(np.uint8), "RGBA")


def _move_ring(p, box, to):
    """the paint's ring (not skin, not ink) in box: filled with the hand's skin; a small clean ring (gold band, red
    stone, as 1.3's paint draws it) drawn on the finger at to"""
    from PIL import ImageDraw
    im = np.asarray(Image.open(p).convert("RGBA")).copy()
    x0, y0, x1, y1 = box
    sub = im[y0:y1, x0:x1].astype(int)
    r, g, b, a = sub[..., 0], sub[..., 1], sub[..., 2], sub[..., 3]
    skin = (a > 200) & (r > 215) & (g > 165) & (b > 130) & (r - b < 100)
    tint = (a > 100) & ~skin & (r + g + b > 150)          # in the ring's box: anything not skin and not the fingers' ink
    mask = np.zeros(im.shape[:2], np.uint8)
    mask[y0:y1, x0:x1] = ndimage.binary_dilation(tint, iterations=1) * 255
    import cv2
    rgb = cv2.inpaint(np.ascontiguousarray(im[..., :3]), mask, 2, cv2.INPAINT_TELEA)   # the finger round it fills in
    im = np.dstack([rgb, im[..., 3]])
    out = Image.fromarray(im, "RGBA")
    d = ImageDraw.Draw(out)
    cx, cy = to
    d.rectangle((cx - 2, cy - 1, cx + 2, cy + 1), fill=(214, 168, 52, 255))     # the band across the finger
    d.ellipse((cx - 1.5, cy - 2, cx + 1.5, cy + 1), fill=(170, 22, 30, 255))     # the stone
    out.save(p)


POSE_SHOTS = ("2.3", "2.4", "5.3", "5.4", "7.1", "7.2")
# V4.5b (20 Dec, Tomas: "don ir dad rankos ... pritaikom?" -> "darom"): Father's and Don's last rig hands, painted by
# Gemini on our own work frames (hint: the rig's hands; "redraw ONLY the hands") and cut as pixels. Canon rows:
# Father seated / standing, hands hanging: quiet; Don 5.1, both hands round the red wad at the belt: grab.
# In 1.3 and 5.1 the Client's hands go off with the rest: his own rig hands (oil, D-V4-1 B) are put back from the
# hands-on key (the paint's greasy hands, oiled again, read as hairy gloves).
NEW_BOXES = {"3.3": [(0, 400, 62, 515), (148, 400, 228, 505)],
             "1.3": [(18, 570, 78, 655), (140, 570, 200, 655), (233, 598, 298, 665), (440, 585, 503, 650)],
             "5.1": [(330, 520, 540, 668), (190, 425, 262, 495), (0, 440, 40, 505)]}
NEW_CLIENT_BOX = {}
CLIENT_HANDS = {"1.3": [(233, 598, 298, 665), (440, 585, 503, 650)], "5.1": [(190, 425, 262, 495), (0, 440, 40, 505)]}
# (Tomas: "pikselius sužiūrėk, nelygiai suklijuota"): the first paints were given black forearms, so their hands do
# not meet the rig's skin forearms. The Client's hands are painted again on hints with the skin forearms ("cw"), told
# to grow out of the forearm's end; cut from those, laid over the first cut.
CW_TH = {"2.3": 48}
CW_SOLID = {"1.3": [(236, 559, 302, 600)]}   # 1.3: the paint's forearm taken whole between the hem and the hand (the
                                             # rig's step at the old band is a few pixels: the cut's size filter drops them)     # 2.3: the paint lightened the wall where the hint's sketch page was; a ghost under 48 stays out
CW_BOXES = {"1.3": [(225, 535, 305, 670), (432, 575, 510, 660)],     # 1.3 left: the paint's whole forearm (the rig's
                                                                    # has a step at the old band)
            "5.1": [(180, 420, 270, 505), (0, 430, 48, 515)],
            "2.3": [(280, 470, 420, 670)],
            "2.4": [(175, 560, 300, 750)]}     # (Tomas: "nonconsistent"): every board Client hand is a paint's greasy skin, 5.1 too
# 1.3 (the roof, Tomas: "client ranku regresija"): the Client's hands are the paint's own, greasy skin as in the opening's
# Runway takes 1.1/1.2, not the rig's brown mittens
FROM = {"7.3": ("3.3", (0, 0)),                                    # the same camera, the same chair mark
        "3.2": ("3.3", (round((548 - 462) * 2.1), 0))}            # the chair at mark 1: the same camera, 86 world px right
RING_FIX = {"3.3": ((7, 479, 23, 497), (192, 474))}   # Gemini put the ring on his screen-left hand; the rig and 1.3 wear it
                                                    # on the screen-right one: moved there (patch box, new centre)
NEW_ON = [True]
# 20 Dec (the AI people test, both viewers: "the old man's chair overlaps the archive box" in 3.2): Father at chair mark
# 1 (548, BACK) is behind the ARCHIVE bin (550, its feet 503), but his pasted cut-out lay over it. The bin's own pixels,
# from the room alone in this camera, are laid again over him (its colours, not the wall or floor round it).
OCCLUDE_ON = [True]
OCCLUDE = {"3.2": (236, 580, 384, 800)}       # the bin's box at 540 in 3.2


def _occlude(base, sid, cam):
    import bb_talkboard as B_
    S_ = B_.S
    keep_, kv2, kst = S_.pam, S_.PROPS_V2[0], dict(S_.PROPS_STATE)
    S_.pam = lambda k: None
    S_.PROPS_V2[0] = True; S_.PROPS_STATE.update(chair="none", tag="TOMORROW")
    try:
        room = B_.P._still_with_cord(cam, sid)
    finally:
        S_.pam, S_.PROPS_V2[0] = keep_, kv2; S_.PROPS_STATE.clear(); S_.PROPS_STATE.update(kst)
    w_, h_ = room.get_width(), room.get_height()
    r = np.ndarray((h_, room.get_stride() // 4, 4), np.uint8, room.get_data())[:, :w_, :3][..., ::-1].astype(int)
    if (w_, h_) != base.size:
        r = np.asarray(Image.fromarray(r.astype(np.uint8)).resize(base.size, Image.LANCZOS)).astype(int)
    x0, y0, x1, y1 = OCCLUDE[sid]
    sc = base.size[0] / 540.0
    x0, y0, x1, y1 = [int(v * sc) for v in (x0, y0, x1, y1)]
    reg = r[y0:y1, x0:x1]
    beige = (reg[..., 0] > 150) & (reg[..., 0] - reg[..., 2] > 25) & (reg[..., 1] > 120)    # the wall and the floor
    yellow = (reg[..., 0] > 190) & (reg[..., 1] > 150) & (reg[..., 2] < 90)
    m = ~(beige | yellow)
    m = ndimage.binary_opening(m, iterations=1)
    lab, n = ndimage.label(m)
    if n:
        sz = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
        m = lab == (1 + int(np.argmax(sz)))
    m = ndimage.binary_fill_holes(m)
    out = np.asarray(base).copy()
    sub = out[y0:y1, x0:x1]
    sub[m, :3] = reg[m]
    return Image.fromarray(out, base.mode)
CW_ON = [True]
CLIENT_OIL = [True]          # D-V4-1 (Tomas 20 Dec: B): the Client's hands in the cut-outs as his E14 oil, not skin
CLIENT_BOX = {"2.3": (285, 480, 415, 665), "2.4": (185, 560, 295, 745)}
SIGNED = {"7.1", "7.2"}
BLOWN = {"9.5": os.path.join(G, "blown_9_5_flat.png")}   # V4.4: the room after the bang, painted by Gemini on the
# shot's own key (the throne untouched gold, REVIEW TOMORROW still on it, the robot happy; soot, debris, the DON tape burnt)
CARDS = {}                   # V4.3: sid -> (card png, (x, y)): the robot's unanswered SHUTDOWN? while Don signs             # V4.2: the page after 7.1 is the signed page (bb_state), not the OFFER


def _oil(im, box):
    """the skin inside box turned to the client_ps hand oil, its light and shade kept (the watch untouched)"""
    a = np.asarray(im).astype(float).copy()
    x0, y0, x1, y1 = box
    r = a[y0:y1, x0:x1]
    skin = (r[..., 0] > r[..., 1]) & (r[..., 1] > r[..., 2]) & (r[..., 0] - r[..., 2] > 40) & (r[..., :3].sum(-1) > 330) \
        & (r[..., 1] > 0.66 * r[..., 0])                     # not the page's red letters
    page = ndimage.binary_fill_holes(ndimage.binary_closing(r[..., :3].min(-1) > 215, iterations=3))
    page = ndimage.binary_opening(page, iterations=2)
    red = ndimage.binary_dilation((r[..., 0] > 150) & (r[..., 1] < 110), iterations=2)
    skin &= ~(page & red)                                     # on the page, its letters and their soft edge stay red
    rim = ndimage.binary_dilation(skin, iterations=2) & (r[..., 0] > r[..., 2] + 15) & (r[..., :3].sum(-1) > 200) & ~page
    skin |= rim                                               # off the page, the hand's soft edge goes with it
    if r.shape[-1] == 4:
        skin &= r[..., 3] > 0
    lum = r[..., :3].mean(-1) / 200.0
    oil = np.array([54, 31, 18], float)
    for i in range(3):
        ch = r[..., i]
        ch[skin] = np.clip(oil[i] * (0.75 + 0.6 * (lum[skin] - 0.8)) + 6, 0, 255)
    a[y0:y1, x0:x1] = r
    return Image.fromarray(a.astype(np.uint8), im.mode)


# 20 Dec (Tomas "A", after "kažkokia logika man neaiški"): the page is the Client's REPAIR quote for the machine, the
# unpaid $80 of the opening: the robot cannot spend money, so the repair waits for Don's approval while he reads it.
# Opt-in: PAGE_REPAIR[0] False draws the OFFER pages as before.
PAGE_REPAIR = [True]
HANDED_23 = [True]
PAGE_LINES = ("REPAIR", "$80")
CLIENT_PAGE = {"2.3"}                    # the Client's own sheet in his hand (the cw paint), in CLIENT_BOX


def _signed_page(base, cut_im, sign=True, stamp=True, lines=("OFFER", "UptimeZ"), box=None):
    """V4.3 (D-V4-2 A): the page in Don's hands is THE OFFER, signed: "OFFER UptimeZ" at its head, a red APPROVED stamp
    across it, his signature on the line. Painted only on the page's own pixels (its white and its old letters), so
    the fingers and the pen over it stay."""
    from PIL import ImageDraw, ImageFont
    a = np.asarray(base.convert("RGB")).astype(int)
    paper = (a.min(-1) > 215) & (a.max(-1) - a.min(-1) < 22)      # white and grey-neutral: not the pale skin
    letters = (a[..., 0] > 60) & (a[..., 1] < 150) & (a[..., 0] - a[..., 1] > 30)   # the red and its edge, not skin
    if PAGE_REPAIR[0]:                       # the old letters' pink edges too (green = blue there; skin has green > blue)
        letters |= (a[..., 0] - a[..., 1] > 12) & (np.abs(a[..., 1] - a[..., 2]) < 10) & (a[..., 0] > 150)
    if box is None:
        reg = np.asarray(cut_im)[..., 3] > 200
    else:
        reg = np.zeros(a.shape[:2], bool); reg[box[1]:box[3], box[0]:box[2]] = True
    pl = ndimage.binary_closing((paper | letters) & reg, iterations=2)
    pl = ndimage.binary_opening(pl, iterations=3)             # the sleeves' white cuffs come apart from the page
    lab, n = ndimage.label(pl)
    if not n:
        return base
    sz = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
    comp = lab == (1 + int(np.argmax(sz)))
    ys, xs = np.where(comp)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    comp = ndimage.binary_dilation(comp, iterations=3) & ((paper | letters) & reg)
    # the page drawn whole over its box, then what lies on its front put back: the fingers (skin) and the dark things
    # touching them (their outline, the pen)
    sk = (a[..., 0] > 195) & (a[..., 1] > 150) & (a[..., 2] > 115) & (a[..., 0] - a[..., 2] > 35) & ~paper
    sk = ndimage.binary_opening(sk, iterations=1)
    dark = a.max(-1) < 110
    if PAGE_REPAIR[0]:                       # holes of the fingers only: two hands and their outlines enclose old letters
        front = ndimage.binary_fill_holes(sk) | (dark & ndimage.binary_dilation(sk, iterations=5))
    else:
        front = ndimage.binary_fill_holes(sk | (dark & ndimage.binary_dilation(sk, iterations=5)))
    inner = np.zeros_like(comp); inner[y0:y1 + 1, x0:x1 + 1] = ndimage.binary_fill_holes(comp)[y0:y1 + 1, x0:x1 + 1]
    m = inner & ~front
    W_, H_ = x1 - x0 + 1, y1 - y0 + 1
    Z = 4
    lay = Image.new("RGB", (W_ * Z, H_ * Z), (250, 249, 244)); d = ImageDraw.Draw(lay)

    def font(px, bold=True):
        try:
            return ImageFont.truetype("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf", max(4, int(px)))
        except Exception:
            return None
    if lines[0] == "REPAIR":                                  # the repair quote: REPAIR and a big red $80, sized and
        rw = comp.sum(1); rw = rw[rw > 0]                     # centred on the page itself (its median row), not on the
        Wp = float(np.median(rw))                             # box, which a white cuff can widen
        rows = np.where(comp.any(1))[0]
        cx = float(np.median([np.where(comp[r])[0].mean() for r in rows])) - x0
        f1 = font(Wp * Z * 0.19); f3 = font(Wp * Z * 0.34)
        tw = d.textlength(lines[0], font=f1)
        d.text((cx * Z - tw / 2, H_ * Z * 0.06), lines[0], fill=(60, 60, 70), font=f1)
        tw = d.textlength(lines[1], font=f3)
        d.text((cx * Z - tw / 2, H_ * Z * 0.27), lines[1], fill=(200, 25, 25), font=f3)
        for k in range(3):                                    # a few grey lines of the quote
            yy = H_ * Z * (0.64 + 0.06 * k)
            d.line((cx * Z - Wp * Z * 0.32, yy, cx * Z + Wp * Z * (0.32 - 0.12 * k), yy), fill=(170, 170, 178), width=max(1, Z // 2))
    else:
        f1 = font(W_ * Z * 0.16)
        for i, t in enumerate(lines):
            tw = d.textlength(t, font=f1)
            d.text(((W_ * Z - tw) / 2, H_ * Z * (0.08 + 0.16 * i)), t, fill=(60, 60, 70), font=f1)
    sy = H_ * Z * 0.80                                         # the signature on its line
    pts = None if not sign else 0
    if sign:
        pts = [(W_ * Z * (0.30 + 0.40 * t / 10), sy + (H_ * Z * 0.03) * (1 if t % 2 else -1)) for t in range(11)]
        d.line(pts, fill=(35, 30, 60), width=max(1, Z))
    if not stamp:
        lay = lay.resize((W_, H_), Image.LANCZOS)
        out = np.asarray(base.convert("RGB")).copy()
        la = np.asarray(lay); mm = m[y0:y1 + 1, x0:x1 + 1]
        out[y0:y1 + 1, x0:x1 + 1][mm] = la[mm]
        out[inner & letters & ~ndimage.binary_dilation(sk, iterations=1) & ~m] = (250, 249, 244)   # old letters left
        return Image.fromarray(out)
    st = Image.new("RGBA", (int(W_ * Z * 0.70), int(H_ * Z * 0.17)), (0, 0, 0, 0)); ds = ImageDraw.Draw(st)
    f2 = font(W_ * Z * 0.115)
    ds.rounded_rectangle((2, 2, st.width - 3, st.height - 3), radius=Z * 2, outline=(200, 25, 25, 255), width=max(2, Z))
    tw = ds.textlength("APPROVED", font=f2)
    ds.text(((st.width - tw) / 2, st.height * 0.18), "APPROVED", fill=(200, 25, 25, 255), font=f2)
    st = st.rotate(14, expand=True, resample=Image.BICUBIC)
    lay = lay.convert("RGBA"); lay.alpha_composite(st, (int((W_ * Z - st.width) / 2), int(H_ * Z * 0.44)))
    lay = lay.convert("RGB").resize((W_, H_), Image.LANCZOS)
    out = np.asarray(base.convert("RGB")).copy()
    la = np.asarray(lay)
    mm = m[y0:y1 + 1, x0:x1 + 1]
    out[y0:y1 + 1, x0:x1 + 1][mm] = la[mm]
    if PAGE_REPAIR[0]:
        out[inner & letters & ~ndimage.binary_dilation(sk, iterations=1) & ~m] = (250, 249, 244)
    return Image.fromarray(out)


if __name__ == "__main__":
    if sys.argv[1:] == ["work"]:
        work()
