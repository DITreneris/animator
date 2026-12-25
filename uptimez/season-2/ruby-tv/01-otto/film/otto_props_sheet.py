from otto_props import *
def blank(): return np.full((H, W, 3), (229, 235, 237), np.uint8)
def funeral():
    g = np.zeros((H, W, 3), np.uint8); g[:] = (104, 92, 88); g = ink(g, lambda c: [(c.rectangle(x, 262, 150, 900), c.set_source_rgb(.45, .47, .52), c.fill()) for x in (60, 470, 880)])
    f = put(put(g, clean(nf("benny_09-16.jpg", 5)), 1.55, 830, 560), cutout(hurt()), .86, 340, 290); f = ink(f, lambda c: (coffin2(c, 1030), flowers(c, 700, 1040, .92), tears(c, ((775, 775), (895, 805)))))[..., :3]; q = cv2.cvtColor(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR); return live_(ting(cv2.addWeighted(f, .5, q, .5, 0), 455, 775, 70))
live_ = lambda im: lampb(head(im[..., :3]))[..., :3]
if __name__ == '__main__':
    ru = cv2.warpAffine(lib("R01"), np.float32([[1, 0, 0], [0, 1, 236]]), (W, H))[..., :3]; F = funeral()
    A = [("Coffin B", ink(blank(), lambda c: (coffin2(c, 700), flowers(c, 700, 710, .92)))[..., :3]), ("In the shot", F), ("With its caption", cap(F, "VOICE", "smiling at funerals,")[..., :3]), ("Lens: the hit", live_(glass2(ru, stage=1))), ("Lens: whole", live_(glass2(ru, stage=3)))]
    S = [("%d. %s" % (i + 1, n), live_(ceiling(k))) for i, (n, k) in enumerate((("Fall", "fall"), ("Contact", "contact"), ("Smash", "smash"), ("Crumble", "crumble"), ("Smile, as if nothing", "smile")))]
    w, h = 450, 800; o = []; ft = lambda z: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", z)
    for row in (A, S):
        r = np.full((h + 290, 5 * (w + 20) + 20, 3), 255, np.uint8)
        for i, (n, im) in enumerate(row): x = 20 + i * (w + 20); r[60:60 + h, x:x + w] = cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA); r[874:874 + 213, x + 165:x + 285] = cv2.resize(im, (120, 213), interpolation=cv2.INTER_AREA)
        p = Image.fromarray(r[..., ::-1]); d = ImageDraw.Draw(p); [d.text((20 + i * (w + 20), 16), n, fill=(20, 18, 20), font=ft(27)) for i, (n, _) in enumerate(row)]; o.append(np.array(p)[..., ::-1])
    cv2.imwrite(OUT + '/Ruby_TV_1_Otto_props.png', np.vstack(o)); [cv2.imwrite(OUT + '/q_%s.jpg' % k.split(':')[-1].strip().split(' ')[0 if k[0] != 'L' else -1].strip('.'), v) for k, v in A + S]; print('ok')
