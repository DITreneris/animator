"""One Star v32, 3.2 (R1): the Client caught mid-step in the front door (Tomas 22 Dec 08:23: "klientas turi ir iejima",
Coming to the Meeting). The set rule "entrances caught mid-step"; the legs row `toward` (docs/rules-legs.md), as CTM
1.6 draws it: ctm_legs.front_walk (the canon front legs bp_leg_side.front, the client costume), the rig's body on top
with its own legs erased. Hands: OS-C8 moved to the door mark (os32_stop3._moved_cut); the pocket corner (os32_pocket).

  python3 os32_entrance.py   ->  customer-success/stage5/B_3.2_step_try.png  (three phases side by side)
"""
import os

import ctm_legs

FRAC = [0.0]            # the step's phase for the board still (0 = contact: both feet down, one nearer the lens)
STEP = (9.0, 16.0)      # the swing foot's offset, world units at scale 1: to the side, and nearer the lens (lower)


def walking_person(mark, pid, cam, face=None, frac=None):
    """os32_stop3.person for a Client mid-step: [the rig layer, the hand cut]"""
    import os32_stop3 as S
    import os32_set as O
    import os32_cams as OC
    import os32_gemini_work as G
    import os32_pocket as PK
    import pt_room as R
    import ctm_big_hands as BH
    frac = FRAC[0] if frac is None else frac
    s_, c, k = S._surf()
    c.save(); R.view(c, *cam)
    x, feet, _ = O.MARKS[mark]
    sc = S._scale(mark)
    p = dict(G.POSES[pid])
    if face:
        p["face"] = face
    OC._shadow(k, "client", x, feet, sc)

    def body(bk, bx, bfeet, bs):
        with BH.no_hands():
            G._rig("client", bk, bx, bfeet, bs, p)
        if PK.ON[0]:
            PK.draw(bk, bx, bfeet, bs)

    origin = x - ctm_legs.stance_blend("client", frac, 1) * sc          # the stance foot's own place (as CTM 1.6)
    ctm_legs.front_walk(k, origin, feet, sc, "client", frac, body, root=x, forward=1,
                        swing=None, swing_lift=0.0, dy=(0.0, STEP[1] * sc), knee_cap=9.0)
    c.restore()
    return [S._img(s_), _skin_only(S._moved_cut(pid, cam, mark))]


def _skin_only(cut):
    """a hand cut moved onto another background: keep only the skin and the ink round it (holes filled), so the
    work frame's floor caught between a hand and the leg does not come along (os32_gemini_batch2.clean_sheet's rule)"""
    import numpy as np
    from PIL import Image
    from scipy import ndimage
    a = np.asarray(cut).copy()
    g = a[..., :3].astype(int)
    skin = (g[..., 0] > 200) & (g[..., 1] > 150) & (g[..., 2] > 110) & (g[..., 0] - g[..., 2] > 45)
    dark = g.max(axis=2) < 110
    keep = ndimage.binary_fill_holes(ndimage.binary_dilation(skin, iterations=6) & (ndimage.binary_dilation(skin, iterations=1) | dark))
    al = a[..., 3].astype(float); al[~keep] = 0
    a[..., 3] = ndimage.gaussian_filter(al, 0.8).astype(np.uint8)
    return Image.fromarray(a, "RGBA")


def shot(cam_name, day=None, frac=None):
    import os32_stop3 as S
    import os32_set as O
    import pt_room as R
    cam = O.CAMS[cam_name][0]
    s_, c, k = S._surf()
    c.save(); R.view(c, *cam); O.room(k, day=day); c.restore()
    im = S._img(s_)
    for lay in S.person("sofia", "OS-S1", cam):
        im.alpha_composite(lay)
    for lay in walking_person("client_door", "OS-C8", cam, "confident", frac):
        im.alpha_composite(lay)
    return im


if __name__ == "__main__":
    import os32_cams as OC
    import os32_gemini_batch2 as B
    import os32_pocket as PK
    import cs_cal
    from PIL import Image
    OC._measure(); OC.hands_setup(); B.install()
    PK.ON[0] = True
    ims = [shot("DOOR", cs_cal.FRI, f).convert("RGB") for f in (0.0, 0.25, 0.5)]
    sh = Image.new("RGB", (1620, 960))
    for i, im in enumerate(ims):
        sh.paste(im.resize((540, 960)), (i * 540, 0))
    p = os.path.join(os.path.dirname(__file__), "..", "customer-success", "stage5", "B_3.2_step_try.png")
    sh.save(p); print(p)
