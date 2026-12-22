"""MMR v6 H1 turning (21 Dec, Tomas: "sugeneruosiu 16 judesiu, kad suktusi"): the hug hand in 2b, one Gemini cut per
even 2b frame F0..F30 (poses/H1/H1_rot16_gemini.jpg, painted on H1_rot16_work.png, cell 1 = the approved H1 as its
model), so the hand turns with the rocking pig. Each cell is the frame's fixed box (290, 1215)-(530, 1455) at 512/240.
A frame uses the cell of the nearest even frame at or below it (F31 on: F30's), moved by its own wrist's offset from
that cell frame's wrist (the pull moves the pig after F30).

  python3 h1_rot.py      builds poses/H1/rot16/cut_NN.png + rot16.json (the wrist per cell frame) and a 4x look sheet
"""
import os, sys, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, 'poses', 'H1'); R = os.path.join(D, 'rot16')
SK = np.array([252, 220, 190]); NAVY = np.array([22, 32, 58]); PINK = np.array([255, 155, 178])


def wrists():
    """Each cell frame's wrist (master px and frame px), from 2b's own motion, every frame in order (the arm solve follows)."""
    sys.path.insert(0, os.path.join(HERE, '..', 'part1')); import shot2b as T
    import g2, g4, s6_strip as S6
    J = json.load(open(os.path.join(D, 'H1_rot16_work.json'))); c0 = T.cam(); z, cx, cy = g4.clamp_cam(*c0)
    g2.PREV_POSE[0] = None; S6.BETA_OUT[0] = None; out = {}
    for f in range(0, max(J['frames']) + 1):
        mo, ex, eye = T.motion(f); g2.ROBOT_EYE[0] = eye; g2.BILL_SINK[0] = mo.pop('sink', 0) if mo else 0; g2.HUG_HAND[0] = {}
        try: g4.master(lambda: g2.panel_A('slot', expr=ex, mo=mo)); wr = g2.HUG_HAND[0]['wr']
        finally: g2.HUG_HAND[0] = None; g2.ROBOT_EYE[0] = None; g2.BILL_SINK[0] = 0
        if f in J['frames']: out[f] = dict(master=wr, frame=g4.cam(wr, z, cx, cy))
    return out


def build():
    import cv2
    from PIL import Image
    os.makedirs(R, exist_ok=True)
    J = json.load(open(os.path.join(D, 'H1_rot16_work.json'))); C = J['cell']; bx = J['box_in_frame']; k = C / (bx[2] - bx[0])
    G = np.array(Image.open(os.path.join(D, 'H1_rot16_gemini.jpg')).convert('RGB').resize((4 * C, 4 * C), Image.LANCZOS))
    Wk = np.array(Image.open(os.path.join(D, 'H1_rot16_work.png')).convert('RGB'))
    WR = wrists(); meta = {}
    for i, f in enumerate(J['frames']):
        x, y = (i % 4) * C, (i // 4) * C; g = G[y:y + C, x:x + C]; w = Wk[y:y + C, x:x + C]
        s = (np.abs(g.astype(int) - SK).sum(2) < 70).astype(np.uint8); s[:8] = 0; s[:, :8] = 0; s[-8:] = 0; s[:, -8:] = 0
        n, lab, st, _ = cv2.connectedComponentsWithStats(s); hand = np.zeros_like(s)
        if n > 1: hand[lab == 1 + np.argmax(st[1:, 4])] = 1                                  # the one hand
        m = cv2.dilate(hand, np.ones((37, 37), np.uint8))                                    # skin + its full ink outline
        wx, wy = ((WR[f]['frame'][0] - bx[0]) * k, (WR[f]['frame'][1] - bx[1]) * k)            # the wrist in the cell
        yy, xx = np.mgrid[0:C, 0:C]
        cuff = (np.abs(w.astype(int) - NAVY).sum(2) < 30) & ((xx - wx) ** 2 + (yy - wy) ** 2 < (62 * k / 2) ** 2); m[cuff] = 0
        a = cv2.GaussianBlur(m.astype(np.float32), (5, 5), 0); a[np.abs(g.astype(int) - PINK).sum(2) < 45] = 0
        Image.fromarray(np.dstack([g, (a * 255).astype(np.uint8)]), 'RGBA').save(os.path.join(R, 'cut_%02d.png' % f))
        meta[f] = dict(wrist_frame=WR[f]['frame'])
    json.dump(dict(frames=J['frames'], box=bx, scale=1 / k, cells=meta), open(os.path.join(R, 'rot16.json'), 'w'), indent=1)


_S = {}


def lay(S, f, wr_master, cam3):
    """Lay 2b frame f's hand over the rendered frame S."""
    import cairo, g4
    M = _S.get('meta') or _S.setdefault('meta', json.load(open(os.path.join(R, 'rot16.json'))))
    fr = [x for x in M['frames'] if x <= f]; cf = fr[-1] if fr else M['frames'][0]
    key = 'cut_%02d' % cf
    if key not in _S: _S[key] = cairo.ImageSurface.create_from_png(os.path.join(R, key + '.png'))
    z, cx, cy = g4.clamp_cam(*cam3); wf = g4.cam(wr_master, z, cx, cy); w0 = M['cells'][str(cf)]['wrist_frame']
    c = cairo.Context(S); c.translate(M['box'][0] + wf[0] - w0[0], M['box'][1] + wf[1] - w0[1]); c.scale(M['scale'], M['scale'])
    c.set_source_surface(_S[key], 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint()


if __name__ == '__main__':
    build(); print('built', sorted(os.listdir(R)))
