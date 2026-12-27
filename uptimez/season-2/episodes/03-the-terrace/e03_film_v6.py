"""E03 v6, 34 s, 510 drawings: v5 with everybody's lines, their lips on the takes and a caption under the speaker.  python3 e03_film_v6.py <dir> [shots] | list"""
import e03_film_v5 as V5
from e03_film_v5 import *
CU = [("1", 9), ("2", 14), ("lens", 24), ("dive", 9), ("date", 17), ("enter", 26), ("sit", 31), ("flirt", 18), ("busy", 15), ("4", 24), ("ins", 14), ("5", 10), ("6", 24), ("8", 11), ("8b", 13), ("drop", 6), ("9", 8), ("10", 27), ("off", 45), ("12", 21), ("13", 25), ("14", 9), ("trio", 30), ("sign", 22), ("leave", 32), ("16", 26)]
a_ = 0; C_ = []
for n_, k_ in CU: C_.append((n_, a_, k_)); a_ += k_
assert a_ == 510, a_
M.CUTS[:] = C_
NEW = {"perfect": ("Perfect.", "lens", 10), "interrupting": ("Am I interrupting?", "enter", 9), "signature": ("Just one signature, boss.", "sit", 6), "dinner": ("Or dinner.", "flirt", 5), "busy": ("I'm busy.", "busy", 2), "oops": ("Oops.", "8b", 3), "anything": ("Anything for you.", "sign", 4), "bestdate": ("Best date ever!", "leave", 2)}
M.SAY.update(NEW); TALK_ = {M.SAY[n][1]: n for n in M.SAY}
for m_ in (F, V4.F): m_.TALK.clear(); m_.TALK.update(TALK_)
WHO = {"sofia": ((.87, .13, .15), (1., .62, .62)), "client": ((.80, .55, .42), (.86, .63, .50))}
def talk(im, name, d, who, cx, cy, w, box, skin):
    """the mouth of the one who speaks, on the take's sounds, in his or her own lips"""
    g = M.lipsrc(); keep = g["LIPC"], g["SHINE"], g["LINE_"]; g["LINE_"] = (.22, .11, .09) if who == "client" else g["LINE_"]; g["LIPC"], g["SHINE"] = WHO[who]; x0, y0, x1, y1 = box; z = im[y0:y1, x0:x1].reshape(-1, 3).astype(int); z = z[(z.max(1) > 120) & (z[:, 2] - z[:, 0] > 35) & (z[:, 1] > 100)]; sk = tuple(np.median(z, 0)[::-1] / 255.); p0 = M.px; M.px = lambda *a: sk; c_, e_ = M.track(name); i_ = 2 * (d - M.SAY[name][2]) + F.HALF[0]; k_ = M.code(name, d)[0]; P0 = g["POSE"][k_]
    at = lambda i: np.array(g["POSE"][c_[i] if 0 <= i < len(c_) else ""], float); lo = lambda i: float(e_[i]) if 0 <= i < len(e_) else 0.; q_ = .56 * at(i_) + .22 * at(i_ - 1) + .22 * at(i_ + 1); q_[3] *= .7 + .6 * lo(i_); q_[0] *= 1.03 - .08 * lo(i_); g["POSE"] = {**g["POSE"], k_: tuple(q_)}
    if not (k_ == "" and M.code(name, d)[1] < .08):
        rx, ry = (x1 - x0) / 2, (y1 - y0) / 2; im = mix(im, np.full_like(im, np.uint8([v * 255 for v in sk[::-1]])), ell((x0 + x1) / 2, (y0 + y1) / 2, rx * .92, ry * .92, rx * .22)); box = (int(cx - 4), int(cy - 3), int(cx + 4), int(cy + 3))
    try: return M.mouth(im, name, d, cx, cy, w, box, skin)
    finally: g["LIPC"], g["SHINE"], g["LINE_"] = keep; M.px = p0; g["POSE"] = {**g["POSE"], k_: P0}
