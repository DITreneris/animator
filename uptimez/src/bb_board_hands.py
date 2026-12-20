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
        ("2.3", "Client"): (-10, 5, 55, -20)}         # the page held out toward Don; the other hand hangs
CUR = [None]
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
            if not NOHANDS[0]:
                return dp.don(k, x, f, 0.60, p_, "neutral", look)
            import kit as kk
            old = kk.HAND[0]; kk.HAND[0] = lambda *a, **kw: None       # inside people(): its hand is off too
            try:
                return dp.don(k, x, f, 0.60, p_, "neutral", look, hands=False)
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


def cut(sid, boxes):
    """the paint minus the handless work frame, inside the hands' boxes (work px): hands and the page, one cut-out"""
    s_ = sid.replace(".", "_")
    base = np.asarray(Image.open(os.path.join(G, "hands_%s_work.png" % s_)).convert("RGB")).astype(np.int16)
    H, W = base.shape[:2]
    gem = np.asarray(Image.open(os.path.join(G, "hands_%s_gemini.png" % s_)).convert("RGB")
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
    m = (d > 30) & box                        # no opening: at 540 the page's ink line is 1-2 px and must stay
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
    p = os.path.join(G, "hands_%s_cut.png" % s_)
    Image.fromarray(rgba, "RGBA").save(p)
    return p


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
        if sid not in POSE_SHOTS:
            return keep(sid)
        a, heads, cam = frame(sid, False)
        base = Image.fromarray(a).convert("RGBA")
        cut_im = None
        if sid in cuts:
            cut_im = Image.open(cuts[sid]).convert("RGBA")
            if CLIENT_OIL[0] and sid in CLIENT_BOX:
                cut_im = _oil(cut_im, CLIENT_BOX[sid])
            base.alpha_composite(cut_im)
        elif sid == "7.2":                    # after signing: 7.1's hands, the page and the pen, under 7.2's camera
            cut_im = _moved(cuts["7.1"], T.CAMS["7.1"], cam)
            base.alpha_composite(cut_im)
        else:
            cut_im = _moved(donc, T.CAMS[DON_FROM[0]], cam)
            base.alpha_composite(cut_im)
        if sid in SIGNED:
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
    B.key_image = key_image


POSE_SHOTS = ("2.3", "2.4", "5.3", "5.4", "7.1", "7.2")
CLIENT_OIL = [True]          # D-V4-1 (Tomas 20 Dec: B): the Client's hands in the cut-outs as his E14 oil, not skin
CLIENT_BOX = {"2.3": (285, 480, 415, 665), "2.4": (185, 560, 295, 745)}
SIGNED = {"7.1", "7.2"}
BLOWN = {"9.5": os.path.join(G, "blown_9_5_gemini.png")}   # V4.4: the room after the bang, painted by Gemini on the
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


def _signed_page(base, cut_im, sign=True):
    """V4.3 (D-V4-2 A): the page in Don's hands is THE OFFER, signed: "OFFER UptimeZ" at its head, a red APPROVED stamp
    across it, his signature on the line. Painted only on the page's own pixels (its white and its old letters), so
    the fingers and the pen over it stay."""
    from PIL import ImageDraw, ImageFont
    a = np.asarray(base.convert("RGB")).astype(int)
    paper = (a.min(-1) > 215) & (a.max(-1) - a.min(-1) < 22)      # white and grey-neutral: not the pale skin
    letters = (a[..., 0] > 60) & (a[..., 1] < 150) & (a[..., 0] - a[..., 1] > 30)   # the red and its edge, not skin
    reg = np.asarray(cut_im)[..., 3] > 200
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
    f1 = font(W_ * Z * 0.16)
    for i, t in enumerate(("OFFER", "UptimeZ")):
        tw = d.textlength(t, font=f1)
        d.text(((W_ * Z - tw) / 2, H_ * Z * (0.08 + 0.16 * i)), t, fill=(60, 60, 70), font=f1)
    sy = H_ * Z * 0.80                                         # the signature on its line
    pts = None if not sign else 0
    if sign:
        pts = [(W_ * Z * (0.30 + 0.40 * t / 10), sy + (H_ * Z * 0.03) * (1 if t % 2 else -1)) for t in range(11)]
        d.line(pts, fill=(35, 30, 60), width=max(1, Z))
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
    return Image.fromarray(out)


if __name__ == "__main__":
    if sys.argv[1:] == ["work"]:
        work()