def cap(im, name, d, head, mth, chin, pin, others=()): return M.bubble(im, "%s %d" % (M.SAY[name][1], d), M.SAY[name][0], head, mth, list(others), below=True, chin=chin, pin=pin) if M.said(name, d) else im
D0 = dict(DRAW)
def l_lens(d): im = D0["lens"](d); im = talk(im, "perfect", d, "client", 830, 772, 150, (702, 742, 944, 846), (830, 735)); return cap(im, "perfect", d, (830, 640, 190), (830, 800), (405, 428), (330, 450, 466, 502), [(690, 500, 150)])
def l_enter(d):
    im = D0["enter"](d); im = talk(im, "interrupting", d, "sofia", 140, 392, 64, (98, 372, 184, 422), (140, 428)); return cap(im, "interrupting", d, (125, 340, 122), (140, 400), (66, 217), (18, 238, 206, 316), [(465, 390, 130), (690, 370, 130)])
def l_sit(d):
    im = D0["sit"](d); im = talk(im, "signature", d, "sofia", 208, 628, 84, (148, 602, 262, 662), (208, 672)); return cap(im, "signature", d, (200, 560, 145), (208, 640), (100, 344), (18, 362, 194, 468), [(540, 510, 140), (985, 575, 130)])
fd_ = V5.flirtdoll
def talkdoll(d):
    im0, p, al, bg = fd_(); return im0, talk(p, "dinner", d, "sofia", *FM), al, bg
FM = (244, 672, 78, (188, 640, 302, 712), (238, 722))
def l_flirt(d):
    V5.flirtdoll = lambda: talkdoll(d)
    try: im = D0["flirt"](d)
    finally: V5.flirtdoll = fd_
    return cap(im, "dinner", d, (225, 560, 150), (235, 650), (118, 344), (34, 364, 204, 416), [(540, 510, 140), (985, 575, 130)])
def l_busy(d):
    """he hears "dinner" and answers her without looking away from Ruby"""
    im0, p, al, bg = fd_(); r = keys(d, (0, 7.6), (3, 6.6), (8, 6.6), (12, 1.5), (14, 1.)); w = np.clip((902 - YY) / 190, 0, 1); w = np.float32(w * w * (3 - 2 * w)); q, m = bend(p, (w, 215, 900, r, 0, 0)), bend(al, (w, 215, 900, r, 0, 0)).clip(0, 1); im = mix(bg, q, m * (YY < 905)); im = mix(im, im0, np.float32(YY >= 905)); im = dish(im, ID, 690, 1012, 1.); im = lay(im, ID, 688, 985, 300, -4); im = lid(im, EYK, bl(d, 13), px(im, 858, 640)); im = cam(im, *SG)
    im = talk(im, "busy", d, "client", 738, 716, 130, (640, 690, 838, 768), (738, 690)); return cap(im, "busy", d, (745, 610, 190), (738, 735), (375, 392), (296, 412, 460, 464), [(330, 480, 170)])
def l_8b(d): im = D0["8b"](d); im = talk(im, "oops", d, "sofia", 312, 736, 92, (238, 694, 374, 790), (312, 796)); return cap(im, "oops", d, (300, 640, 180), (312, 745), (150, 402), (100, 420, 200, 472), [(760, 540, 170)])
def l_sign(d): im = D0["sign"](min(d, 19)); im = talk(im, "anything", d, "client", 738, 716, 130, (640, 690, 838, 768), (738, 690)); return cap(im, "anything", d, (745, 610, 190), (738, 735), (375, 392), (258, 412, 466, 490), [(330, 480, 170)])
def l_leave(d):
    e = d if d < 3 else max(3, d - 12); im = D0["leave"](e); im = talk(im, "bestdate", d, "sofia", 140, 397, 74, (82, 360, 194, 440), (140, 443)) if e <= 3 else im; return cap(im, "bestdate", d, (125, 340, 122), (140, 405), (66, 217), (18, 238, 182, 316), [(465, 390, 130), (690, 370, 130)])
DRAW.update({"lens": l_lens, "enter": l_enter, "sit": l_sit, "flirt": l_flirt, "busy": l_busy, "8b": l_8b, "sign": l_sign, "leave": l_leave})
if __name__ == "__main__": [DRAW.pop(n) for n in list(DRAW) if n not in {c[0] for c in CU}]; F.main()
